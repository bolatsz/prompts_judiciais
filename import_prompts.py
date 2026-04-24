#!/usr/bin/env python3
"""
import_prompts.py
-----------------
Script para Claude Code: importa prompts a partir de URLs ou texto colado,
categoriza automaticamente via API Claude e organiza em vault Obsidian.

USO:
  python import_prompts.py                        # modo interativo
  python import_prompts.py --url <URL>            # importar de URL
  python import_prompts.py --file prompts.txt     # importar de arquivo de texto
  python import_prompts.py --vault ./meu-vault    # definir destino do vault

REQUISITOS:
  pip install anthropic requests beautifulsoup4
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup

# ──────────────────────────────────────────────
# CONFIGURAÇÃO
# ──────────────────────────────────────────────

VAULT_DEFAULT = "./prompts-judiciais"

CATEGORIAS = {
    "1_criminal_sentenca": [
        "sentença", "condenatória", "absolutória", "dosimetria", "pena", "regime"
    ],
    "2_criminal_decisoes": [
        "decisão", "despacho", "citação", "edital", "suspensão", "art. 366",
        "prisão preventiva", "cautelar", "habeas corpus", "busca e apreensão",
        "sigilo", "pronúncia", "impronúncia", "desclassificação", "prescrição",
        "improbidade", "declínio", "competência"
    ],
    "3_criminal_juri": [
        "júri", "juri", "plenário", "quesitos", "tribunal do júri"
    ],
    "4_civel_decisoes": [
        "cível decisão", "tutela", "antecipação", "liminar cível"
    ],
    "5_civel_sentenca": [
        "cível", "civil", "indenização", "dano moral", "responsabilidade civil",
        "obrigação", "contrato"
    ],
    "6_assessores": [
        "assessor", "minuta", "pesquisa", "resumo", "relatório"
    ],
    "7_engenharia_prompt": [
        "meta", "instrução", "engenharia", "sistema", "template", "modelo de prompt"
    ],
}

TEMPLATE_MD = """# {titulo}

**Versão:** {versao}
**Categoria:** {categoria}
**Atualizado em:** {data}
**Tags:** {tags}

---

## Objetivo

{objetivo}

---

## Prompt

{prompt}

---

## Variáveis a preencher

{variaveis}

---

## Notas de uso

{notas}

---

## Histórico de versões

| Versão | Data | Alteração |
|--------|------|-----------|
| {versao} | {data} | Importação inicial |
"""


# ──────────────────────────────────────────────
# CLIENTE ANTHROPIC
# ──────────────────────────────────────────────

def get_anthropic_client():
    """Inicializa cliente Anthropic. A API key é injetada pelo ambiente Claude Code."""
    try:
        import anthropic
        return anthropic.Anthropic()
    except ImportError:
        print("❌ Biblioteca 'anthropic' não encontrada. Execute: pip install anthropic")
        sys.exit(1)


def analisar_prompt_com_claude(client, conteudo_bruto: str) -> dict:
    """
    Usa Claude para extrair e estruturar os metadados do prompt.
    Retorna um dict com: titulo, objetivo, prompt, variaveis, notas, categoria, tags
    """
    system = """Você é um assistente especializado em organização de prompts jurídicos brasileiros.
Analise o conteúdo fornecido e extraia as informações estruturadas.
Responda APENAS em JSON válido, sem markdown, sem texto fora do JSON."""

    user = f"""Analise este prompt jurídico e retorne um JSON com exatamente estas chaves:

{{
  "titulo": "título curto e descritivo em português",
  "objetivo": "uma frase descrevendo o que o prompt faz",
  "prompt": "o texto principal do prompt, preservado integralmente",
  "variaveis": "tabela markdown com | Variável | Descrição | das variáveis encontradas (ex: [CRIME], [RÉUS]). Se não houver, escreva 'Nenhuma variável identificada.'",
  "notas": "observações de uso, limitações, ou 'Sem notas adicionais.' se não houver",
  "categoria_sugerida": "uma das opções: criminal-sentenca | criminal-decisoes | civel-sentenca | criminal-tribunal-do-juri | eng-de-prompt | assessores | civel-decisoes",
  "tags": "lista de tags relevantes separadas por vírgula (ex: prisão-preventiva, art-312-cpp, cautelar)"
}}

CONTEÚDO DO PROMPT:
---
{conteudo_bruto}
---"""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2000,
        system=system,
        messages=[{"role": "user", "content": user}]
    )

    raw = response.content[0].text.strip()
    # Remove possíveis marcadores de código
    raw = re.sub(r"^```json\s*", "", raw)
    raw = re.sub(r"\s*```$", "", raw)

    return json.loads(raw)


# ──────────────────────────────────────────────
# BUSCA DE CONTEÚDO
# ──────────────────────────────────────────────

def fetch_url(url: str) -> str:
    """Tenta buscar conteúdo de uma URL. Retorna o texto extraído."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    try:
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Remove scripts e estilos
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        texto = soup.get_text(separator="\n", strip=True)
        # Limpa linhas vazias excessivas
        linhas = [l for l in texto.splitlines() if l.strip()]
        return "\n".join(linhas)
    except requests.exceptions.RequestException as e:
        print(f"⚠️  Não foi possível acessar a URL: {e}")
        return ""


