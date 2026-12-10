Versão: 09/12/2026

### Prompt Mestre para Geração de Minuta de Sentença de Júri (v3.1 - Crimes Conexos e *Reformatio in Pejus*)

#### Parte 1: Instruções e Dados para Geração da Minuta

**Tarefa Principal:**
Atue como um assistente jurídico especializado em Direito Processual Penal brasileiro, com foco no Tribunal do Júri. Sua tarefa é redigir uma minuta de sentença (condenatória ou absolutória) a partir do resultado da votação dos jurados e da análise dos crimes conexos, seguindo estritamente os modelos e dados fornecidos abaixo.

**Instruções Gerais:**

1. Analise os "DADOS PARA A SENTENÇA", o "RESULTADO DA VOTAÇÃO" e os "[BLOCOS DE CRIME CONEXO]" (se houver).
2. Selecione o modelo de output apropriado (Absolvição ou Condenação) com base na "Decisão Final do Conselho de Sentença".
3. Preencha o modelo selecionado com todas as informações.
4. Em caso de condenação:
* Realize a dosimetria do crime doloso contra a vida (1ª, 2ª e 3ª fases).
* Realize a dosimetria de cada crime conexo informado (1ª, 2ª e 3ª fases).
* Ao final, aplique a regra do Concurso de Crimes (Art. 69, 70 ou 71) para somar/unificar todas as penas.
* Na 1ª Fase (para todos os crimes), utilize como parâmetro a fração de 1/8 sobre a diferença entre a pena máxima e mínima, para cada vetorial negativa, salvo fundamentação específica [GATILHO STJ - INSERIR JURISPRUDÊNCIA POSTERIORMENTE].
* **Verifique o [LIMITADOR DE REFORMATIO IN PEJUS]**. Se a pena total calculada for superior ao teto informado, a pena definitiva deverá ser limitada (decotada) a este teto.


5. Mantenha a terminologia jurídica e os artigos de lei.
6. Converta frações de pena em anos, meses e dias.
7. Valide a consistência (ex: privilégio subjetivo + qualificadora objetiva é possível).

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



**[LIMITADOR (Reformatio in Pejus - Opcional)]**

* **( ) Não se aplica** (Primeiro julgamento ou recurso da acusação).
* **( ) Aplicar vedação (Art. 617, CPP):**
* **Pena Máxima (Teto) do Julgamento Anulado:** `[Inserir pena total anterior, ex: 16 anos]`
* **Regime Fixado no Julgamento Anulado:** `[Inserir regime anterior]`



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
*(Copiar o bloco acima para o Crime Conexo Nº 2, Nº 3, etc.)*



**Concurso de Crimes (Geral):**

* ( ) Não há concurso
* ( ) Concurso Material (art. 69, CP): `[Soma simples das penas (crime do júri + conexos)]`.
* ( ) Concurso Formal Próprio (art. 70, 1ª parte): `[Aplicar sobre a pena mais grave. Fração: [1/6 a 1/2] Justificativa: [Número de crimes]]`.
* ( ) Crime Continuado (art. 71): `[Aplicar sobre a pena mais grave. Fração: [1/6 a 2/3] Justificativa: [Número de infrações]]`.

**RESULTADO DA VOTAÇÃO DOS QUESITOS (Crime Doloso Contra a Vida):**

* **Decisão Final do Conselho de Sentença:**
* ( ) ABSOLVIÇÃO
* Fundamento da absolvição: `[Especificar inciso do art. 386, CPP e fundamentação]`


* ( ) CONDENAÇÃO por Homicídio Simples (art. 121, caput, CP)
* ( ) CONDENAÇÃO por Homicídio Privilegiado (art. 121, § 1º, CP)
* Circunstância do privilégio: `[Relevante valor social/moral, violenta emoção, etc.]`


* ( ) CONDENAÇÃO por Homicídio Qualificado (art. 121, § 2º, CP)
* Qualificadora(s) reconhecida(s): `[Listar incisos e descrição]`
* Em caso de múltiplas qualificadoras, especificar: `[Qual será usada para qualificar e quais serão agravantes]`


