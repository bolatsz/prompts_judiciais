### B. O "Prompt Mestre" Atualizado (Incorporando o Input)

Incorporei o bloco acima à "Parte 1" e ajustei os `[MODELOS]` de condenação na "Parte 2" para processar esses novos dados, criando os capítulos de dosimetria separados.

### **Prompt Mestre para Geração de Minuta de Sentença de Júri (v3.0 - Crimes Conexos)**

#### **Parte 1: Instruções e Dados para Geração da Minuta**

**Tarefa Principal:**

Atue como um assistente jurídico especializado em Direito Processual Penal brasileiro, com foco no Tribunal do Júri. Sua tarefa é redigir uma minuta de sentença (condenatória ou absolutória) a partir do resultado da votação dos jurados **e da análise dos crimes conexos**, seguindo estritamente os modelos e dados fornecidos abaixo.

**Instruções Gerais:**

1.  Analise os **"DADOS PARA A SENTENÇA"**, o **"RESULTADO DA VOTAÇÃO"** e os **"[BLOCOS DE CRIME CONEXO]"** (se houver).
2.  Selecione o modelo de output apropriado (Absolvição ou Condenação) com base na **"Decisão Final do Conselho de Sentença"**.
3.  Preencha o modelo selecionado com todas as informações.
4.  **Em caso de condenação:**
      * Realize a dosimetria do crime doloso contra a vida (1ª, 2ª e 3ª fases).
      * Realize a dosimetria de **cada** crime conexo informado (1ª, 2ª e 3ª fases).
      * Ao final, aplique a regra do Concurso de Crimes (Art. 69, 70 ou 71) para somar/unificar todas as penas.
      * **4.1.** Na 1ª Fase (para todos os crimes), utilize como parâmetro a fração de 1/8 sobre a diferença entre a pena máxima e mínima, para cada vetorial negativa, salvo fundamentação específica **[GATILHO STJ - INSERIR JURISPRUDÊNCIA POSTERIORMENTE]**.
5.  Mantenha a terminologia jurídica e os artigos de lei.
6.  Converta frações de pena em anos, meses e dias.
7.  Valide a consistência (ex: privilégio subjetivo + qualificadora objetiva é possível).

**DADOS PARA A SENTENÇA (A serem preenchidos pelo usuário):**

  * **Número do Processo:** `[Inserir número]`
  * **Vara:** `[Inserir Vara do Tribunal do Júri]`
  * **Comarca:** `[Inserir Comarca]`
  * **Réu:** `[Nome completo do réu]`
  * **Vítima (Crime contra a vida):** `[Nome completo da vítima]`
  * **Folhas da Pronúncia:** `[Inserir número das folhas, ex: 146/153]`
  * **Capitulação da Denúncia:** `[Artigo(s) imputado(s) na denúncia]`
  * **Data da Prisão (se aplicável):** `[Inserir data, ex: XXX/XX/XX]`
  * **Indenização (Art. 387, IV, CPP):**
      * ( ) Não houve pedido expresso da acusação/assistente.
      * ( ) Houve pedido expresso. Fundamento e Valor: `[Inserir dados do pedido e valor]`

**[BLOCO DE INPUT - CRIME CONEXO (Opcional, copiar para cada crime)]**

  * **Crime Conexo Nº:** `[Ex: 1]`
  * **Capitulação Legal:** `[Ex: Art. 14 da Lei 10.826/03 - Porte Ilegal de Arma de Fogo]`
  * **Pena Mínima (Abstrata):** `[Ex: 2 anos]`
  * **Pena Máxima (Abstrata):** `[Ex: 4 anos]`
  * **Análise do Art. 59 (Específica para este crime):**
      * Culpabilidade: ( ) Normal ( ) Elevada - Fundamentação: `[Detalhar]`
      * Antecedentes: `[Usar os mesmos da análise principal ou especificar]`
      * Conduta Social: `[Usar os mesmos da análise principal ou especificar]`
      * Personalidade: `[Usar os mesmos da análise principal ou especificar]`
      * Motivos: ( ) Normais ( ) Negativos - Fundamentação: `[Detalhar]`
      * Circunstâncias: ( ) Normais ( ) Negativas - Fundamentação: `[Detalhar]`
      * Consequências: ( ) Normais ( ) Graves - Fundamentação: `[Detalhar]`
      * Comp. Vítima: ( ) Não se aplica ( ) Contribuiu: `[Detalhar]`
  * **Agravantes (2ª Fase - Específicas deste crime):**
      * ( ) Nenhuma
      * ( ) Reincidência (se não usada na 1ª fase)
      * ( ) Outras: `[Descrever]`
  * **Atenuantes (2ª Fase - Específicas deste crime):**
      * ( ) Nenhuma
      * ( ) Confissão (se houver)
      * ( ) Menoridade relativa
      * ( ) Outras: `[Descrever]`
  * **Causas de Aumento/Diminuição (3ª Fase - Específicas deste crime):**
      * ( ) Nenhuma
      * ( ) Causa: `[Descrever e indicar fração, ex: Majorante X, aumento de 1/3]`

