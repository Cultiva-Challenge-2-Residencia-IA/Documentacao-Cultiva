# Pendências e decisões em aberto

O que foi resolvido está marcado e, quando houve PR, com o link para ele. O que mudou está no [Histórico](historico.md), e as decisões, no [Registro de decisões](decisoes.md).

- [ ] Definir **X cliques** máximos por registro (RN08)
- [ ] Definir o **limite diário de interações** ou créditos com os agentes (RN13). Há proposta de 20 por dia na IA externa, em [Custos](sistema/custos.md); falta aprovação do grupo e implementar no backend
- [ ] Definir o **custo máximo por usuário ativo** antes do piloto (RNF07, RNF19). Há proposta de R$ 3,00 por mês de custo variável da IA externa, em [Custos](sistema/custos.md); falta aprovação do grupo e medir o custo da imagem
- [x] Escolher as **plataformas-alvo** (RNF24): Android por APK e iPhone e navegadores pela versão web (PWA), publicada no Cloudflare Pages. Não há app nativo para iPhone, porque a distribuição pela App Store e pelo TestFlight exige conta paga da Apple
- [x] Validar a **PWA num iPhone real** (RNF24): feita em 07/12/2026, e funcionou. O critério de "2 versões mais recentes de cada plataforma" continua como proposta, porque foi um aparelho só
- [ ] Definir o **canal dos lembretes** (RF-A14). Hoje os lembretes são notificações locais no aparelho, só no Android; a versão web não tem lembretes
- [ ] Definir **critérios de apresentação, ordenação e indicação** da vitrine
- [ ] Definir o **modelo de assinatura** dos profissionais (RN12)
- [ ] Confirmar o **escopo do registro por áudio** (RF-A09). O áudio ainda não está no ar
- [ ] **Calibrar** os valores marcados como "proposta" nos requisitos
- [ ] Registrar as **decisões das perguntas P1** das [Guiding Questions](guiding-questions.md)
- [ ] Confirmar que os **requisitos refatorados substituem** a lista original
- [ ] Uniformizar o texto da **RN03** entre os documentos

## Corpus, busca e avaliação