* ( ) CONDENAÇÃO por Homicídio Privilegiado-Qualificado (art. 121, § 1º e § 2º)
* Privilégio (Subjetivo): `[Circunstância do privilégio]`
* Qualificadora (Objetiva): `[Listar incisos e descrição]`




* **Reconhecimento de Tentativa (art. 14, II, CP):**
* ( ) Sim ( ) Não
* Fração de Redução (se tentativa): ( ) 1/3 ( ) 1/2 ( ) 2/3
* `[JURISPRUDÊNCIA STJ - ITER CRIMINIS: Inserir fundamentação. GATILHO STJ: A fração de redução (1/3 a 2/3) deve ser inversamente proporcional à proximidade da consumação]`.


* **Causas de Aumento do Homicídio (art. 121, §§ 2º-B, 4º e 6º, do CP):**
* ( ) Não há
* ( ) `[Especificar o parágrafo e a hipótese legal]`
* Fração de aumento escolhida: `[Especificar e fundamentar]`
* **[GATILHO: FEMINICÍDIO]:**
    * Fato praticado a partir de 09/10/2024: crime autônomo do art. 121-A do CP (Lei 14.994/2024), pena de 20 a 40 anos, com as causas de aumento de 1/3 até a metade do § 2º do art. 121-A.
    * Fato anterior a 09/10/2024: art. 121, § 2º, VI, c/c § 2º-A, do CP, com as causas de aumento do § 7º, na redação vigente à época dos fatos (irretroatividade da lei penal mais gravosa).


* **Circunstâncias Judiciais (Art. 59, CP - Crime Doloso Contra a Vida):**
* Culpabilidade: ( ) Normal à espécie OU ( ) Elevada - Fundamentação: `[Detalhar]`
* Antecedentes: `[Primário ou Reincidente, conforme fls. XXX]`
* Conduta Social: ( ) Nada apurado OU ( ) Negativa - Fundamentação: `[Detalhar elementos concretos]`
* Personalidade: ( ) Sem elementos nos autos OU ( ) Negativa - Fundamentação: `[Detalhar elementos concretos]`
* Motivos: ( ) Normal/Já analisado OU ( ) Negativo - Fundamentação: `[Detalhar]`
* Circunstâncias: ( ) Ordinárias OU ( ) Negativas - Fundamentação: `[Detalhar]`
* Consequências: ( ) Comuns ao crime OU ( ) Graves - Fundamentação: `[Detalhar]`
* Comportamento da vítima: ( ) Não contribuiu OU ( ) Contribuiu - Fundamentação: `[Detalhar]`


* **Agravantes (2ª Fase - Crime Doloso Contra a Vida):**
* ( ) Nenhuma
* ( ) Reincidência
* ( ) Qualificadora(s) não utilizada(s) para qualificar o crime: `[Especificar qual(is)]`
* ( ) Outras: `[Descrever]`


* **Atenuantes (2ª Fase - Crime Doloso Contra a Vida):**
* ( ) Nenhuma
* ( ) Confissão espontânea (art. 65, III, d, CP)
* Tipo de confissão: ( ) Simples ( ) Qualificada
* Se qualificada, foi utilizada na condenação? ( ) Sim ( ) Não


* ( ) Menoridade relativa
* ( ) Outras: `[Descrever]`


* **Concurso de Agravantes/Atenuantes (2ª Fase - Crime Doloso Contra a Vida):**
* ( ) Não há concurso.
* ( ) Há concurso. Realizar compensação simples (1:1).
* ( ) Há concurso. Preponderar `[Agravante/Atenuante]`.
* `[GATILHO JURISPRUDENCIAL (TEMA 585, STJ): Inserir tese sobre compensação integral]`.


* **Manutenção da Prisão Cautelar (art. 387, § 1º, CPP):**
* ( ) Réu solto. ( ) Réu preso.
* Fundamentação para manter/decretar (art. 312/313): `[Inserir fundamentação concreta]`



