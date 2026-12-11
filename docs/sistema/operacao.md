# Monitoramento, drift e atualização

Esta página responde a três perguntas sobre o sistema em produção: **está no ar?**, **as respostas continuam boas?** e **o que muda, e como mudamos com segurança?** Os mecanismos (vigia, workflows, rollback) estão em [Qualidade, LLMOps e deploy](qualidade-e-deploy.md); aqui ficam os critérios: o que se mede, qual é o limite, o que fazer quando ele é cruzado e por que o CULTIVA não retreina um modelo.

!!! info "Limites são proposta"
    Os limites vêm de [`eval/operacao.toml`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/operacao.toml) e partem das medições do projeto, sem tráfego real por trás. A calibração e a aprovação do grupo seguem pendentes, e os alertas nascem em 11/12/2026, então ainda não há série histórica.

## Logs, métricas e alertas

| Sinal | Onde nasce | Limite de alerta (proposta) | Quem avisa |
|---|---|---|---|
| API fora do ar | `/health` | 2 verificações seguidas com falha (cerca de 10 min) | Vigia na VPS |
| Computador com GPU (Ollama) fora | `ollama_available` em `/health` | 2 verificações seguidas | Vigia na VPS |
| VPS inteira parada | Ausência de sinal | Cerca de 15 min sem sinal (período de 5 min mais tolerância de 10 min) | Healthchecks.io, por e-mail e Telegram |
| Saldo do DeepSeek | `GET /user/balance` | Abaixo do mínimo configurado ou conta indisponível | Vigia na VPS |
| Disco e memória | Sistema operacional | Disco acima de 85%; memória livre abaixo de 300 MB | Vigia na VPS |
| p95 do chat | Langfuse, traces `chat_*` | Acima de 60 s nas últimas 24 h | Workflow Monitoramento, de hora em hora |
| Síntese extrativa | Score `sintese_extrativa` | Acima de 30% das respostas | Workflow Monitoramento |
| Erros do LLM | Gerações com nível `ERROR` | Acima de 10% das chamadas | Workflow Monitoramento |
| Tokens do DeepSeek | Soma das gerações | Acima de 2 milhões por dia | Workflow Monitoramento |
| Resposta marcada como incorreta | Score `resposta_incorreta` (RF-IA15) | Qualquer uma | Workflow Monitoramento |

Todos os avisos chegam ao grupo "CULTIVA Alertas" no Telegram, **só na mudança de situação**: um alerta novo e, depois, o aviso de que normalizou. Taxas e percentis só são julgados com pelo menos 20 chats na janela; com menos, o relatório diz "amostra insuficiente" e não alarma.

**Logs.** A API escreve uma linha JSON por pedido, com um id (`X-Request-ID`), o método, o modelo da rota, o status e a duração. Não registra texto de conversa, parâmetros nem o id da pessoa. Cada resposta também leva `release` (commit), versão do prompt e `corpus_version` no trace, o que liga qualquer problema ao código e às fontes daquele momento. Em produção, o Langfuse só recebe metadados, e o texto mascarado só vem de quem aceitou compartilhar a conversa.

## Metas de serviço

| Meta | Valor | Situação hoje |
|---|---|---|
| Disponibilidade da API (RNF22) | 99% por mês, o que deixa cerca de 7 horas fora do ar | Sem histórico: o vigia começou em 11/12/2026 |
| Disponibilidade da IA do Cultiva | Sem meta numérica | Depende de um computador com GPU, que é um **ponto único de falha**: sem reserva automática desde 11/12, com ele desligado, quem escolheu a IA do Cultiva recebe 503, e a IA externa segue atendendo |
| Tempo de resposta do chat | p95 de até 60 s como limite de alerta | 34,6 s nas últimas 24 h de 11/12 (11 chats); o Chat geral chegou a cerca de 49 s |
| Resposta da IA (RNF06) | p95 de até 8 s | **Não atendido pelo chat completo.** A mediana por pergunta ficou entre 7 e 10 s nas medições, mas o chat inteiro, com busca, portões e redação, é mais lento. O limite de 60 s é um piso de degradação, e não a meta |
| Fluxo de risco (RNF29) | p95 de até 3 s | Tem card próprio no painel do Langfuse (tempo de resposta, p95); sem alerta próprio hoje |
| Qualidade | Síntese extrativa até 30%, erros do LLM até 10%, nenhuma resposta incorreta sem investigação | Limites de alerta |
| Regressão entre versões (RNF09) | Sem queda acima de 5 p.p. no golden set | Gate no CI, informativo |

O backup do histórico (SQLite no volume da VPS) é **manual** hoje, então a parte de "backup diário" do RNF22 não é atendida.