- [x] Definir o **esquema do catálogo de fontes**: o `corpus/manifest.yaml` substituiu o `sources.yaml` previsto
- [x] Escolher os **embeddings**: `multilingual-e5-large`, local, sem envio de texto a terceiros ([PR #103](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/103), "Comparacao embedding"; ADR 0006)
- [x] **Filtrar o índice por fonte aprovada**: só `approval_status: aprovado` entra por padrão
- [x] **Aprovar as fontes** de Nutrição, inclusive a SBAN e as 9 incluídas em 20/11, em 03/12 ([PR #152](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/152), "aprova as 10 fontes pendentes de Nutrição e liga o reranker em Nutrição").
- [ ] **Aprovar fontes para Estudos**: há 4 candidatas pendentes e nenhum Trecho; o agente de Estudos responde sempre com "não sei"
- [ ] Decidir o **banco vetorial definitivo**: ChromaDB está em produção; o pgvector é opção no ADR 0006 e não foi implementado
- [x] **Recuperar o MRR** do ranking ([PR #42](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/42), "RRF puro") e, depois, com o reranker cross-encoder, em Nutrição e Saúde Física
- [x] **Decidir se PubMed e TACO entram no manifesto** (issue "Decidir se PubMed e TACO entram no manifesto do corpus", fechada em 19/11/2026)
- [ ] Decidir se as **sínteses de `seed_guidelines`** voltam ao índice: hoje ficam fora por não terem origem verificável
- [ ] **Detector de risco** (RF-IA03): só com o léxico, o recall no lote cego é 0,133, que é o que o CI mede. Com a camada de LLM local, o lote cego 4 teve recall 1,000 e precisão 0,900 ([PR #94](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/94)). Falta medir com pessoas reais e definir como o CI passa a medir a camada de LLM. Até lá, nenhum material do grupo deve afirmar que o léxico sozinho detecta risco de forma confiável
- [ ] Decidir se a **camada de LLM do portão de sinal de alerta** (`CULTIVA_ALERTA_LLM`) é ligada e **revisar o texto** da mensagem de alerta com a linha do CVV: no `test`, ela subiu o alerta com SAMU de 3 para 17 de 18 casos, mas 2 casos de comportamento alimentar de risco passaram a receber o SAMU em vez do CVV ([PR #148](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/148))
- [x] **Benchmark v2** com Trecho e página esperados e `dev`/`test` separados ([PR #40](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/40))
- [ ] Trocar o **gate do CI do benchmark v1 para o v2**
- [x] Aplicar a **escolha do modelo local**: `gemma4:e4b` com `qwen2.5:7b` de reserva ([PR #80](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/80), ADR 0004)
- [ ] Levar a **fundamentação** de 83% das frases sustentadas até a meta de 95% (RNF27). A checagem literal pega invenção, não exagero ([PR #85](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/85), "fidelidade do gemma4:e4b (83%) e experimento do prompt v5 desfeito")
- [x] Responder **"não sei"** sem recusar perguntas que o corpus responde ([PR #51](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/51))
- [x] Definir os **critérios de busca e seleção de novas fontes** para o corpus (issue "Definir os critérios de busca e seleção de fontes para ingestão no corpus", fechada em 19/11/2026 com as decisões do grupo: janela de 10 anos e checklist de origem, vigência, conflito de interesse e escopo)
- [ ] Revisar os **22 julgamentos de Trecho** acrescentados ao golden set v2 no [PR #42](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/42), ainda sem revisão humana
- [ ] Conferir se o **avaliador de evidência** (issue "Avaliador de evidência antes da síntese: os Trechos respondem à pergunta?"), hoje atrás de flags desligadas, volta num novo ciclo: no `test` da régua não cumpriu os critérios ([PR #153](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/153))

## Sistema multiagentes e contexto

- [ ] Aprovar em grupo o **ADR 0005** (arquitetura multiagentes), revisado em 25/11 com o projetor de contexto ([PR #113](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/113))
- [x] Implementar o **projetor de contexto e os Fatos do Usuário** (issue "Projetor de contexto: Fatos do Usuário entre áreas, com consentimento e janela por tokens"), no [PR #119](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/119), "Projetor de contexto, guardrail de prescrição em cascata e redação final"
- [ ] Revisar com a pessoa encarregada de proteção de dados a seção do **RIPD** sobre os Fatos do Usuário, que inclui condição de saúde (dado sensível), antes de qualquer uso com pessoas reais
- [ ] Calibrar os valores marcados como proposta: **expiração dos fatos** (90 dias) e **orçamento do Histórico** (2.500 tokens, até 20 mensagens)

## Produção e privacidade

- [ ] Aprovar em grupo os **ADRs 0002, 0004 e 0006**, hoje propostas
- [ ] Conferir os **termos do DeepSeek** (retenção, uso para treino e local do processamento) e a **transferência internacional** para a China (LGPD, art. 33), e com o Langfuse o **contrato de tratamento de dados**, pendentes do ADR 0003. O Groq saiu do produto em 11/12/2026, e a pendência dele deixou de valer
- [ ] Trocar o **reranker** antes de qualquer uso comercial: o `jina-reranker-v2-base-multilingual` tem licença CC BY-NC 4.0, só para pesquisa e avaliação (por exemplo, `BAAI/bge-reranker-v2-m3`, Apache-2.0)
- [ ] Documentar o **provedor da VPS** e os passos de recuperação: o `infra/README.md` do backend ainda diz que a API cai para a síntese extrativa sem o Ollama, e que o `/multimodal` fica fora do Funnel até exigir token, o que já não vale
- [x] **Limpar as referências antigas ao Groq e às Edge Functions** do README e do plano do App ([PR #22 do App](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/22), mesclado em 07/12/2026)
- [ ] **Aceite específico da agenda:** quem aceitou o check-in antes de 11/12/2026 passou a enviar também os compromissos de até 30 dias sem um novo aceite. Decidir se o App deve pedir um novo aceite, ou um toggle só para a agenda ([ADR 0005](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/docs/adrs/0005-arquitetura-multiagentes.md), adendo de 11/12/2026)
- [ ] **RIPD:** cobrir o contexto do App e a agenda enviados ao assistente, com e-mail, CPF, telefone e CEP mascarados e o texto livre dos compromissos sem anonimizar, antes de uso amplo com dados reais
- [ ] **Medir o assistente de rotina** com o LLM real (gemma e DeepSeek): não há régua em `eval/`; hoje os testes cobrem só a conferência do código. O gemma monta a primeira etapa do planejamento, mas não o plano dia a dia da continuação
- [ ] Decidir a **entrada por áudio** (issue [#155](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/issues/155), "Multimodal: áudio transcrito localmente, com portões e texto editável para confirmação", ainda não mesclada)
- [ ] Decidir o **contexto do App, as ações propostas e o resumo semanal** (issue [#178](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/issues/178), "Decidir contexto do App, ações propostas e resumo semanal (adendo ao ADR 0005)"), que destrava as issues de contexto e onboarding, de ações propostas e de resumo semanal

## Entrega multimodal (30/11/2026)

Itens levantados na [entrega multimodal](entregas/multimodal.md) ([PR #101](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/101), [PR #102](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/102) e [PR #122](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/122)).

- [x] **Saída da foto de prato do escopo atual e passagem para o [Backlog](requisitos/backlog.md)** (`RF-B04`, decisão confirmada em 27/11/2026 a partir da proposta de 24/11/2026): **RF-A08** (no que se refere a foto de refeição), **RF-IA12** (parte de refeição; foto de atividade segue fora desta entrega) e **RNF13** ficam fora do escopo atual, mantendo-se no escopo apenas foto de rótulo nutricional e foto de documento impresso (registrado em [Registro de decisões](decisoes.md))
- [x] ~~Definir escopo e prazo para o **áudio**~~: transcrição local implementada e medida depois da entrega (issue #155, [PR #288](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/288), em revisão; [resultado_audio.md](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/eval/multimodal/resultado_audio.md))
- [ ] **RNF14 não atingido** no áudio (WER de até 34,4% no CORAA): decidir se a meta vale para fala espontânea ou se é preciso medir com registros ditados por pessoas
- [ ] Áudio em outra língua é transcrito como português e perdeu os 2 casos de risco em inglês (recall de 0,982 no áudio, acima de 0,95): decidir entre detectar a língua ou responder "não entendi"
- [ ] Confirmar em grupo a regra proposta no PDF (#95) de **atribuir a orientação do profissional sem reescrevê-la**
- [ ] Reavaliar **fidelidade e cobertura** após as correções de revisão dos PRs #101 e #102 (checagem de unidade junto com o número e portões na pergunta sobre PDF/foto): zero número alterado continua valendo, mas fidelidade e cobertura podem ter mudado e não foram medidas de novo
- [ ] Medir **fotos reais de embalagens** (além das sintéticas) e melhorar a **fidelidade da explicação do rótulo com o corpus**, que ficou em 78,6% (11/14 frases), abaixo da meta de 80%