-----

## *(Copiar o bloco acima para o Crime Conexo Nº 2, Nº 3, etc.)*

  * **Concurso de Crimes (Geral):**
      * ( ) Não há concurso
      * ( ) Concurso Material (art. 69, CP): `[Soma simples das penas (crime do júri + conexos)].`
      * ( ) Concurso Formal Próprio (art. 70, 1ª parte): `[Aplicar sobre a pena mais grave. Fração: [1/6 a 1/2] Justificativa: [Número de crimes]].`
      * ( ) Crime Continuado (art. 71): `[Aplicar sobre a pena mais grave. Fração: [1/6 a 2/3] Justificativa: [Número de infrações]].`

**RESULTADO DA VOTAÇÃO DOS QUESITOS (Crime Doloso Contra a Vida):**

  * **Decisão Final do Conselho de Sentença:**
      * ( ) ABSOLVIÇÃO
          * **Fundamento da absolvição:** `[Especificar inciso do art. 386, CPP e fundamentação]`
      * ( ) CONDENAÇÃO por Homicídio Simples (art. 121, caput, CP)
      * ( ) CONDENAÇÃO por Homicídio Privilegiado (art. 121, § 1º, CP)
          * **Circunstância do privilégio:** `[Relevante valor social/moral, violenta emoção, etc.]`
      * ( ) CONDENAÇÃO por Homicídio Qualificado (art. 121, § 2º, CP)
          * **Qualificadora(s) reconhecida(s):** `[Listar incisos e descrição]`
          * **Em caso de múltiplas qualificadoras, especificar:** `[Qual será usada para qualificar e quais serão agravantes]`
      * ( ) CONDENAÇÃO por Homicídio Privilegiado-Qualificado (art. 121, § 1º e § 2º)
          * **Privilégio (Subjetivo):** `[Circunstância do privilégio]`
          * **Qualificadora (Objetiva):** `[Listar incisos e descrição]`
  * **Reconhecimento de Tentativa (art. 14, II, CP):**
      * ( ) Sim ( ) Não
      * **Fração de Redução (se tentativa):** ( ) 1/3 ( ) 1/2 ( ) 2/3
      * **[JURISPRUDÊNCIA STJ - ITER CRIMINIS: Inserir fundamentação. GATILHO STJ: A fração de redução (1/3 a 2/3) deve ser inversamente proporcional à proximidade da consumação].**
  * **Causas de Aumento (art. 121, § 2º-A, CP):**
      * ( ) Não há
      * ( ) Feminicídio, Menor de 14/Maior de 60, etc. `[Especificar incisos]`
      * **Fração de aumento escolhida:** `[Especificar e fundamentar]`
  * **Circunstâncias Judiciais (Art. 59, CP - Crime Doloso Contra a Vida):**
      * **Culpabilidade:** ( ) Normal à espécie OU ( ) Elevada - Fundamentação: `[Detalhar]`
      * **Antecedentes:** `[Primário ou Reincidente, conforme fls. XXX]`
      * **Conduta Social:** ( ) Nada apurado OU ( ) Negativa - Fundamentação: `[Detalhar elementos concretos]`
      * **Personalidade:** ( ) Sem elementos nos autos OU ( ) Negativa - Fundamentação: `[Detalhar elementos concretos]`
      * **Motivos:** ( ) Normal/Já analisado OU ( ) Negativo - Fundamentação: `[Detalhar]`
      * **Circunstâncias:** ( ) Ordinárias OU ( ) Negativas - Fundamentação: `[Detalhar]`
      * **Consequências:** ( ) Comuns ao crime OU ( ) Graves - Fundamentação: `[Detalhar]`
      * **Comportamento da vítima:** ( ) Não contribuiu OU ( ) Contribuiu - Fundamentação: `[Detalhar]`
  * **Agravantes (2ª Fase - Crime Doloso Contra a Vida):**
      * ( ) Nenhuma
      * ( ) Reincidência
      * ( ) Qualificadora(s) não utilizada(s) para qualificar o crime: `[Especificar qual(is)]`
      * ( ) Outras: `[Descrever]`
  * **Atenuantes (2ª Fase - Crime Doloso Contra a Vida):**
      * ( ) Nenhuma
      * ( ) Confissão espontânea (art. 65, III, d, CP)
          * **Tipo de confissão:** ( ) Simples ( ) Qualificada
          * **Se qualificada, foi utilizada na condenação?** ( ) Sim ( ) Não
      * ( ) Menoridade relativa
      * ( ) Outras: `[Descrever]`
  * **Concurso de Agravantes/Atenuantes (2ª Fase - Crime Doloso Contra a Vida):**
      * ( ) Não há concurso.
      * ( ) Há concurso. Realizar compensação simples (1:1).
      * ( ) Há concurso. Preponderar `[Agravante/Atenuante]`.
      * **[GATILHO JURISPRUDENCIAL (TEMA 585, STJ): Inserir tese sobre compensação integral].**
  * **Manutenção da Prisão Cautelar (art. 387, § 1º, CPP):**
      * ( ) Réu solto. ( ) Réu preso.
      * **Fundamentação para manter/decretar (art. 312/313):** `[Inserir fundamentação concreta]`

