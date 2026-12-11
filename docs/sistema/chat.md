# Chat e agentes

O chat é um serviço Python (`src/chat/servico.py`) em volta de um grafo LangGraph. Existem quatro chats: `geral`, `nutricao`, `saude-fisica` e `estudos`. O App usa os dois de área; o geral e o de Estudos existem na API.

## Caminho de uma mensagem

[![Caminho de uma mensagem no chat](../assets/sistema/03-chat.png)](../assets/sistema/03-chat.png){ target=_blank }

<small>Clique na imagem para ampliar.</small>

1. **Portões.** Risco, sinais de alerta e prompt injection rodam antes de qualquer agente. Se um deles aciona, a resposta é uma mensagem fixa, sem busca nem geração. Detalhes em [Guardrails](guardrails.md).
2. **Reescrita e intenção.** Uma chamada ao LLM usa a janela de histórico (limitada por orçamento de tokens e por número de mensagens) e decide a intenção: `conteudo`, `pedido_individual`, `pedido_individual_com_condicao`, `precisa_contexto`, `social`, `sobre_o_assistente` ou `fora_do_tema`. Também produz as subperguntas e escolhe quais fatos da pessoa usar. Sem LLM, regras de reserva decidem.
3. **Roteamento.** Termos de vocabulário decidem a área sempre que existem; o LLM só decide quando não há termo. Termo das duas áreas aciona as duas.
4. **Projetor de contexto.** Entrega fatos da pessoa aos agentes só com consentimento (opt-in, e aceite à parte para condição de saúde). O fato só personaliza a resposta e nunca vira prescrição.
5. **Agentes de área.** Nutrição e Saúde Física, em paralelo quando a pergunta cruza as duas. Cada agente recebe só a subpergunta e o histórico da própria área.
6. **Sincronizador.** Integra as respostas das duas áreas ou as mostra lado a lado. Só reorganiza frases já citadas pelos agentes.
7. **Redação final.** Reescreve em tom de conversa, a partir de frases já checadas. Códigos conferem origem, números e unidades; se reprovar, fica o texto anterior.
8. **Resposta.** Texto com notas ¹ ², fonte, página e link.

Perguntas que não precisam de agente (conversa social, fora do tema, pedido vago) recebem uma resposta direta ou uma pergunta de esclarecimento. Quando nenhum Trecho sustenta a resposta, vem o "não sei" ou a lacuna explícita, e a lacuna é registrada para a curadoria do corpus.

## Agente de Nutrição

[![Agente de Nutrição, passo a passo](../assets/sistema/04-agente-nutricao.png)](../assets/sistema/04-agente-nutricao.png){ target=_blank }

<small>Clique na imagem para ampliar.</small>

O subgrafo de Nutrição segue esta ordem de nós: guardrail de entrada, busca híbrida, tabela TACO, grafo causal, "não sei", filtro de relevância, síntese e resposta.

- A **tabela TACO** traz a composição de alimentos. O **grafo causal** (networkx) só vale junto de um Trecho: frase que cita só o grafo sai do texto.
- A **síntese** usa o LLM local. Cada frase traz uma citação literal (marcadores `[T#]`, `[TACO]`, `[GRAFO]` e `[CONTEXTO]`), e a checagem remove a frase cuja citação não existe no material entregue. Citação inválida vira lacuna.
- O agente de **Saúde Física** reaproveita o subgrafo sem TACO nem grafo, com o guardrail da Lei 9.696/1998 e o filtro de relevância ligado.
- O agente de **Estudos** não tem fontes aprovadas e responde sempre com "não sei".

A busca em si está em [Corpus e busca](corpus.md).

## Modelos

| Uso | Modelo | Observação |
|---|---|---|
| LLM principal | `gemma4:e4b` no Ollama | Sem modo "thinking"; parâmetros no ADR 0004 |
| Reserva local | `qwen2.5:7b` | Usado se o principal falhar |
| IA externa | DeepSeek (`DEEPSEEK_MODEL`) | Só quando a pessoa a escolhe (`modelo: "externo"`) e o servidor tem `DEEPSEEK_API_KEY` e `ALLOW_EXTERNAL_LLM`. Não é reserva automática |
| Embeddings | `multilingual-e5-large` local | Veja [Corpus e busca](corpus.md) |
| Reranker | `jina-reranker-v2-base-multilingual` local | Licença CC BY-NC 4.0, só pesquisa e avaliação |

As chamadas ao Ollama usam streaming e **não têm teto de tempo total**: a chamada espera enquanto o modelo gera e só desiste se ficar um tempo sem nenhum pedaço de resposta ou se a conexão não abrir.

### Sem LLM, sem resposta inventada

No chat, a pessoa escolhe a IA a cada mensagem pelo campo `modelo`: `cultiva` usa só o Ollama e nunca envia nada para fora; `externo` envia o pedido ao DeepSeek, com os mesmos guardrails e a mesma checagem de citação. Sem o campo, nada sai. Se o Ollama está fora do ar e a pessoa escolheu a IA do Cultiva, a API responde **503** com o código `ia_local_indisponivel`: não há reserva automática. A resposta extrativa (cópia de trechos) deixou de ser usada no chat. A avaliação e o endpoint `/consult` ainda usam a síntese extrativa.

O `GET /chat/status` diz se o Ollama responde (`ia_local`) e, quando o servidor oferece o DeepSeek, traz `ia_externa: "deepseek"`. O App só mostra a escolha da IA quando esse campo vem. O DeepSeek responde mais perguntas e é menos fiel às fontes do que o gemma, e por isso os dois ficam disponíveis, com a escolha da pessoa.

## Endpoints

Todos exigem `Authorization: Bearer` com o JWT do Supabase (ou o token HMAC de uso local), e têm limite de mensagens por minuto por pessoa (`CULTIVA_LIMITE_POR_MINUTO`).

| Método e caminho | Para quê |
|---|---|
| `GET /health` | Saúde da API e se o Ollama responde |
| `GET /chat/status` | O Ollama está no ar? Há IA externa? |
| `POST /chat/{chat}` | Mensagem para `geral`, `nutricao`, `saude-fisica` ou `estudos`, com `modelo` e o contexto efêmero do App |
| `PUT /chat/usuarios/{id}/perfil` | Grava o perfil do onboarding como fatos da pessoa |
| `DELETE /chat/usuarios/{id}/conversas/{conversa_id}` | Apaga uma conversa |
| `DELETE /chat/usuarios/{id}` | Apaga a pessoa e seus dados na API |
| `PUT /chat/usuarios/{id}/memoria` | Aceite (opt-in) da memória |
| `GET` e `DELETE /chat/usuarios/{id}/fatos[/{fato_id}]` | Lista e apaga fatos da pessoa |
| `POST /feedback/incorrect` | Marca uma resposta como incorreta (sem token) |
| `POST /consult` | Consulta única ao RAG |
| `POST /multimodal/...` | Veja [Multimodal](multimodal.md) |

Cada resposta traz `tempos` (segundos por etapa) e as citações. Cada `conversa_id` pertence a uma pessoa: o id de outra pessoa dá 403.