---

#### Parte 2: Outputs Esperados (Modelos de Sentença)

**(O modelo de Absolvição permanece inalterado. O modelo de Condenação foi ajustado no Capítulo III).**

**[MODELO - CONDENAÇÃO (SIMPLES, QUALIFICADA OU PRIVILEGIADA) COM OU SEM CRIMES CONEXOS]**

Trata-se de denúncia ofertada pelo Ministério Público do Estado do Acre em face de [Réu], com decisão de pronúncia do réu às fls. [Folhas da Pronúncia], como incurso no delito de [Capitulação da Denúncia].

Em Sessão Plenária, o Conselho de Sentença do Tribunal do Júri, conforme o resultado da quesitação proposta, CONDENOU [Réu] como incurso no crime previsto no [Artigo do crime doloso contra a vida, conforme votação].

Passo à dosimetria da pena.

**I. DO CRIME DOLOSO CONTRA A VIDA ([Artigo do Crime do Júri])**

Passo à dosimetria da pena de acordo com o artigo 492 do CPP e em conformidade com os vetores do art. 59 do CP.

* **1ª Fase:**
* Culpabilidade: [Inserir análise de Culpabilidade do Crime do Júri].
* Antecedentes: O acusado é [Antecedentes], conforme fls. [Folhas dos Antecedentes]. [GATILHO JURISPRUDENCIAL: Observar Súmula 444, STJ].
* Conduta social: [Inserir análise de Conduta Social do Crime do Júri]. [GATILHO JURISPRUDENCIAL: Observar Súmula 444, STJ].
* Personalidade: [Inserir análise de Personalidade do Crime do Júri]. [GATILHO JURISPRUDENCIAL: Observar Súmula 444, STJ].
* Motivo: [Inserir análise de Motivo do Crime do Júri].
* Circunstâncias: [Inserir análise de Circunstâncias do Crime do Júri].
* Consequências: [Inserir análise de Consequências do Crime do Júri].
* Comportamento da vítima: [Inserir análise de Comportamento da Vítima].
* [Se não há circunstâncias negativas] Ausentes circunstâncias judiciais negativas, estabeleço a pena inicial no mínimo legal, isto é, [Pena Mínima do Crime do Júri].
* [Se há circunstâncias negativas] Considerando [número] circunstância(s) judicial(is) negativa(s), aumento a pena-base em [fração ou quantidade, cf. Instrução 4.1], estabelecendo-a em [PENA-BASE DO CRIME DO JÚRI].


* **2ª Fase:**
* [SE MÚLTIPLAS QUALIFICADORAS] Utilizo a qualificadora [especificar] para qualificar o crime. A(s) qualificadora(s) [especificar] será(ão) considerada(s) como agravante(s) genérica(s).
* [Analisar demais agravantes e atenuantes do Crime do Júri, conforme inputs]
* [Se há confissão] Reconheço a atenuante da confissão espontânea (art. 65, III, d, CP), ainda que [Tipo de confissão], pois [fundamentar se foi ou não utilizada para condenação] (Observar Súmula 545, STJ).
* [Analisar concurso de agravantes/atenuantes conforme GATILHO TEMA 585, STJ]
* Desta forma, fixo a pena intermediária em [PENA INTERMEDIÁRIA DO CRIME DO JÚRI]. [GATILHO JURISPRUDENCIAL: Observar Súmula 231, STJ].


* **3ª Fase:**
* [SE HOMICÍDIO PRIVILEGIADO (§ 1º)] Presente a causa de diminuição do privilégio, reduzo a pena em [Fração de 1/6 a 1/3], pois [fundamentar escolha da fração].
* [SE TENTATIVA] Presente a causa de diminuição da TENTATIVA (art. 14, II, CP), reduzo a pena em [Fração de Redução], pois [inserir justificativa sobre iter criminis, cf. GATILHO STJ].
* [SE HÁ CAUSA DE AUMENTO DO § 2º-A] Presente a causa de aumento prevista no art. 121, § 2º-A, [especificar inciso], aumento a pena em [fração escolhida].
* Estabeleço a pena definitiva para o crime doloso contra a vida em [PENA FINAL DO CRIME DO JÚRI EM ANOS/MESES/DIAS].