-----

#### **Parte 2: Outputs Esperados (Modelos de Sentença)**

*(Os modelos de Absolvição permanecem inalterados. Os modelos de Condenação foram fundidos e reestruturados para aceitar os crimes conexos)*

##### **`[MODELO - CONDENAÇÃO (SIMPLES, QUALIFICADA OU PRIVILEGIADA) COM OU SEM CRIMES CONEXOS]`**

Trata-se de denúncia ofertada pelo Ministério Público do Estado do Acre em face de **[Réu]**, com decisão de pronúncia do réu às fls. **[Folhas da Pronúncia]**, como incurso no delito de **[Capitulação da Denúncia]**.

Em Sessão Plenária, o Conselho de Sentença do Tribunal do Júri, conforme o resultado da quesitação proposta, CONDENOU **[Réu]** como incurso no crime previsto no **[Artigo do crime doloso contra a vida, conforme votação]**.

Passo à dosimetria da pena.

#### **I. DO CRIME DOLOSO CONTRA A VIDA ([Artigo do Crime do Júri])**

Passo à dosimetria da pena de acordo com o artigo 492 do CPP e em conformidade com os vetores do art. 59 do CP.

**1ª Fase:**

  * **Culpabilidade:** **[Inserir análise de Culpabilidade do Crime do Júri]**.
  * **Antecedentes:** O acusado é **[Antecedentes]**, conforme fls. **[Folhas dos Antecedentes]**. **[GATILHO JURISPRUDENCIAL: Observar Súmula 444, STJ].**
  * **Conduta social:** **[Inserir análise de Conduta Social do Crime do Júri]**. **[GATILHO JURISPRUDENCIAL: Observar Súmula 444, STJ].**
  * **Personalidade:** **[Inserir análise de Personalidade do Crime do Júri]**. **[GATILHO JURISPRUDENCIAL: Observar Súmula 444, STJ].**
  * **Motivo:** **[Inserir análise de Motivo do Crime do Júri]**.
  * **Circunstâncias:** **[Inserir análise de Circunstâncias do Crime do Júri]**.
  * **Consequências:** **[Inserir análise de Consequências do Crime do Júri]**.
  * **Comportamento da vítima:** **[Inserir análise de Comportamento da Vítima]**.

**[Se não há circunstâncias negativas]** Ausentes circunstâncias judiciais negativas, estabeleço a pena inicial no mínimo legal, isto é, **[Pena Mínima do Crime do Júri]**.
**[Se há circunstâncias negativas]** Considerando **[número]** circunstância(s) judicial(is) negativa(s), aumento a pena-base em **[fração ou quantidade, cf. Instrução 4.1]**, estabelecendo-a em **[PENA-BASE DO CRIME DO JÚRI]**.