## Drift

Num RAG com LLM não há pesos para retreinar nem uma tabela de atributos para comparar. O que muda é o que chega, o que a busca devolve e o que o provedor faz com o modelo. O relatório semanal (workflow Drift, toda segunda-feira) compara a **última semana com as quatro anteriores**, usando só agregados do Langfuse, sem texto de conversa.

| Tipo de drift | Como é medido | Alerta |
|---|---|---|
| **Das perguntas** (os assuntos mudam) | Distribuição dos chats por área e dos tipos de resposta, por PSI | PSI de 0,10 a 0,20 é atenção; acima de 0,20, alerta |
| **Da busca** (ela acha menos) | Média da nota do melhor Trecho (`relevancia_top1`) e taxas de lacuna de relevância e de evidência | Variação relativa de 30% na nota; 5 p.p. nas taxas |
| **Das respostas** | Taxas de síntese extrativa, "não sei", citação válida e risco acionado | Variação de 5 p.p. |
| **Do provedor ou do modelo** | Por modelo: tokens por chamada e p95 de latência | Variação relativa de 30%; modelo que aparece ou some |
| **Do conhecimento** (fontes antigas) | Não automatizado | Revisão do corpus a cada release e leitura das lacunas |

Com menos de 30 chats em alguma das duas janelas, o relatório só informa "amostra insuficiente". Foi o resultado do primeiro relatório de teste, em 11/12/2026 (97 chats na semana e 6 na referência), e é o esperado até a janela de 28 dias encher.

**O que o drift não cobre.** A *qualidade* por modelo não é medida online: ela vem da régua com juízes às cegas, rodada sob demanda. Um alerta de drift do provedor é o gatilho para rodá-la. Também não comparamos embeddings das perguntas, porque o texto delas não sai da VPS sem consentimento.

## Atualização e retreino

**O CULTIVA não faz fine-tuning, e isso é uma decisão.** Os motivos:

- **Fonte citável.** A resposta sempre cita fonte (RN04) e cada frase é conferida contra o Trecho citado. Conhecimento que mora nos pesos do modelo não tem fonte para citar.
- **Dado de saúde.** Treinar com conversas exigiria consentimento próprio e RIPD; o produto envia só metadados ao Langfuse.
- **Volume.** Há centenas de conversas por mês, longe do que um ajuste fino pede.
- **Reprodutibilidade.** O RNF09 fixa a versão do modelo; trocar pesos por treino próprio multiplicaria o que precisa ser medido antes de cada release.

O que faz o papel de retreino são quatro alavancas, cada uma com gatilho, aprovador, gate e reversão:

| Alavanca | Gatilho | Gate antes de ir ao ar | Reversão |
|---|---|---|---|
| **Corpus** (novas fontes, fontes revisadas) | Lacunas exportadas, queda da relevância da busca, nova diretriz publicada | Aprovação da fonte pelo mantenedor, `verify_corpus.py` e benchmark sem regressão acima de 5 p.p. | Reverter o commit; o deploy recalcula só os vetores que mudaram |
| **Calibração** (limiares do "não sei", do filtro de relevância, `ef_search`) | Taxa de "não sei" ou de lacuna fora do padrão; recall do HNSW após o corpus crescer | Benchmark v2 e holdouts | Reverter o PR |
| **Modelo** (versão do gemma ou do DeepSeek, troca de provedor) | Drift do provedor, nova versão, indisponibilidade | Régua com juízes às cegas **e** risco, sinal de alerta e prescrição medidos no modelo novo, porque foram calibrados no gemma; aprovação do grupo registrada em ADR | Voltar para a imagem ou para o modelo anterior (rollback do deploy) |
| **Prompt** | Respostas marcadas como incorretas, queda de fidelidade | Régua; a versão do prompt vai em cada trace | Reverter o PR |

O fluxo é sempre o mesmo: **medir, propor, passar no gate, publicar com a versão no trace, comparar antes e depois no painel por `release`** e reverter se piorar. O passo que ainda é manual é levar as lacunas e as respostas incorretas até novos casos nos golden sets; nada alimenta os golden sets sozinho.

## O que ainda falta

- Calibrar os limites com tráfego real e aprovar os valores no grupo.
- Medir a qualidade por modelo de forma contínua (hoje, só sob demanda).
- Automatizar o drift do conhecimento (validade das fontes) e o backup do histórico.
- Implementar o limite diário da RN13 no backend.
- Fechar o ciclo das lacunas até os golden sets.

Os riscos operacionais estão no [registro de riscos](../riscos.md), e os custos, em [Custos e construir ou comprar](custos.md).
