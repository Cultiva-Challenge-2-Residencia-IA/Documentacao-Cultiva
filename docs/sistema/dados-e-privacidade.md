# Dados e privacidade

[![Onde cada dado fica](../assets/sistema/08-dados-e-privacidade.svg)](../assets/sistema/08-dados-e-privacidade.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

## Onde cada dado fica

| Lugar | O que guarda | Quem controla |
|---|---|---|
| **Supabase** | Conta (e-mail), `checkins`, `tasks`, `notes`, `note_files`, `messages`, `events` e `preferences`, todas com RLS por dono | A pessoa, pelo Perfil |
| **SQLite da API** (na VPS) | Conversas (`conversas.sqlite3`), com posse de cada `conversa_id`, fatos da pessoa, consentimentos e lacunas. Um segundo arquivo guarda a rastreabilidade de cada resposta | A pessoa, pelo Perfil e pela API |
| **Langfuse Cloud** | Traces com metadados: release, versão do prompt, `corpus_version` e scores 0/1 | A equipe |
| **DeepSeek** (empresa na China) | Nada fica guardado por nós; recebe a mensagem mascarada, os trechos e o contexto do App só quando a pessoa escolhe a IA externa no chat. Fotos e documentos só vão se a IA do Cultiva estiver fora e a pessoa autorizar na hora | A pessoa |
| **Índice e cache de vetores** (também na VPS) | Só o corpus aprovado. Nenhum dado de pessoa | A equipe |

A resposta de uma conversa existe nos **dois** lugares: o App a salva em `messages` no Supabase, e a API guarda o histórico no SQLite para dar contexto ao chat. Por isso apagar conversa e excluir conta chamam os dois.

## Consentimentos

| Consentimento | Padrão | Efeito |
|---|---|---|
| Aceite de armazenamento (cadastro) | Pedido uma vez | Libera guardar os registros no Supabase |
| Compartilhar conversas com a equipe | **Desligado** | `compartilhar_texto: true` deixa o texto mascarado da conversa ir ao Langfuse |
| IA externa (DeepSeek) | **Nada sai sem a escolha**: a pessoa escolhe a IA no primeiro acesso a um chat e pode trocar no menu (+) | `modelo: "externo"` envia o pedido ao DeepSeek; `modelo: "cultiva"` usa só o Ollama e nada sai da API |
| Check-in ("Compartilhar check-in com agentes") | **Desligado** | Libera enviar ao chat, a cada pedido, o check-in do dia; na próxima versão do App, também a agenda (veja abaixo) |
| Nutrição, Saúde Física e Estudos | **Desligado**, um aceite por área | Libera enviar ao chat o plano alimentar e os registros de refeição, o treino ativo e o progresso, ou as matérias e tarefas de estudo |
| Memória (fatos da pessoa) | **Opt-in** | Sem aceite, nenhum fato é guardado nem entregue aos agentes. Condição de saúde exige um aceite à parte |

## O que o App envia a cada pergunta

O chat recebe, junto da mensagem, um **contexto do App** com os registros das áreas que a pessoa liberou nos consentimentos acima. Ele é **efêmero**: serve só àquele pedido e não é gravado no SQLite da API, nos logs nem no Langfuse. Cada agente recebe só o recorte da própria área, e o texto da conversa que guarda a resposta fica no histórico sem os valores do contexto.

| Bloco | O que contém | Consentimento |
|---|---|---|
| **Check-in** | Humor, energia, estresse, água, atividade e prioridade de hoje | Check-in |
| **Nutrição** | Refeições do plano e registros de refeição de hoje | Nutrição |
| **Saúde Física** | Treino ativo e progresso de hoje | Saúde Física |
| **Estudos** | Matérias e tarefas próximas | Estudos |
| **Tom e data** | Tom de resposta do Perfil (acolhedor ou direto) e data local do aparelho (a hora local vem na próxima versão do App) | Seguem o consentimento de qualquer bloco liberado |

!!! info "Agenda no check-in: a API aceita, o App ainda não envia"
    Na próxima versão do App, que já está na `develop`, o consentimento do check-in passa a se chamar **check-in e agenda**, e o App também envia o **título e o horário** dos compromissos pendentes de hoje até 30 dias à frente (até 60 itens) e a hora local do aparelho. É o que permite ao assistente planejar a semana a partir de agora, sem sugerir horário que já passou. A API em produção já aceita `agenda`, `agenda_mes` e `hora_local`, mas o App publicado ainda não os envia: isso sai na próxima versão do App, que também sobe o termo de consentimento para a versão `2026-12-11` e informa a agenda no texto do Perfil. Quem aceitou o check-in antes **continua aceito**, então a agenda passa a ser enviada sem um novo aceite específico dessas pessoas: o risco está registrado no adendo do ADR 0005, no repositório da API, e vale reavaliar antes de uso amplo.

Com a **IA do Cultiva** (Ollama), esse contexto nunca sai da API. Com a **IA externa**, ele vai ao DeepSeek junto do pedido, com e-mail, CPF, telefone e CEP mascarados, mas **sem anonimizar texto livre**: o título de um compromisso ou o texto de um check-in pode identificar a pessoa.

## O que o Langfuse recebe

Em produção, por padrão só **metadados**. O texto do chat vai ao Langfuse apenas se a pessoa marcou `compartilhar_texto`, e mesmo assim mascarado. O texto dos fatos nunca vai: a categoria substitui o conteúdo. A variável `LANGFUSE_TEXTO_DO_CHAT` (`consentimento`, `sempre`, `nunca`) controla a regra, e o padrão é sem texto.

## Mascaramento

Dados pessoais são mascarados na pergunta antes de ela chegar ao LLM, ao DeepSeek ou ao Langfuse; no contexto do App, a máscara cobre e-mail, CPF, telefone e CEP, e não o texto livre. Mensagens que o portão de risco detecta vão ao Langfuse só com as categorias.

## Exclusão

| Ação | O que acontece |
|---|---|
| **Apagar conversas** | O App apaga no Supabase e chama a API, que apaga o histórico, os fatos e as lacunas ligados |
| **Excluir conta** | O App apaga o histórico na API (um erro ali não bloqueia), depois chama a RPC `delete_my_account` e encerra a sessão |
| **Apagar um fato** | `DELETE /chat/usuarios/{id}/fatos/{fato_id}` |

Apagar a conversa ou a pessoa remove também as lacunas, que só guardam a pergunta mascarada e a pessoa como pseudônimo.

## Limites do que fazemos hoje

- O DeepSeek só atende a escolha explícita da pessoa. Seguem pendentes a conferência dos termos dele (retenção, uso para treino e local do processamento) e do contrato de tratamento de dados do Langfuse (veja o [ADR 0003](../decisoes.md)). Dado de saúde é sensível (LGPD, art. 11) e o envio à China é transferência internacional (art. 33): a aprovação do mantenedor foi registrada em 11/12/2026, mas o cumprimento dessas condições não.
- A exclusão de conta depende de a API estar acessível para apagar o histórico; se não estiver, o histórico na VPS permanece.
- A revisão do RIPD, cobrindo os dados de saúde dos fatos da pessoa e agora também o contexto do App e a agenda enviados ao assistente, segue em aberto em [pendências](../pendencias.md).