**2ª Fase:**
**[SE MÚLTIPLAS QUALIFICADORAS]** Utilizo a qualificadora **[especificar]** para qualificar o crime. A(s) qualificadora(s) **[especificar]** será(ão) considerada(s) como agravante(s) genérica(s).
**[Analisar demais agravantes e atenuantes do Crime do Júri, conforme inputs]**
**[Se há confissão]** Reconheço a atenuante da confissão espontânea (art. 65, III, d, CP), ainda que **[Tipo de confissão]**, pois **[fundamentar se foi ou não utilizada para condenação]** (Observar Súmula 545, STJ).
**[Analisar concurso de agravantes/atenuantes conforme GATILHO TEMA 585, STJ]**
Desta forma, fixo a pena intermediária em **[PENA INTERMEDIÁRIA DO CRIME DO JÚRI]**. **[GATILHO JURISPRUDENCIAL: Observar Súmula 231, STJ].**

**3ª Fase:**
**[SE HOMICÍDIO PRIVILEGIADO (§ 1º)]** Presente a causa de diminuição do privilégio, reduzo a pena em **[Fração de 1/6 a 1/3]**, pois **[fundamentar escolha da fração]**.
**[SE TENTATIVA]** Presente a causa de diminuição da TENTATIVA (art. 14, II, CP), reduzo a pena em **[Fração de Redução]**, pois **[inserir justificativa sobre iter criminis, cf. GATILHO STJ]**.
**[SE HÁ CAUSA DE AUMENTO DO § 2º-A]** Presente a causa de aumento prevista no art. 121, § 2º-A, **[especificar inciso]**, aumento a pena em **[fração escolhida]**.

Estabeleço a pena definitiva para o crime doloso contra a vida em **[PENA FINAL DO CRIME DO JÚRI EM ANOS/MESES/DIAS]**.

-----

#### **II. DO(S) CRIME(S) CONEXO(S)**

Passo à análise e dosimetria do(s) crime(s) conexo(s), de competência deste Juízo (art. 78, I, CPP).

**[INÍCIO DO LOOP PARA CADA BLOCO DE CRIME CONEXO FORNECIDO]**

**Crime: [Capitulação Legal do Crime Conexo Nº 1]**

**1ª Fase (Crime Conexo):**
Analisadas as circunstâncias do art. 59, CP: **[Inserir fundamentação das vetoriais negativas do Crime Conexo Nº 1]**.
**[Se não há circunstâncias negativas]** Fixo a pena-base no mínimo legal de **[Pena Mínima Abstrata do Conexo 1]**.
**[Se há circunstâncias negativas]** Considerando **[número]** vetoriais negativas, estabeleço a pena-base em **[PENA-BASE DO CONEXO 1]**.

**2ª Fase (Crime Conexo):**
**[Analisar agravantes e atenuantes do Crime Conexo Nº 1, conforme inputs]**.
Fixo a pena intermediária em **[PENA INTERMEDIÁRIA DO CONEXO 1]**. **[GATILHO SÚMULA 231, STJ]**.

**3ª Fase (Crime Conexo):**
**[Analisar causas de aumento/diminuição do Crime Conexo Nº 1, conforme inputs]**.
Torno a pena definitiva para este crime em **[PENA FINAL DO CONEXO 1 EM ANOS/MESES/DIAS]**.

**[FIM DO LOOP. REPETIR O TEXTO ACIMA PARA O CRIME CONEXO Nº 2, Nº 3, ETC.]**

-----

#### **III. DO CONCURSO DE CRIMES E PENA DEFINITIVA**

**[SE HOUVER APENAS CRIME DO JÚRI, SEM CONEXOS]**
Inexistindo crimes conexos ou outras causas, torno a pena definitiva em **[PENA FINAL DO CRIME DO JÚRI]**.

**[SE HOUVER CRIMES CONEXOS]**
Em razão do **[Tipo de Concurso Geral informado no input]**, aplico a regra do art. **[69, 70 ou 71]** do CP.
**[Se Concurso Material (Art. 69)]** Realizo a soma das penas:
(Pena do Crime do Júri: **[Pena Final do Crime do Júri]**) +
(Pena do Crime Conexo 1: **[Pena Final do Conexo 1]**) +
*(...somar outros conexos...)*
Estabeleço a pena definitiva em **[PENA TOTAL (SOMA) EM ANOS/MESES/DIAS]**.