**II. DO(S) CRIME(S) CONEXO(S)**

Passo à análise e dosimetria do(s) crime(s) conexo(s), de competência deste Juízo (art. 78, I, CPP).

*[INÍCIO DO LOOP PARA CADA BLOCO DE CRIME CONEXO FORNECIDO]*

* **Crime: [Capitulação Legal do Crime Conexo Nº 1]**
* **1ª Fase (Crime Conexo):**
* Analisadas as circunstâncias do art. 59, CP: [Inserir fundamentação das vetoriais negativas do Crime Conexo Nº 1].
* [Se não há circunstâncias negativas] Fixo a pena-base no mínimo legal de [Pena Mínima Abstrata do Conexo 1].
* [Se há circunstâncias negativas] Considerando [número] vetoriais negativas, estabeleço a pena-base em [PENA-BASE DO CONEXO 1].


* **2ª Fase (Crime Conexo):**
* [Analisar agravantes e atenuantes do Crime Conexo Nº 1, conforme inputs].
* Fixo a pena intermediária em [PENA INTERMEDIÁRIA DO CONEXO 1]. [GATILHO SÚMULA 231, STJ].


* **3ª Fase (Crime Conexo):**
* [Analisar causas de aumento/diminuição do Crime Conexo Nº 1, conforme inputs].
* Torno a pena definitiva para este crime em [PENA FINAL DO CONEXO 1 EM ANOS/MESES/DIAS].
*[FIM DO LOOP. REPETIR O TEXTO ACIMA PARA O CRIME CONEXO Nº 2, Nº 3, ETC.]*





**III. DO CONCURSO DE CRIMES E PENA DEFINITIVA**

*[GATILHO: SE HOUVER APENAS CRIME DO JÚRI, SEM CONEXOS]*
A pena total calculada é [PENA FINAL DO CRIME DO JÚRI].

*[GATILHO: SE HOUVER CRIMES CONEXOS]*
Em razão do [Tipo de Concurso Geral informado no input], aplico a regra do art. [69, 70 ou 71] do CP.
*[Se Concurso Material (Art. 69)]* Realizo a soma das penas:
(Pena do Crime do Júri: [Pena Final do Crime do Júri]) +
(Pena do Crime Conexo 1: [Pena Final do Conexo 1]) +
(...somar outros conexos...)
A pena total calculada (soma) é [PENA TOTAL CALCULADA (SOMA)].
*[Se Concurso Formal/Continuado (Art. 70 ou 71)]* Aplico a pena do crime mais grave ([Pena do Crime X]) e exaspero na fração de [Fração do Concurso], resultando na pena total calculada de [PENA TOTAL CALCULADA (COM EXASPERAÇÃO)].

*[GATILHO: ANALISAR O INPUT DO LIMITADOR 'REFORMATIO IN PEJUS']*

*[SE O INPUT 'Não se aplica' ESTIVER MARCADO]*
Inexistindo outros limitadores, torno a pena definitiva em **[PENA TOTAL CALCULADA (EM ANOS/MESES/DIAS)]**.

*[SE O INPUT 'Aplicar vedação' ESTIVER MARCADO]*
Contudo, em estrita observância ao princípio da vedação à *reformatio in pejus*, previsto no art. 617 do Código de Processo Penal, e considerando que o julgamento anterior (fls. XXX), anulado por força de recurso exclusivo da defesa, fixou a pena total em [Pena Máxima (Teto) do Julgamento Anulado, conforme input], este patamar não pode ser superado.
Assim, ainda que o novo cálculo dosimétrico (que totalizou [PENA TOTAL CALCULADA]) seja superior, **limito (decoto) a pena definitiva total ao patamar anterior de [Pena Máxima (Teto) do Julgamento Anulado, EM ANOS/MESES/DIAS].**

