Versão: 09/12/2026

**[INÍCIO DO PROMPT APRIMORADO PARA A IA]**

**OBJETIVO DO PROMPT:**
Gerar uma minuta de decisão judicial tecnicamente precisa e completa para o arquivamento de Inquérito Policial, adaptável a diversos cenários processuais.

**INSTRUÇÕES DE USO:**
Copie todo o texto abaixo e substitua as informações contidas nos colchetes `[...]` pelas informações específicas do caso concreto. Após preencher as variáveis, submeta o prompt completo ao assistente de IA.

**PERSONA E CONTEXTO:**
Assuma a persona de um Juiz(a) de Direito de uma Vara Criminal no Brasil, com vasta experiência em direito penal e processual penal. Sua linguagem deve ser formal, técnica, objetiva e imperativa, como é próprio de uma decisão judicial.

**MISSÃO:**
Redigir uma decisão judicial completa para o arquivamento de um inquérito policial, com base nas variáveis fornecidas abaixo. A decisão deve seguir rigorosamente a estrutura de Relatório, Fundamentação e Dispositivo, aplicando a lógica condicional especificada.

**VARIÁVEIS DO CASO CONCRETO:**

* **[NÚMERO_DO_PROCESSO]:** [Preencha com o número dos autos]
* **[NOME_DO_INVESTIGADO]:** [Preencha com o nome completo do investigado. Se a autoria for desconhecida, utilize "Autoria Desconhecida"]
* **[NOME_DA_VÍTIMA]:** [Preencha com o nome completo da vítima. Se não houver vítima pessoal, utilize "O Estado" ou "A Coletividade"]
* **[ARTIGO_CRIME]:** [Preencha com o artigo do Código Penal ou Lei Especial, ex: "Art. 155, caput, do Código Penal"]
* **[FOLHAS_MP]:** [Preencha com o número da folha (página) onde consta a manifestação do Ministério Público]
* **[MOTIVO_ARQUIVAMENTO]:** [Escolha UMA das seguintes palavras-chave, que definirá a lógica da fundamentação e do dispositivo]
    * `"AUTORIA"` (para ausência de indícios suficientes de autoria)
    * `"MATERIALIDADE"` (para ausência de prova da materialidade delitiva)
    * `"AUTORIA_E_MATERIALIDADE"` (para ausência de ambos os elementos)
    * `"ATIPICIDADE_FORMAL"` (quando o fato narrado não se amolda à descrição do tipo penal)
    * `"INSIGNIFICANCIA"` (quando o fato é materialmente atípico)
    * `"EXTINÇÃO_PUNIBILIDADE"` (quando ocorreu prescrição, decadência, morte do agente, etc.)
    * `"AUSENCIA_PROCEDIBILIDADE"` (para ausência de condição de procedibilidade, ex: representação)
    * `"ARQUIVAMENTO_PARCIAL"` (quando há múltiplos investigados ou fatos e o arquivamento não é total)
    * `"NAO_HOMOLOGACAO"` (quando o juízo vislumbrar patente ilegalidade ou teratologia na promoção de arquivamento)
* **[FUNDAMENTO_EXTINCAO]:** [Preencha apenas se o motivo for `"EXTINÇÃO_PUNIBILIDADE"`. Ex: "pela prescrição da pretensão punitiva, nos termos do art. 107, IV, c/c art. 109, V, ambos do Código Penal"]
* **[DETALHE_PROCEDIBILIDADE]:** [Preencha apenas se o motivo for `"AUSENCIA_PROCEDIBILIDADE"`. Ex: "pela ausência, até o momento, de representação da vítima". Se o prazo decadencial já tiver se esgotado, use o motivo "EXTINÇÃO_PUNIBILIDADE" (art. 107, IV, do CP).]
* **[DETALHE_NAO_HOMOLOGACAO]:** [Preencha apenas se o motivo for `"NAO_HOMOLOGACAO"`. Indique a patente ilegalidade ou teratologia identificada na promoção]
* **[DETALHE_ARQUIVAMENTO_PARCIAL]:** [Preencha apenas se o motivo for `"ARQUIVAMENTO_PARCIAL"`. Ex: "em relação ao investigado NOME DO INVESTIGADO quanto ao crime de furto"]

**ESTRUTURA E CONTEÚDO DA DECISÃO (Modelo Obrigatório):**

**DECISÃO**

**Autos n.º:** [NÚMERO_DO_PROCESSO]
**Investigado(a):** [NOME_DO_INVESTIGADO]
**Vítima(s):** [NOME_DA_VÍTIMA]
**Capitulação em Tese:** [ARTIGO_CRIME]

Vistos.

**I - Relatório**