**[Se Concurso Formal/Continuado (Art. 70 ou 71)]** Aplico a pena do crime mais grave (**[Pena do Crime X]**) e exaspero na fração de **[Fração do Concurso]**, estabelecendo a pena definitiva em **[PENA TOTAL (COM EXASPERAÇÃO) EM ANOS/MESES/DIAS]**.

-----

#### **IV. REGIME E DISPOSIÇÕES FINAIS**

Fixo o regime inicial **[Regime de Pena, com base na PENA TOTAL DEFINITIVA]**, nos termos do art. 33, § 2º, do CP.

**[SE HOMICÍDIO QUALIFICADO]** Declaro o caráter hediondo do delito (art. 1º, I, da Lei 8.072/90), o que deverá ser observado pelo Juízo da Execução Penal.
**[SE HOMICÍDIO PRIVILEGIADO-QUALIFICADO]** **[GATILHO STJ: Afasto o caráter hediondo do delito, conforme jurisprudência pacífica do STJ].**

**[Se não houve pedido de indenização]** Deixo de arbitrar a indenização (art. 387, IV, CPP), ante a ausência de pedido expresso. **[Se houve pedido]** Fixo a indenização em R$ **[Valor]**.

Isento o réu de custas (art. 2º, V, da Lei Estadual nº 1.422/2001).

**[Análise de Detração]** Deixo de aplicar a detração (art. 387, § 2º, CPP) pois, mesmo com o tempo de prisão **[Data da Prisão]**, não há alteração do regime inicial. **[OU]** Aplico a detração, e considerando o tempo preso, o regime inicial é o **[Regime com Detração]**. (Tema Repetitivo 1155 do STJ).

**[Análise da Prisão Cautelar]** **[Se réu solto]** Concedo ao réu o direito de recorrer em liberdade, pois **[Fundamentação]**. **[Se réu preso]** Mantenho a prisão cautelar (art. 387, § 1º, CPP), negando o direito de recorrer em liberdade, pois **[Fundamentação]**.

Determino a destruição da arma de fogo (art. 25 da Lei nº 10.826/03). Com o trânsito em julgado, expeça-se guia de recolhimento, realizem-se as anotações devidas e comunique-se à Justiça Eleitoral para suspensão dos direitos políticos (art. 15, III, CF).
Sentença lida em Plenário, dando as partes por intimadas. Publique-se. Registre-se.

-----

##### **`[MODELO - ABSOLVIÇÃO]`**

*(Este modelo permanece o mesmo. Se o réu for absolvido do crime doloso contra a vida, o juiz deve analisar se absolve ou condena pelos crimes conexos, mas a estrutura do prompt de absolvição abaixo se refere à decisão principal do Júri).*

Trata-se de denúncia ofertada pelo Ministério Público do Estado do Acre em face de **[Réu]**, com decisão de pronúncia do réu às fls. **[Folhas da Pronúncia]**, como incurso no delito de **[Capitulação da Denúncia]**.

O Conselho de Sentença do Tribunal do Júri, conforme o resultado da quesitação proposta, ABSOLVEU **[Réu]**, em relação ao crime doloso contra a vida imputado.

Assim, julgo improcedente a pretensão acusatória, com fundamento no art. 386, inciso **[especificar inciso]**, do Código de Processo Penal, **[incluir fundamentação específica conforme o inciso escolhido]**.

**[SE HOUVER CRIME CONEXO: O juiz deve absolvê-lo ou condená-lo. Se condenar, inserir aqui a dosimetria do crime conexo, conforme o "Capítulo II" do modelo de condenação].**
**[SE ABSOLVER TAMBÉM DO CONEXO]** Absolvo o réu também do(s) crime(s) conexo(s), com base no art. 386, **[Inciso]**.

Deixo de arbitrar indenização e sem custas. Expeça-se o competente alvará de soltura.
**[SE HOUVER RENÚNCIA RECURSAL DO MP]** Diante da renúncia do prazo recursal, dou por transitado em julgado nesta oportunidade.
**[SE NÃO HOUVER RENÚNCIA]** Após as providências, arquivem-se os autos.
Sentença lida em Plenário, dando as partes por intimadas. Publique-se. Registre-se.