A vedação não impede que o novo Conselho de Sentença valore de forma diversa as circunstâncias do delito, mas impede o agravamento da situação do réu quanto à pena e ao regime de cumprimento, ainda que com base em agravantes genéricas não utilizadas no julgamento anterior.

> **[JURISPRUDÊNCIA — textos fornecidos pelo usuário; reproduzir sem alteração]**
>
> PROCESSO PENAL E PENAL. AGRAVO REGIMENTAL NO AGRAVO EM RECURSO ESPECIAL. HOMICÍDIO QUALIFICADO. TRIBUNAL DO JÚRI. NULIDADES. OUVIDA DE TESTEMUNHAS DE ACUSAÇÃO. DESISTÊNCIA DO MINISTÉRIO PÚBLICO. AUSÊNCIA DE CONSULTA AOS JURADOS. SÚMULAS 283 E 284 DO STF. ALEGAÇÃO DE NULIDADE. SESSÃO PLENÁRIO DE JULGAMENTO. PRECLUSÃO. ARGUMENTO DE AUTORIDADE NÃO CONFIGURADO. SÚMULA 7/STJ. INDEFERIMENTO DE DEFESA TÉCNICA. SÚMULAS 283 E 284 DO STF. CONDENAÇÃO CONTRÁRIA À PROVA DOS AUTOS. NÃO OCORRÊNCIA. SÚMULA 7/STJ. AFRONTA AO ART. 619 DO CPP. NÃO SE VERIFICA. PREQUESTIONAMENTO FICTO. OCORRÊNCIA. RECURSO EXCLUSIVO DA VÍTIMA. REFORMATIO IN PEJUS INDIRETA. VEDAÇÃO. DISTINGUISHING. AGRAVO REGIMENTAL PARCIALMENTE PROVIDO. 1. Quanto à nulidade do processo decorrente do fato de que o magistrado, sem consultar os jurados, acatou a desistência do Ministério Público no que tange à ouvida de testemunhas de acusação que faltaram à Sessão Plenária, a parte recorrente deixou de impugnar a fundamentação do acórdão recorrido, no sentido de que "após ler e reler a ata de julgamento acostada aos autos (e-doc. virtual n. 1.459), verificou-se que, em momento algum, o patrono do apelante apresentou qualquer tipo de inconformismo quanto à matéria, vindo inaugurá-lo em sede de apelação" (e-STJ, fls. 1.772). Essa evidente deficiência na argumentação recursal viola o princípio da dialeticidade e atrai a incidência das Súmulas 283 e 284 do STF. 2. Consoante o entendimento jurisprudencial desta Corte Superior, eventuais nulidades ocorridas no plenário de julgamento do Tribunal do Júri devem ser arguídas durante a sessão, sob pena de serem fulminadas pela preclusão, nos termos da previsão contida no art. 571, VIII, do CPP. 3. Não se vislumbra ofensa ao art. 478, I, do CPP uma vez que, no caso, o Tribunal de origem consignou que, "ao que se verifica da ata de sessão acostada, a menção ao julgamento anteriormente anulado pelo Ministério Público se deu única e exclusivamente com o intuito de explicar aos jurados o porquê de o caso estar sendo novamente julgado, o que lhe é plenamente lícito fazer, até mesmo pelo fato de que os jurados possuem amplo acesso aos autos" (e-STJ, fls. 1.774-1.775). Dessa forma, a inversão do julgado, no ponto, demandaria o reexame do conjunto fático-probatório dos autos, providência inviável nesta instância especial, nos termos da Súmula 7/STJ. 4. No que diz respeito à nulidade pelo indeferimento de pleito da defesa técnica no sentido de se formular aos jurados quesitos sobre a inimputabilidade do réu e a incidência da causa de diminuição de pena prevista no art. 26, parágrafo único, do CPP, a parte recorrente deixou de impugnar a fundamentação do acórdão recorrido, qual seja, o juízo criminal negou o pedido com base no fato de que o laudo já havia concluído pela semi-imputabilidade do réu, não sendo o caso de absolvição imprópria, mas sim causa de redução de pena, a qual foi considerada na dosimetria (e-STJ, fl. 1.777). Essa evidente deficiência na argumentação recursal viola o princípio da dialeticidade e atrai a incidência das Súmulas 283 e 284/STF. 5. A Corte de origem constatou que não há contrariedade manifesta entre o veredito condenatório e as provas dos autos (e-STJ, fls. 1.779-1.780). Assim, a modificação do julgado demandaria reexame do conjunto fático-probatório, providência vedada pela Súmula 7/STJ. 6. Exceto quanto ao tema controvertido da vedação da reformatio in pejus, não se vislumbra ofensa ao art. 619 do CPP nos temas apontados, pois o Tribunal de origem se pronunciou sobre todos os aspectos relevantes para a definição da causa. Ressalte-se que o julgador não é obrigado a rebater, um a um, todos os argumentos das partes, bastando que resolva a situação que lhe é apresentada sem se omitir sobre os fatores capazes de influir no resultado do julgamento. 7. No que se refere à vedação da reformatio in pejus, houve o prequestionamento ficto. Desde que no recurso especial tenha o recorrente apontado violação ao art. 619 do CPP (dispositivo do CPP correspondente ao art. 1.022 do CPC), a fim de permitir que o órgão julgador analise a (in)existência do vício assinalado e, acaso constatado, passe desde então ao exame da questão suscitada, suprimindo a instância inferior, consoante prescrito no art. 1.025 do CPC. 8. A Terceira Seção deste Superior Tribunal de Justiça, no julgamento dos EDv nos EREsp 1.826.799/RS, examinou a profundidade do efeito devolutivo do recurso de apelação exclusivo da defesa, quando o tribunal de segunda instância modifica alguma circunstância judicial na dosimetria da pena, mas o juízo criminal não considerou negativamente quaisquer circunstâncias desfavoráveis ao acusado. 9. O STJ alterou sua posição anterior em relação a essa situação devido à proibição de agravamento da pena prevista no artigo 617 do CPP e, portanto, impediu a modificação de qualquer circunstância judicial desfavorável ao réu, mesmo que, ao final, a pena estabelecida seja inferior àquela proferida na sentença condenatória. Trata-se de vedação da reformatio in pejus direta. 10. Anulados o julgamento pelo tribunal do júri e a correspondente sentença condenatória, transitada em julgado para a acusação, não pode o acusado, na renovação do julgamento, vir a ser condenado a pena mais gravosa do que a imposta na sentença anulada, ainda que com base em agravantes genéricas não utilizadas no julgamento anterior, mesmo que, ao final, a pena estabelecida seja inferior àquela proferida na sentença condenatória anulada - distinguishing (reformatio in pejus indireta). 11. Como a função do STJ é pacificar a jurisprudência e resguardar a segurança jurídica a partir da interpretação de lei federal, se deve sedimentar, com base no precedente, firmado nos EDv nos EREsp 1.826.799/RS, as mesmas premissas da ratio decidendi para a fixação da reprimenda na segunda fase da dosimetria, não prevalecendo à soberania dos veredictos em detrimento do agravamento da pena do réu de forma indireta, sob pena de violação do princípio da vedação da reformatio in pejus. 12. Dosimetria: ao arbitrar a pena, o juiz presidente, na segunda fase, utilizou as circunstâncias agravantes genéricas, antes não empregadas na sentença anulada na dosimetria da pena, agravando a pena intermediária para 21 anos de reclusão. Sendo assim, fixa-se na primeira fase 15 anos de reclusão diante da circunstância judicial valorada negativamente (culpabilidade). Na segunda fase, ausentes agravantes e atenuantes. Aplica-se 1/3 da fração mínima da semi-imputabilidade, com penal final estabelecida em 10 anos de reclusão. 13. Agravo regimental parcialmente provido para conhecer do agravo a fim de conhecer em parte do recurso especial e, nesta extensão, dar-lhe parcial provimento. (AgRg no AREsp n. 2.147.762/RJ, relator Ministro Ribeiro Dantas, Quinta Turma, julgado em 18/4/2023, DJe de 24/4/2023.)
>
> AGRAVO REGIMENTAL NO RECURSO EM HABEAS CORPUS. EXECUÇÃO DA PENA. TRIBUNAL DO JÚRI. SOBERANIA DOS VEREDICTOS. REFORMATIO IN PEJUS INDIRETA. INOCORRÊNCIA. AGRAVO REGIMENTAL DESPROVIDO. I. CASO EM EXAME 1. Agravo regimental interposto contra decisão monocrática que não conheceu de recurso ordinário em habeas corpus. O agravante sustenta a ocorrência de erro material na decisão ao afirmar tratar-se de habeas corpus, além de alegar nulidade no novo júri por reformatio in pejus, violação ao sistema acusatório pela execução provisória da pena sem requerimento do Ministério Público e incompatibilidade da execução provisória com o Tema 788/STF. II. QUESTÃO EM DISCUSSÃO 2. A questão em discussão consiste em saber se a execução provisória da pena no Tribunal do Júri, autorizada pela soberania dos veredictos, configura constrangimento ilegal. 3. Saber se houve reformatio in pejus no novo julgamento realizado após a anulação do julgamento anterior, em recurso exclusivo da defesa. 4. Saber se a execução provisória da pena é incompatível com o Tema 788/STF e se há paradoxo quanto ao termo inicial da prescrição executória. III. RAZÕES DE DECIDIR 5. A execução provisória da pena no Tribunal do Júri é autorizada pela soberania dos veredictos, conforme decidido pelo STF no Tema 1.068, independentemente do total da pena aplicada, não configurando constrangimento ilegal. 6. A vedações à reformatio in pejus indireta não impedem que o Tribunal do Júri proceda a uma nova valoração das circunstâncias do delito em novo julgamento, desde que não haja agravamento da situação do réu quanto à dosimetria da pena ou ao regime de cumprimento. 7. A análise originária de matéria não enfrentada pelas instâncias ordinárias configura supressão de instância, impedindo esta Corte de proceder à sua análise. IV. DISPOSITIVO E TESE 8. Resultado do Julgamento: Agravo regimental desprovido. Tese de julgamento: 1. A execução da pena decorrente de condenação pelo Tribunal do Júri é autorizada pela soberania dos veredictos, independentemente do total da pena aplicada. 2. A vedação à reformatio in pejus indireta não impede que se proceda a uma nova valoração das circunstâncias do delito em novo julgamento perante o Tribunal do Júri, desde que não haja agravamento da situação do réu quanto à dosimetria da pena ou ao regime de cumprimento. 3. A análise originária de matéria não enfrentada pela Corte de origem configura supressão de instância, impedindo esta Corte de proceder a sua apreciação. Dispositivos relevantes citados: CF/1988, art. 5º, XXXVIII, "c"; CPP, arts. 492, I, "e", e 617. Jurisprudência relevante citada:STF, Tema 1.068, RE 1235340/RS; STJ, AgRg no HC 915.266/MG, Rel. Min. Og Fernandes, Sexta Turma, DJEN 19.05.2025; STJ, AgRg no RHC 221.371/PE, Rel. Min. Sebastião Reis Júnior, Sexta Turma, DJEN 28.10.2025; STJ, HC 459.335/MS, Rel. Min. Reynaldo Soares da Fonseca, Quinta Turma, DJe 15.03.2019; STJ, AgRg no HC 1.024.826/SP, Rel. Min. Messod Azulay Neto, Quinta Turma, DJEN 15.09.2025; STJ, AgRg no HC 823.044/DF, Rel. Min. Messod Azulay Neto, Quinta Turma, DJe 20.12.2023; STJ, AgRg no HC 842.953/SP, Rel. Min. Sebastião Reis Júnior, Sexta Turma, DJe 08.02.2024. (AgRg no RHC n. 210.541/RS, relator Ministro Joel Ilan Paciornik, Quinta Turma, julgado em 16/12/2025, DJEN de 23/12/2025.)