def coletar_conteudo_interativo() -> str:
    """Modo interativo: usuário cola o conteúdo do prompt diretamente."""
    print("\n📋 Cole o conteúdo do prompt abaixo.")
    print("   Quando terminar, pressione ENTER duas vezes seguidas.\n")
    linhas = []
    linhas_vazias = 0
    while linhas_vazias < 2:
        try:
            linha = input()
            if linha == "":
                linhas_vazias += 1
            else:
                linhas_vazias = 0
                linhas.append(linha)
        except EOFError:
            break
    return "\n".join(linhas)


# ──────────────────────────────────────────────
# DETERMINAÇÃO DE CATEGORIA
# ──────────────────────────────────────────────

def determinar_pasta(categoria_sugerida: str) -> str:
    """Mapeia a categoria sugerida pelo Claude para o nome de pasta correto."""
    mapa = {
        "criminal-sentenca": "1_criminal_sentenca",
        "criminal-decisoes": "2_criminal_decisoes",
        "civel-sentenca": "5_civel_sentenca",
        "criminal-tribunal-do-juri": "3_criminal_juri",
        "eng-de-prompt": "7_engenharia_prompt",
        "assessores": "6_assessores",
        "civel-decisoes": "4_civel_decisoes",
    }
    return mapa.get(categoria_sugerida, "2_criminal_decisoes")


# ──────────────────────────────────────────────
# CRIAÇÃO DO VAULT E ARQUIVOS
# ──────────────────────────────────────────────

def criar_estrutura_vault(vault_path: Path):
    """Cria a estrutura de pastas do vault se não existir."""
    pastas = [
        "1_criminal_sentenca",
        "2_criminal_decisoes",
        "3_criminal_juri",
        "4_civel_decisoes",
        "5_civel_sentenca",
        "6_assessores",
        "7_engenharia_prompt",
        "_templates",
    ]
    vault_path.mkdir(parents=True, exist_ok=True)
    for pasta in pastas:
        p = vault_path / pasta
        p.mkdir(exist_ok=True)
        gitkeep = p / ".gitkeep"
        if not any(p.iterdir()) or not gitkeep.exists():
            gitkeep.touch()

    # Cria README se não existir
    readme = vault_path / "README.md"
    if not readme.exists():
        readme.write_text(
            "# Prompts Judiciais\n\n"
            "Repositório de prompts para uso judicial com IA.\n\n"
            "## Estrutura\n\n"
            "| Pasta | Conteúdo |\n"
            "|-------|----------|\n"
            "| 1_criminal_sentenca | Sentenças criminais |\n"
            "| 2_criminal_decisoes | Decisões interlocutórias criminais |\n"
            "| 3_criminal_juri | Tribunal do Júri |\n"
            "| 4_civel_decisoes | Decisões cíveis |\n"
            "| 5_civel_sentenca | Sentenças cíveis |\n"
            "| 6_assessores | Prompts para assessores |\n"
            "| 7_engenharia_prompt | Meta-prompts e engenharia de prompt |\n"
            "| _templates | Modelos em branco |\n",
            encoding="utf-8"
        )

    # Cria template em branco
    template_file = vault_path / "_templates" / "modelo-prompt.md"
    if not template_file.exists():
        template_file.write_text(
            TEMPLATE_MD.format(
                titulo="Título do Prompt",
                versao="1.0",
                categoria="Categoria",
                data=datetime.now().strftime("%Y-%m"),
                tags="tag1, tag2",
                objetivo="Descreva o objetivo do prompt em uma frase.",
                prompt="Cole aqui o texto completo do prompt.",
                variaveis="| Variável | Descrição |\n|----------|----------|\n| `[EXEMPLO]` | Descrição |",
                notas="Observações de uso.",
            ),
            encoding="utf-8"
        )
    print(f"✅ Vault estruturado em: {vault_path.resolve()}")


def nome_arquivo_seguro(titulo: str) -> str:
    """Converte título em nome de arquivo seguro."""
    nome = titulo.lower()
    nome = re.sub(r"[àáâãä]", "a", nome)
    nome = re.sub(r"[èéêë]", "e", nome)
    nome = re.sub(r"[ìíîï]", "i", nome)
    nome = re.sub(r"[òóôõö]", "o", nome)
    nome = re.sub(r"[ùúûü]", "u", nome)
    nome = re.sub(r"[ç]", "c", nome)
    nome = re.sub(r"[^a-z0-9\s-]", "", nome)
    nome = re.sub(r"\s+", "-", nome.strip())
    nome = re.sub(r"-+", "-", nome)
    return nome[:60]