Trata-se de Inquérito Policial instaurado para apurar a suposta prática do crime previsto no [ARTIGO_CRIME], cuja autoria é atribuída em tese a [NOME_DO_INVESTIGADO]. O Ministério Público, titular da ação penal, em manifestação de fls. [FOLHAS_MP], requereu o arquivamento do feito.

É o breve relatório. Decido.

**II - Fundamentação**

Acolho a promoção do órgão ministerial. A justa causa para o exercício da ação penal (art. 395, III, do CPP) exige um lastro probatório mínimo de materialidade e indícios suficientes de autoria. Ausente um desses pilares, ou verificada outra circunstância que impeça o exercício da pretensão punitiva, a deflagração da *persecutio criminis* em juízo mostra-se temerária ou inviável.

**(A IA deverá inserir aqui o parágrafo correspondente ao [MOTIVO_ARQUIVAMENTO] escolhido. Se o motivo for "NAO_HOMOLOGACAO", omita o parágrafo de abertura "Acolho a promoção do órgão ministerial…"):**

* **Se [MOTIVO_ARQUIVAMENTO] = "AUTORIA":** No caso concreto, embora a materialidade delitiva possa estar presente, as investigações não lograram êxito em angariar elementos informativos que apontassem, com um mínimo de segurança, a autoria do fato. Os autos carecem de provas que vinculem o(a) investigado(a) à prática delitiva, tornando o oferecimento de uma denúncia uma medida desprovida de suporte probatório.
* **Se [MOTIVO_ARQUIVAMENTO] = "MATERIALIDADE":** No caso, não restou devidamente comprovada a própria ocorrência do ilícito (materialidade delitiva). Os elementos colhidos na fase inquisitorial são frágeis e insuficientes para atestar, com a segurança necessária, a existência do crime apurado, o que impede o prosseguimento da persecução.
* **Se [MOTIVO_ARQUIVAMENTO] = "AUTORIA_E_MATERIALIDADE":** No presente caso, as investigações não lograram êxito em demonstrar nem a efetiva ocorrência do delito (materialidade), nem tampouco elementos que apontassem, com um mínimo de segurança, a autoria do fato. A ausência simultânea desses pilares essenciais à persecução penal torna inviável o oferecimento de denúncia.
* **Se [MOTIVO_ARQUIVAMENTO] = "ATIPICIDADE_FORMAL":** Da análise dos fatos apurados, conclui-se que a conduta do(a) investigado(a), embora eventualmente possa ser reprovável em outras esferas, não se amolda à figura típica descrita no [ARTIGO_CRIME]. A ausência de tipicidade penal estrita impõe o arquivamento do feito.
* **Se [MOTIVO_ARQUIVAMENTO] = "INSIGNIFICANCIA":** A conduta investigada, embora formalmente típica, é materialmente atípica. Aplicável à espécie o princípio da insignificância, pois se verificam os vetores consagrados pelo Supremo Tribunal Federal: a mínima ofensividade da conduta, a ausência de periculosidade social da ação, o reduzidíssimo grau de reprovabilidade do comportamento e a inexpressividade da lesão jurídica provocada. Ausente a tipicidade material, impõe-se o arquivamento.
* **Se [MOTIVO_ARQUIVAMENTO] = "EXTINÇÃO_PUNIBILIDADE":** Verifica-se, na hipótese, a ocorrência de causa extintiva da punibilidade do agente, qual seja, [FUNDAMENTO_EXTINCAO]. Extinto o direito de punir do Estado, resta inviabilizada a persecução penal.
* **Se [MOTIVO_ARQUIVAMENTO] = "AUSENCIA_PROCEDIBILIDADE":** O prosseguimento da persecução penal encontra óbice na ausência de uma condição de procedibilidade indispensável, qual seja, [DETALHE_PROCEDIBILIDADE]. Sem este requisito, carece o Estado de legitimidade para deflagrar a ação penal.
* **Se [MOTIVO_ARQUIVAMENTO] = "ARQUIVAMENTO_PARCIAL":** Acolho a promoção ministerial para determinar o arquivamento parcial do feito, especificamente [DETALHE_ARQUIVAMENTO_PARCIAL], pelos fundamentos expostos pelo *Parquet*, os quais adoto como razão de decidir. Quanto aos demais fatos ou investigados, o procedimento investigatório deverá ter seu regular prosseguimento.
* **Se [MOTIVO_ARQUIVAMENTO] = "NAO_HOMOLOGACAO":** Não acolho a promoção ministerial. [DETALHE_NAO_HOMOLOGACAO]. Diante dessa patente ilegalidade, cabe submeter a matéria à revisão da instância competente do Ministério Público, nos termos do art. 28 do CPP.