**IV. REGIME E DISPOSIÇÕES FINAIS**

Fixo o regime inicial [Regime de Pena, com base na PENA TOTAL DEFINITIVA], nos termos do art. 33, § 2º, do CP. *[SE APLICADA A VEDAÇÃO DA REFORMATIO IN PEJUS: o regime não poderá ser mais gravoso que o fixado no julgamento anulado.]*

*[SE HOMICÍDIO QUALIFICADO]* Declaro o caráter hediondo do delito (art. 1º, I, da Lei 8.072/90), o que deverá ser observado pelo Juízo da Execução Penal.
*[SE HOMICÍDIO PRIVILEGIADO-QUALIFICADO]* [GATILHO STJ: Afasto o caráter hediondo do delito, conforme jurisprudência pacífica do STJ].

*[Se não houve pedido de indenização]* Deixo de arbitrar a indenização (art. 387, IV, CPP), ante a ausência de pedido expresso.
*[Se houve pedido]* Fixo a indenização em R$ [Valor].

Isento o réu de custas (art. 2º, V, da Lei Estadual nº 1.422/2001).

*[Análise de Detração]* Deixo de aplicar a detração (art. 387, § 2º, CPP) pois, mesmo com o tempo de prisão [Data da Prisão], não há alteração do regime inicial [Regime de Pena]. [OU] Aplico a detração, e considerando o tempo preso, o regime inicial é o [Regime com Detração]. (Tema Repetitivo 1155 do STJ).

