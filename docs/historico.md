# Histórico de mudanças

O que mudou nos repositórios [CultivaProjetoFase1](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1) (backend de IA) e [App](https://github.com/Cultiva-Challenge-2-Residencia-IA/App) depois de cada entrega, do mais recente para o mais antigo. Cada linha aponta para o PR com os detalhes, os testes e as limitações.

## Depois de 07/12/2026 (08/12 a 11/12/2026)

O sistema ganhou a escolha entre o gemma local e o DeepSeek, o Groq saiu do produto, o App passou a pedir o onboarding e os consentimentos por área, e o chat ganhou o assistente de rotina com a agenda do mês. Os PRs abaixo são os principais do período, do mais recente para o mais antigo; as atualizações de dependências e os ajustes pequenos estão na lista de PRs de cada repositório. O estado resultante está em [Sistema em produção](sistema/index.md).

### Modelos e chat

| Data | PR | O que mudou |
|---|---|---|
| 11/12/2026 | [#284](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/284) | Release da `develop` para a `main`: deploy por imagem no GHCR, alertas e vigia, registros e agenda no chat |
| 11/12/2026 | [#269](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/269) | Assistente de rotina: responde perguntas sobre os próprios registros do App e conduz o planejamento da semana, das refeições e da lista de compras, com o tom do Perfil, a hora local e a agenda de 30 dias no check-in. O que precisa de fonte segue para os agentes. Na `main` da API desde o release #284; a agenda e a hora local dependem da próxima versão do App |
| 11/12/2026 | [#262](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/262) | Release da `develop` para a `main`: DeepSeek, saída do Groq e melhorias de resposta |
| 11/12/2026 | [#261](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/261) | Remove o Groq do produto: sem reserva automática, só a escolha da pessoa envia ao DeepSeek |
| 11/12/2026 | [#260](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/260) | Liga por padrão as cinco técnicas de melhoria da resposta |
| 11/12/2026 | [#254](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/254) | Modelo escolhido por mensagem (`modelo`), com o DeepSeek desligado por padrão |
| 11/12/2026 | [#258](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/258) | Não libera atividade a quem cita um sintoma e pede permissão |
| 11/12/2026 | [#252](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/252) | Bloqueia a resposta que liberaria um alimento com restrição ou alergia |

### Documentação e ADRs

| Data | PR | O que mudou |
|---|---|---|
| 11/12/2026 | [#263](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/263) | Aprovação dos adendos do DeepSeek e da saída do Groq no ADR 0003 |
| 11/12/2026 | [#259](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/259) | Escolha entre gemma e DeepSeek no ADR 0003 |

### Infra e operação

| Data | PR | O que mudou |
|---|---|---|
| 11/12/2026 | [#283](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/283) | Alertas pelo Telegram, vigia da VPS, drift semanal e painel do DeepSeek |
| 11/12/2026 | [#271](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/271) | Publica a imagem no GHCR e volta sozinho para a tag anterior no deploy |

### App (repositório App)

| Data | PR | O que mudou |
|---|---|---|
| 11/12/2026 | [#57](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/57) | Envia a agenda de hoje e dos próximos 30 dias, e a hora local, no check-in do contexto da IA; texto de consentimento atualizado e termo na versão `2026-12-11`. Na `develop`, ainda não na `main` |
| 11/12/2026 | [#56](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/56) | Release 1.3.0 da `develop` para a `main` |
| 11/12/2026 | [#54](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/54) | Remove a reserva do Groq: o DeepSeek só entra com a escolha da pessoa ou o aceite do documento |
| 11/12/2026 | [#53](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/53) | Escolha do modelo padrão na primeira entrada em um chat |
| 11/12/2026 | [#52](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/52) | Telas e correções do teste manual |
| 11/12/2026 | [#51](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/51) | O contexto da IA envia só o check-in do dia |
| 10/12/2026 | [#47](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/47) | Onboarding em 3 etapas com opções selecionáveis |
| 09/12/2026 | [#42](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/42) | Release 1.2.1 da `develop` para a `main`: onboarding e consentimentos, foto de perfil e correção de hidratação |

## Depois da semana 3 (20/11 a 07/12/2026)

O sistema saiu do protótipo de Nutrição para produção: chat com dois agentes, App Android e versão web (PWA), importação de documentos, deploy automático e observação no Langfuse. Os PRs estão agrupados por tema, do mais recente para o mais antigo. O estado resultante está em [Sistema em produção](sistema/index.md).

### Em andamento

No backend não havia PR aberto em 06/12/2026. No App não há PR aberto em 07/12/2026.

### Corpus

| Data | PR | O que mudou |
|---|---|---|
| 03/12/2026 | [#152](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/152) | Aprova as 10 fontes pendentes de Nutrição e liga o reranker em Nutrição |
| 01/12/2026 | [#127](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/127) | Coletor de fontes: busca no Europe PMC e no PubMed, baixa só de domínios confiáveis e cataloga como pendente (issue #106) |
| 26/11/2026 | [#116](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/116) | Onze artigos de Saúde Física sobre treino de força e recuperação, pendentes de aprovação |
| 24/11/2026 | [#91](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/91) | Comando para regenerar os candidatos `original_only` em PDF (issue #87) |
| 24/11/2026 | [#90](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/90) | Caixa dos versaletes da SBME restaurada do texto nativo (issue #72) |
| 24/11/2026 | [#89](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/89) | `prepare_rag.py` grava caminhos com `/` em qualquer sistema (issue #88) |
| 21/11/2026 | [#84](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/84) | Nove fontes de Nutrição para lacunas do corpus |
| 21/11/2026 | [#78](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/78) | Tachado falso removido no CFN e na ABESO (issue #69) |
| 21/11/2026 | [#71](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/71) | Caixa do Guia restaurada do texto nativo e capitular do Crispim (issue #27) |

### Busca e citações

| Data | PR | O que mudou |
|---|---|---|
| 06/12/2026 | [#175](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/175) | Mantém a resposta extrativa quando há caminho do grafo ou registro da TACO (issue #170) |
| 06/12/2026 | [#173](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/173) | Lacuna do corpus quando o LLM responde sem citação válida |
| 06/12/2026 | [#153](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/153) | Avaliador de evidência antes da síntese, atrás de flags desligadas; critérios não cumpridos no `test` (issue #130) |
| 03/12/2026 | [#151](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/151) | Glossário de academia e Subpergunta na busca, ambos desligados; vocabulário de rota de Saúde Física (issue #138) |
| 03/12/2026 | [#141](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/141) | Grafo causal só chega ao chat junto de um Trecho, sem frase sem fonte nem rótulo interno (issue #133) |
| 26/11/2026 | [#117](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/117) | Reranker em Saúde Física, filtro de relevância e vocabulário de roteamento (issue #105) |
| 24/11/2026 | [#103](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/103) | Embeddings `multilingual-e5-large` no lugar do MiniLM, com limiar do "não sei" em 0,845 (ADR 0006, issue #15) |
| 21/11/2026 | [#75](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/75) | Citação literal verificável e mecanismo opcional: 46% de fidelidade contra 35% (issue #67) |

### Modelos e chat

| Data | PR | O que mudou |
|---|---|---|
| 06/12/2026 | [#184](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/184) | Groq como reserva do Ollama e fim da resposta extrativa sem LLM: o chat devolve 503 (issue #177) |
| 06/12/2026 | [#183](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/183) | Resposta mais curta, sem mecanismo extrativo acrescentado nem repetição (issue #182) |
| 05/12/2026 | [#158](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/158) | Agente de Estudos e chat para três áreas |
| 03/12/2026 | [#150](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/150) | Pergunta sobre o assistente, redação que não fala das fontes, continuação e Ollama sem teto de tempo (issue #128) |
| 03/12/2026 | [#142](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/142) | A intenção da mensagem, decidida na reescrita, define a rota do chat (issue #129) |
| 01/12/2026 | [#139](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/139) | Falha da síntese em inglês vira aviso neutro em português, sem citar fontes (issue #132) |
| 27/11/2026 | [#126](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/126) | Régua de perguntas reais, guardrail usando a pergunta da pessoa, filtro em Saúde Física e nota curta (issues #118, #120 e #121) |
| 26/11/2026 | [#123](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/123) | Reranker em CPU, tempo limite do Ollama, aviso em português e conversa social mais natural |
| 26/11/2026 | [#119](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/119) | Projetor de contexto, guardrail de prescrição em cascata e redação final (issues #112, #39 e #104) |
| 26/11/2026 | [#114](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/114) | Latência do Chat geral e integração do Sincronizador (issue #107) |
| 24/11/2026 | [#109](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/109) | Autenticação dos endpoints de chat e de exclusão do histórico (issue #108) |
| 24/11/2026 | [#100](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/100) | Agente de Saúde Física, Orquestrador e chats com histórico (issue #99, ADR 0005) |

### Guardrails e risco

| Data | PR | O que mudou |
|---|---|---|
| 03/12/2026 | [#148](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/148) | Camada LLM do portão de sinal de alerta, atrás de `CULTIVA_ALERTA_LLM` e desligada (issue #143) |
| 24/11/2026 | [#94](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/94) | Camada LLM do risco medida num lote cego novo: recall 1,000 e precisão 0,900 (issue #48) |
| 24/11/2026 | [#92](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/92) | Checagem de exagero avaliada: sem ganho, fora do produto (issue #86) |
| 20/11/2026 | [#56](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/56) | Camada LLM local no detector de risco (issue #48) |

### Multimodal

| Data | PR | O que mudou |
|---|---|---|
| 06/12/2026 | [#176](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/176) | Endpoints de importação de documentos levados para a develop |
| 06/12/2026 | [#174](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/174) | Endpoints de importação de documentos para o App: texto de PDF, transcrição de foto e plano alimentar |
| 04/12/2026 | [#154](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/154) | Abas de PDF, rótulo e foto de documento na interface de teste |
| 27/11/2026 | [#122](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/122) | Documentação e demonstração da entrega multimodal |
| 24/11/2026 | [#102](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/102) | Foto de rótulo (OCR e visão concordando) e de documento; foto de prato retirada do escopo e movida para o backlog em 27/11/2026. Veja [Entrega multimodal](entregas/multimodal.md) |
| 24/11/2026 | [#101](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/101) | PDF enviado pela pessoa, com citação e números conferidos. Veja [Entrega multimodal](entregas/multimodal.md) |

### Avaliação

| Data | PR | O que mudou |
|---|---|---|
| 04/12/2026 | [#156](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/156) | Ruído da régua: duas execuções idênticas medem o ruído do juiz (issue #136) |
| 02/12/2026 | [#146](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/146) | Régua grava o commit e confere a GPU; juízes por arquivo e v2 estrito |
| 02/12/2026 | [#145](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/145) | Recall e nDCG do v2 com o ideal que respeita 2 Trechos por documento |
| 02/12/2026 | [#144](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/144) | Casos de risco e sinal de alerta no golden set de Saúde Física (issue #125) |
| 02/12/2026 | [#140](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/140) | Contexto oráculo separa erro de busca de erro de geração (issue #131) |
| 27/11/2026 | [#124](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/124) | Golden set de Saúde Física (72 casos) e avaliador de respostas |
| 24/11/2026 | [#93](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/93) | Sete perguntas do v1 revisadas para o corpus atual (issue #59) |
| 21/11/2026 | [#85](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/85) | Fidelidade do `gemma4:e4b` (83%) e experimento do prompt v5 desfeito (issue #12) |
| 20/11/2026 | [#81](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/81) | NeMo Guardrails, Guardrails AI e chamada direta ao LLM comparados (issue #52) |
| 20/11/2026 | [#68](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/68) | Amostra de fundamentação: 35% contra a meta de 95% (issue #12) |

### Observabilidade

| Data | PR | O que mudou |
|---|---|---|
| 06/12/2026 | [#187](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/187) | Metadados para todos e texto das conversas só com consentimento (issue #186) |
| 20/11/2026 | [#83](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/83) | Painel do Langfuse em JSON importável (issue #46) |
| 20/11/2026 | [#82](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/82) | Versões, scores, feedback e painel do Langfuse (issue #46) |

### Infra e CI

| Data | PR | O que mudou |
|---|---|---|
| 06/12/2026 | [#191](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/191) | Não rodar o CI duas vezes no PR de promoção da develop para a main (issue #190) |
| 06/12/2026 | [#189](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/189) | Release da develop para a main: JWT, importação de documentos, Groq como reserva e observabilidade |
| 06/12/2026 | [#171](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/171) | Autenticação pelo JWT do Supabase Auth, limite por pessoa e CORS (issue #167) |
| 05/12/2026 | [#166](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/166) | CI no push da develop; develop como branch padrão e main só para produção (issue #165) |
| 05/12/2026 | [#164](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/164) | Deploy automático da API na VPS a cada push na main (issue #163) |
| 05/12/2026 | [#162](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/162) | Deploy da API numa VPS com o LLM local pela tailnet (issue #160) |
| 03/12/2026 | [#157](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/157) | Cache das notas do reranker e filtro de caminhos nos gates de avaliação |
| 03/12/2026 | [#149](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/149) | Teste de regressão do chat sem LLM real, no CI (issue #137) |
| 25/11/2026 | [#111](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/111) | Lotes de 16 textos no modelo de embeddings, para o CI não estourar a memória |

### Documentação e ADRs

| Data | PR | O que mudou |
|---|---|---|
| 06/12/2026 | [#188](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/188) | Decisão 8 do ADR 0003 (Langfuse só com metadados) aprovada pelo grupo |
| 06/12/2026 | [#185](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/185) | Adendos 6 e 7 do ADR 0003 aprovados pelo grupo |
| 06/12/2026 | [#172](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/172) | Adendo ao ADR 0003: Groq como reserva da importação de documentos |
| 04/12/2026 | [#159](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/159) | README com o estado atual do sistema multiagentes |
| 02/12/2026 | [#147](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/147) | `CLAUDE.md` e `AGENTS.md` viram mapa e regras; detalhe em `docs/agentes/estado-do-codigo.md` |
| 25/11/2026 | [#113](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/113) | ADR 0005 revisado com o projetor de contexto e os Fatos do Usuário |

### App (repositório App)

| Data | PR | O que mudou |
|---|---|---|
| 07/12/2026 | [#33](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/33) | Release 1.2.0 (versionCode 4) da develop para a main: ícone novo, splash do Android e aviso de instalação no iPhone, com APK e versão web publicados juntos |
| 07/12/2026 | [#32](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/32) | Versão 1.2.0 (versionCode 4) |
| 07/12/2026 | [#31](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/31) | Aviso na tela de login que ensina a instalar o app pela Tela de Início do iPhone, e correção dos avisos do React na versão web |
| 07/12/2026 | [#30](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/30) | Ícone novo (folha escura sobre fundo verde-limão), splash do Android com a folha no lugar do splash padrão do Expo, e página para conferir o recorte do ícone antes de gerar o APK |
| 07/12/2026 | [#29](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/29) | Regra de release: o PR de release entrega o APK e a versão web juntos, salvo exceção justificada |
| 07/12/2026 | [#28](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/28) | O release do APK só roda quando a versão do app muda |
| 07/12/2026 | [#27](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/27) | Release da develop para a main: versão web (PWA) publicada no Cloudflare Pages |
| 07/12/2026 | [#26](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/26) | Publicação da versão web no Cloudflare Pages a cada merge na main |
| 07/12/2026 | [#25](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/25) | Versão web (PWA) do app, para instalar no iPhone pela Tela de Início |
| 07/12/2026 | [#22](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/22) | Limpeza das referências antigas ao Groq e às Edge Functions no App |
| 07/12/2026 | [#20](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/20) | Validação dos secrets do release antes de compilar o APK |
| 06/12/2026 | [#18](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/18) | Release da develop para a main: chat e importação pela API de IA, CI de release e APK 1.1.0 |
| 06/12/2026 | [#17](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/17) | Versão 1.1.0 (versionCode 3) |
| 06/12/2026 | [#15](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/15) | Build, assinatura e release do APK a cada merge na main |
| 06/12/2026 | [#14](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/14) | Opção de compartilhar conversas com a equipe, desligada por padrão |
| 06/12/2026 | [#5](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/5) | Chat e importação de documentos pela API de IA, sem Groq |
| 05/12/2026 | [#3](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/3) | Confirmação do cadastro por código OTP e APK 1.0.1 |
| 04/12/2026 | [#2](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/pull/2) | README com o app mobile como versão principal |

## Depois da semana 2 (até 20/11/2026)

| Data | PR | O que mudou |
|---|---|---|
| 20/11/2026 | [#57](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/57) | Avaliação: benchmark comparativo de respostas em 4 condições (LLM sem RAG, RAG extrativo, RAG atual e contexto ideal), com 36 casos e teste pareado. A LLM sobre os Trechos ganha da extrativa; RAG e LLM sem RAG empatam na régua de termos. Veja [Entregas > Semana 3](entregas/semana-3.md). |
| 19/11/2026 | [#77](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/77) | Orquestração: o fluxo do consultor vira um grafo LangGraph, com os portões de risco e de prompt injection antes de qualquer agente e Nutrição como subgrafo (issue #76). Respostas idênticas às de antes nos benchmarks v1 e v2. Base para o Agente de Saúde Física. |
| 19/11/2026 | [#80](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/80) | LLM: o modelo local passa a `gemma4:e4b`, com `qwen2.5:7b` de reserva (ADR 0004), e as chamadas ao Ollama usam as condições da medição. Detalhes em [Escolha do modelo local](qualidade/modelo-local.md). |
| 19/11/2026 | [#74](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/74) | Observabilidade: Langfuse opcional e desligado por padrão, com destino local, máscara de dados pessoais em todos os registros e o golden set como experimento (issue #46, parcial). A mensagem que o portão de risco detecta vai só com as categorias. |
| 19/11/2026 | [#70](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/70) | Avaliação: comparação de 5 modelos locais com juiz às cegas (issue #55). |
| 12/11/2026 | [#51](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/51) | RAG: resposta "não sei" quando a pergunta está fora do domínio, sem recusar perguntas que o corpus responde (issue #6, RF-IA01). |
| 12/11/2026 | [#45](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/45) | LLM: Ollama local passa a ser o provedor padrão; a Groq só é usada com `LLM_PROVIDER=groq`, `ALLOW_EXTERNAL_LLM=true` e chave (ADR 0003). Só a pergunta do usuário é mascarada antes de ir ao modelo; Trechos, TACO e grafo seguem intactos. |
| 12/11/2026 | [#49](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/49) | Avaliação: um lote de frases de risco escrito às cegas vira o holdout do detector. Recall de **0,133** (4 de 30), sem falsos positivos: o RF-IA03 não está cumprido. O gate do holdout aparece como falha conhecida (aviso com o número real) e volta a falhar se cair abaixo de 0,1333. |
| 12/11/2026 | [#41](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/41) | Segurança: portão de risco por léxico com mensagem fixa de acolhimento (CVV 188, SAMU 192), defesa contra prompt injection e máscara de dados pessoais (issue #9). O léxico acerta as frases que orientaram as regras, mas generaliza pouco para frases novas (ver #49); a camada semântica é a issue #48. |
| 12/11/2026 | [#43](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/43) | Corpus: o campo `secao` dos Trechos é normalizado, e títulos inválidos vindos da extração (cedilhas separadas, referências entre colchetes, frases promovidas a título) são descartados. |
| 10/11/2026 | [#44](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/44) | Avaliação: registra a decisão de não tratar o Fascículo 1 como equivalente ao Guia no benchmark v1. Fecha a issue #35. |
| 10/11/2026 | [#42](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/42) | Busca: ranking padrão passa a ser RRF puro sobre BM25 + ChromaDB, com ablação de 9 variantes nos benchmarks v1 e v2. MRR do v1 de 0,750 para 0,778; MRR por Trecho do v2 de 0,740 para 0,814. Resultados desfavoráveis registrados (casos que pioram e queda de 2 p.p. na cobertura de termos do v2). |
| 10/11/2026 | [#40](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/40) | Avaliação: benchmark v2 com 42 casos (`dev` e `test`), Trecho e página esperados, guardrail com recall de prescrição separado, grafo, TACO e abstenção. Ainda não é o gate do CI. |
| 10/11/2026 | [#38](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/38) | Corpus: itálico e negrito colados às palavras não juntam mais palavras nos Trechos ("Alimentosin naturaou" vira "Alimentos in natura ou"); nomes de arquivo e URLs mantêm o `_`. Fecha a issue #36. |
| 10/11/2026 | [#37](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/37) | Corpus: o CI passa a conferir os Trechos contra o manifesto e a origem (`geracao.json`); um `approval_status` alterado sem regenerar os Trechos faz o CI falhar. Fecha a issue #22. |
| 08/11/2026 | [#33](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/pull/33) | Busca: volta ao HNSW do ChromaDB com `ef` em 200, e o CI constrói o índice antes de medir o determinismo do benchmark. |

## Entrega multimodal (30/11/2026)

Assistente multimodal com texto, PDF enviado pelo usuário (PR #101, issue #95) e imagem de rótulo nutricional e documento impresso (PR #102, issue #96), com demonstração reproduzível (PR #122, issue #97). Veja [Entregas > Entrega multimodal](entregas/multimodal.md).

## Semana 3 (20/11/2026)

Comparação LLM x RAG, régua de avaliação revisada e escolha da configuração do produto. Veja [Entregas > Semana 3](entregas/semana-3.md).

## Semana 2 (09/11/2026)

RAG de Nutrição com corpus curado, embeddings locais, ChromaDB, busca híbrida, guardrails e citações. Veja [Entregas > Semana 2](entregas/semana-2.md).

## Como manter esta página

Quando um PR for mesclado no CultivaProjetoFase1 ou no App, acrescente uma linha na tabela do tema certo da seção mais recente com a data, o link e uma frase sobre o que mudou para quem usa ou avalia o sistema. Se o PR trouxer uma decisão, registre-a também em [Registro de decisões](decisoes.md). Se mudar um número citado na documentação (métricas, quantidade de fontes ou Trechos), atualize a página que o cita.