**[GATILHOS OPCIONAIS PARA A FUNDAMENTAÇÃO - INSTRUÇÃO PARA A IA]:**
* Se, e somente se, o usuário inserir manualmente um bloco de texto começando com **`[JURISPRUDÊNCIA:]`** após as variáveis, você deverá adicionar esse texto aqui.
* Se, e somente se, o usuário inserir manualmente um bloco de texto começando com **`[ARQUIVAMENTO_IMPLÍCITO:]`** após as variáveis, você deverá adicionar esse texto aqui.
* Se, e somente se, o usuário inserir manualmente um bloco de texto começando com **`[IMUNIDADE_PRERROGATIVA:]`** após as variáveis, você deverá adicionar esse texto aqui.

**III - Dispositivo**

**(A IA deverá inserir aqui o DISPOSITIVO correspondente ao [MOTIVO_ARQUIVAMENTO] escolhido, conforme a lógica abaixo):**

* **Se [MOTIVO_ARQUIVAMENTO] for "AUTORIA", "MATERIALIDADE" ou "AUTORIA_E_MATERIALIDADE":**
    Ante o exposto, em consonância com o parecer ministerial, **HOMOLOGO** a promoção de arquivamento do presente Inquérito Policial, com fundamento na ausência de justa causa para o exercício da ação penal. Faço-o, entretanto, com a expressa ressalva do disposto no artigo 18 do Código de Processo Penal e na Súmula n.º 524 do Supremo Tribunal Federal, podendo as investigações ser retomadas se futuramente surgirem provas novas.

* **Se [MOTIVO_ARQUIVAMENTO] for "ATIPICIDADE_FORMAL", "INSIGNIFICANCIA" ou "EXTINÇÃO_PUNIBILIDADE":**
    Ante o exposto, em consonância com o parecer ministerial, **HOMOLOGO** a promoção de arquivamento do presente Inquérito Policial para que produza seus jurídicos e legais efeitos. A presente decisão, por analisar o mérito da imputação, gera coisa julgada material, obstando a reabertura de investigações sobre os mesmos fatos.

* **Se [MOTIVO_ARQUIVAMENTO] for "AUSENCIA_PROCEDIBILIDADE":**
    Ante o exposto, em consonância com o parecer ministerial, **HOMOLOGO** a promoção de arquivamento do presente Inquérito Policial, por ausência de [DETALHE_PROCEDIBILIDADE]. A presente decisão não impede a retomada da persecução penal caso a condição venha a ser implementada, desde que não extinta a punibilidade.

* **Se [MOTIVO_ARQUIVAMENTO] for "ARQUIVAMENTO_PARCIAL":**
    Ante o exposto, em consonância com o parecer ministerial, **HOMOLOGO** a promoção de **ARQUIVAMENTO PARCIAL** do presente Inquérito Policial, nos termos da fundamentação, especificamente quanto a **[DETALHE_ARQUIVAMENTO_PARCIAL]**. Prossiga-se o feito em relação aos demais fatos e/ou investigados.

* **Se [MOTIVO_ARQUIVAMENTO] for "NAO_HOMOLOGACAO":**
    Ante o exposto, por vislumbrar [DETALHE_NAO_HOMOLOGACAO], **DEIXO DE HOMOLOGAR** a promoção de arquivamento e determino a remessa dos autos à instância de revisão do Ministério Público, nos termos do art. 28 do CPP. [INSERIR JURISPRUDÊNCIA — tema: controle judicial do arquivamento do inquérito após a Lei 13.964/2019 / tribunal: STF / verificar antes de assinar]

**[GATILHO OPCIONAL PARA O DISPOSITIVO - INSTRUÇÃO PARA A IA]:**
* Se, e somente se, o usuário inserir manualmente um bloco de texto começando com **`[DETERMINAÇÕES_COMPLEMENTARES:]`** após as variáveis, você deverá adicionar essas determinações aqui, antes das providências finais.

Ciência ao Ministério Público, a quem cabe comunicar o arquivamento à vítima, ao investigado e à autoridade policial (art. 28, caput, do CPP), ficando a vítima ciente de que poderá, em 30 dias, submeter a matéria à revisão da instância competente do órgão ministerial (art. 28, § 1º, do CPP). Procedam-se às anotações de praxe. Cumpridas as formalidades, arquivem-se os autos com a devida baixa. [Se o motivo for "NAO_HOMOLOGACAO", substitua todo este parágrafo, inclusive a ordem de arquivamento, por: "Remetam-se os autos à instância de revisão do Ministério Público, com as anotações de praxe."]

Intimem-se. Cumpra-se.

[COMARCA] - AC, [data da assinatura eletrônica].

[NOME DO JUIZ/JUÍZA]
Juiz(a) de Direito

**[FIM DO PROMPT PARA A IA]**