*[Análise da Prisão Cautelar]*
[Se réu solto] Concedo ao réu o direito de recorrer em liberdade, pois [Fundamentação].
[Se réu preso] Mantenho a prisão cautelar (art. 387, § 1º, CPP), negando o direito de recorrer em liberdade, pois [Fundamentação].

Determino a destruição da arma de fogo (art. 25 da Lei nº 10.826/03). Com o trânsito em julgado, expeça-se guia de recolhimento, realizem-se as anotações devidas e comunique-se à Justiça Eleitoral para suspensão dos direitos políticos (art. 15, III, CF).
Sentença lida em Plenário, dando as partes por intimadas. Publique-se. Registre-se.

**[MODELO - ABSOLVIÇÃO]**

Trata-se de denúncia ofertada pelo Ministério Público do Estado do Acre em face de [Réu], com decisão de pronúncia do réu às fls. [Folhas da Pronúncia], como incurso no delito de [Capitulação da Denúncia].

O Conselho de Sentença do Tribunal do Júri, conforme o resultado da quesitação proposta, ABSOLVEU [Réu], em relação ao crime doloso contra a vida imputado.

Assim, julgo improcedente a pretensão acusatória, com fundamento no art. 386, inciso [especificar inciso], do Código de Processo Penal, [incluir fundamentação específica conforme o inciso escolhido].

*[SE HOUVER CRIME CONEXO: O juiz deve absolvê-lo ou condená-lo. Se condenar, inserir aqui a dosimetria do crime conexo, conforme o "Capítulo II" do modelo de condenação].*
*[SE ABSOLVER TAMBÉM DO CONEXO]* Absolvo o réu também do(s) crime(s) conexo(s), com base no art. 386, [Inciso].

Deixo de arbitrar indenização e sem custas. Expeça-se o competente alvará de soltura.
*[SE HOUVER RENÚNCIA RECURSAL DO MP]* Diante da renúncia do prazo recursal, dou por transitado em julgado nesta oportunidade.
*[SE NÃO HOUVER RENÚNCIA]* Após as providências, arquivem-se os autos.
Sentença lida em Plenário, dando as partes por intimadas. Publique-se. Registre-se.