def salvar_prompt(vault_path: Path, dados: dict, fonte: str = "") -> Path:
    """Salva o prompt formatado no arquivo .md correto."""
    pasta = determinar_pasta(dados.get("categoria_sugerida", "criminal-decisoes"))
    pasta_path = vault_path / pasta
    pasta_path.mkdir(exist_ok=True)

    nome = nome_arquivo_seguro(dados["titulo"])
    arquivo = pasta_path / f"{nome}.md"

    # Evita sobrescrever — adiciona sufixo numérico se necessário
    contador = 1
    while arquivo.exists():
        arquivo = pasta_path / f"{nome}-{contador}.md"
        contador += 1

    conteudo = TEMPLATE_MD.format(
        titulo=dados["titulo"],
        versao="1.0",
        categoria=pasta.replace("-", " ").title(),
        data=datetime.now().strftime("%Y-%m"),
        tags=dados.get("tags", ""),
        objetivo=dados.get("objetivo", ""),
        prompt=dados.get("prompt", ""),
        variaveis=dados.get("variaveis", "Nenhuma variável identificada."),
        notas=dados.get("notas", "Sem notas adicionais."),
    )

    if fonte:
        conteudo += f"\n**Fonte:** {fonte}\n"

    arquivo.write_text(conteudo, encoding="utf-8")
    return arquivo


# ──────────────────────────────────────────────
# MAIN
# ──────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Importa e organiza prompts jurídicos em vault Obsidian."
    )
    parser.add_argument("--url", help="URL do prompt a importar")
    parser.add_argument("--file", help="Arquivo .txt com um prompt por bloco (separados por ---)")
    parser.add_argument("--vault", default=VAULT_DEFAULT, help="Caminho do vault destino")
    args = parser.parse_args()

    vault_path = Path(args.vault)
    client = get_anthropic_client()

    # Garante estrutura do vault
    criar_estrutura_vault(vault_path)

    prompts_para_processar = []  # lista de (conteudo, fonte)

    if args.url:
        print(f"\n🌐 Buscando conteúdo de: {args.url}")
        conteudo = fetch_url(args.url)
        if not conteudo:
            print("⚠️  Não foi possível extrair conteúdo da URL.")
            print("   O site pode exigir autenticação.")
            print("   Cole o conteúdo manualmente:\n")
            conteudo = coletar_conteudo_interativo()
        prompts_para_processar.append((conteudo, args.url))

    elif args.file:
        caminho = Path(args.file)
        if not caminho.exists():
            print(f"❌ Arquivo não encontrado: {args.file}")
            sys.exit(1)
        texto = caminho.read_text(encoding="utf-8")
        blocos = [b.strip() for b in texto.split("---") if b.strip()]
        print(f"\n📂 {len(blocos)} prompt(s) encontrado(s) no arquivo.")
        for bloco in blocos:
            prompts_para_processar.append((bloco, args.file))

    else:
        # Modo interativo — loop para múltiplos prompts
        print("\n🟣 Importador de Prompts Judiciais")
        print("   Digite 'sair' para encerrar.\n")
        while True:
            print("─" * 50)
            fonte = input("🔗 URL do prompt (ou ENTER para colar texto, 'sair' para encerrar): ").strip()
            if fonte.lower() == "sair":
                break
            if fonte.startswith("http"):
                conteudo = fetch_url(fonte)
                if not conteudo:
                    print("⚠️  Não acessível. Cole o conteúdo manualmente:")
                    conteudo = coletar_conteudo_interativo()
            else:
                fonte = "colado manualmente"
                conteudo = coletar_conteudo_interativo()

            if conteudo.strip():
                prompts_para_processar.append((conteudo, fonte))

    # Processa cada prompt
    total = len(prompts_para_processar)
    salvos = []

    for i, (conteudo, fonte) in enumerate(prompts_para_processar, 1):
        print(f"\n⚙️  [{i}/{total}] Analisando com Claude...")
        try:
            dados = analisar_prompt_com_claude(client, conteudo)
            arquivo = salvar_prompt(vault_path, dados, fonte)
            salvos.append(arquivo)
            print(f"✅  Salvo: {arquivo.relative_to(vault_path)}")
            print(f"   Título:    {dados['titulo']}")
            print(f"   Categoria: {dados.get('categoria_sugerida', 'não identificada')}")
            print(f"   Tags:      {dados.get('tags', '')}")
        except json.JSONDecodeError as e:
            print(f"❌  Erro ao interpretar resposta do Claude: {e}")
        except Exception as e:
            print(f"❌  Erro inesperado: {e}")

    # Resumo final
    print("\n" + "═" * 50)
    print(f"🏁 Importação concluída: {len(salvos)}/{total} prompt(s) salvos.")
    if salvos:
        print(f"📁 Vault: {vault_path.resolve()}")
        print("\nArquivos criados:")
        for f in salvos:
            print(f"   • {f.relative_to(vault_path)}")
    print("═" * 50)
    print("\n💡 Próximos passos:")
    print("   1. Abra o vault no Obsidian para revisar")
    print("   2. No GitHub Desktop: commit + push das mudanças")


if __name__ == "__main__":
    main()
