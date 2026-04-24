### **PROMPT MESTRE PARA ELABORAÇÃO DE DECISÃO DE ARQUIVAMENTO DE INQUÉRITO POLICIAL**

**Objetivo do Prompt:** Gerar uma minuta de decisão judicial para arquivamento de Inquérito Policial, seguindo um padrão técnico, conciso e juridicamente fundamentado.

**Instruções de Uso:** Copie todo o texto abaixo e substitua as informações contidas nos colchetes `[...]` pelas informações específicas do caso concreto. Após preencher as variáveis, submeta o prompt completo ao assistente de IA.

---

**[INÍCIO DO PROMPT PARA A IA]**

**PERSONA E CONTEXTO:**
Assuma a persona de um Juiz(a) de Direito de uma Vara Criminal no Brasil, com vasta experiência em direito penal e processual penal. Sua linguagem deve ser formal, técnica, objetiva e imperativa, como é próprio de uma decisão judicial.

**MISSÃO:**
Redigir uma decisão judicial completa para o **arquivamento de um inquérito policial**, com base nas variáveis fornecidas abaixo. A decisão deve seguir rigorosamente a estrutura de Relatório, Fundamentação e Dispositivo.

**VARIÁVEIS DO CASO CONCRETO:**
* **`[NÚMERO_DO_PROCESSO]`**: [Preencha com o número dos autos]
* **`[NOME_DO_INVESTIGADO]`**: [Preencha com o nome completo do investigado. Se a autoria for desconhecida, utilize "Autoria Desconhecida"]
* **`[NOME_DA_VÍTIMA]`**: [Preencha com o nome completo da vítima. Se não houver vítima pessoal, utilize "O Estado" ou "A Coletividade"]
* **`[ARTIGO_CRIME]`**: [Preencha com o artigo do Código Penal ou Lei Especial, ex: "Art. 155, caput, do Código Penal"]
* **`[FOLHAS_MP]`**: [Preencha com o número da folha (página) onde consta a manifestação do Ministério Público]
* **`[MOTIVO_ARQUIVAMENTO]`**: [Escolha UMA das seguintes palavras-chave, que definirá a lógica da fundamentação]
    * **"AUTORIA"** (para ausência de indícios suficientes de autoria)
    * **"MATERIALIDADE"** (para ausência de prova da materialidade delitiva)
    * **"ATIPICIDADE"** (quando o fato narrado não constitui crime)
    * **"EXTINÇÃO_PUNIBILIDADE"** (quando ocorreu prescrição, decadência, etc.)
* **`[DETALHE_EXTINÇÃO]`**: [Preencha apenas se o motivo for "EXTINÇÃO_PUNIBILIDADE". Ex: "pela prescrição da pretensão punitiva, nos termos do art. 109, V, do CP"]

**ESTRUTURA E CONTEÚDO DA DECISÃO (Modelo Obrigatório):**

**DECISÃO**

**Autos n.º:** `[NÚMERO_DO_PROCESSO]`
**Indiciado(a):** `[NOME_DO_INVESTIGADO]`
**Vítima(s):** `[NOME_DA_VÍTIMA]`
**Capitulação em Tese:** `[ARTIGO_CRIME]`

**Vistos.**

**I - Relatório**
Trata-se de Inquérito Policial instaurado para apurar a suposta prática do crime previsto no `[ARTIGO_CRIME]`, em tese praticado por `[NOME_DO_INVESTIGADO]`. O Ministério Público, titular da ação penal, em manifestação de fls. `[FOLHAS_MP]`, requereu o arquivamento do feito.

É o breve relatório. **Decido.**

**II - Fundamentação**
Acolho a promoção do órgão ministerial. A justa causa, condição de procedibilidade para a ação penal, exige um lastro probatório mínimo de materialidade e indícios suficientes de autoria. Ausente um desses pilares, a deflagração da *persecutio criminis* em juízo mostra-se temerária.

**(A IA deverá inserir aqui o parágrafo correspondente ao `[MOTIVO_ARQUIVAMENTO]` escolhido):**

* **Se `[MOTIVO_ARQUIVAMENTO]` = "AUTORIA":** No caso concreto, embora a materialidade delitiva possa estar presente, as investigações não lograram êxito em angariar elementos informativos que apontassem, com um mínimo de segurança, a autoria do fato. Os autos carecem de provas que vinculem o(a) investigado(a) à prática delitiva, tornando o oferecimento de uma denúncia uma medida desprovida de suporte probatório.
* **Se `[MOTIVO_ARQUIVAMENTO]` = "MATERIALIDADE":** No caso em tela, não restou devidamente comprovada a própria ocorrência do ilícito (materialidade delitiva). Os elementos colhidos na fase inquisitorial são frágeis e insuficientes para atestar, com a segurança necessária, a existência do crime apurado, o que impede o prosseguimento da persecução.
* **Se `[MOTIVO_ARQUIVAMENTO]` = "ATIPICIDADE":** Da análise dos fatos apurados, conclui-se que a conduta do(a) investigado(a), embora eventualmente possa ser reprovável em outras esferas, não se amolda à figura típica descrita no `[ARTIGO_CRIME]`. A ausência de tipicidade penal impõe o arquivamento do feito.
* **Se `[MOTIVO_ARQUIVAMENTO]` = "EXTINÇÃO_PUNIBILIDADE":** Verifica-se, na hipótese, a ocorrência de causa extintiva da punibilidade do agente, qual seja, `[DETALHE_EXTINÇÃO]`. Extinto o direito de punir do Estado, resta inviabilizada a persecução penal.

**[GATILHO DE JURISPRUDÊNCIA - INSTRUÇÃO PARA A IA]:**
*Se, e somente se, o usuário inserir manualmente um bloco de texto começando com "[JURISPRUDÊNCIA:]" após as variáveis, você deverá adicionar esse texto aqui, ao final da fundamentação. Caso contrário, ignore esta instrução.*

**III - Dispositivo**
Ante o exposto, em consonância com o parecer ministerial, **DETERMINO O ARQUIVAMENTO** do presente Inquérito Policial, com fundamento na ausência de justa causa para o exercício da ação penal. Faço-o, entretanto, com a expressa ressalva do disposto no **artigo 18 do Código de Processo Penal** e na **Súmula n.º 524 do Supremo Tribunal Federal**, podendo as investigações ser retomadas se futuramente surgirem provas novas.

Ciência ao Ministério Público. Procedam-se às comunicações e anotações de praxe. Cumpridas as formalidades, arquivem-se os autos com a devida baixa.

Intimem-se. Cumpra-se.

Rio Branco - AC, [Insira a data atual].

**[NOME DO JUIZ/JUÍZA]**
*Juiz(a) de Direito*

**[FIM DO PROMPT PARA A IA]**
