# Dados e privacidade

[![Onde cada dado fica](../assets/sistema/08-dados-e-privacidade.png)](../assets/sistema/08-dados-e-privacidade.png){ target=_blank }

<small>Clique na imagem para ampliar.</small>

## Onde cada dado fica

| Lugar | O que guarda | Quem controla |
|---|---|---|
| **Supabase** | Conta (e-mail), `checkins`, `tasks`, `notes`, `note_files`, `messages`, `events` e `preferences`, todas com RLS por dono | A pessoa, pelo Perfil |
| **SQLite da API** (na VPS) | Conversas (`conversas.sqlite3`), com posse de cada `conversa_id`, fatos da pessoa, consentimentos e lacunas. Um segundo arquivo guarda a rastreabilidade de cada resposta | A pessoa, pelo Perfil e pela API |
| **Langfuse Cloud** | Traces com metadados: release, versão do prompt, `corpus_version` e scores 0/1 | A equipe |
| **Groq** | Nada fica guardado por nós; recebe a pergunta mascarada só se a pessoa permitiu na sessão | A pessoa |
| **Índice e cache de vetores** (também na VPS) | Só o corpus aprovado. Nenhum dado de pessoa | A equipe |

A resposta de uma conversa existe nos **dois** lugares: o App a salva em `messages` no Supabase, e a API guarda o histórico no SQLite para dar contexto ao chat. Por isso apagar conversa e excluir conta chamam os dois.

## Consentimentos

| Consentimento | Padrão | Efeito |
|---|---|---|
| Aceite de armazenamento (cadastro) | Pedido uma vez | Libera guardar os registros no Supabase |
| Compartilhar conversas com a equipe | **Desligado** | `compartilhar_texto: true` deixa o texto mascarado da conversa ir ao Langfuse |
| Enviar ao Groq nesta sessão | Perguntado quando o Ollama cai | `permitir_externo: true` deixa o Groq responder como reserva |
| Memória (fatos da pessoa) | **Opt-in** | Sem aceite, nenhum fato é guardado nem entregue aos agentes. Condição de saúde exige um aceite à parte |

## O que o Langfuse recebe

Em produção, por padrão só **metadados**. O texto do chat vai ao Langfuse apenas se a pessoa marcou `compartilhar_texto`, e mesmo assim mascarado. O texto dos fatos nunca vai: a categoria substitui o conteúdo. A variável `LANGFUSE_TEXTO_DO_CHAT` (`consentimento`, `sempre`, `nunca`) controla a regra, e o padrão é sem texto.

## Mascaramento

Dados pessoais são mascarados na pergunta antes de ela chegar ao LLM, ao Groq ou ao Langfuse. Mensagens que o portão de risco detecta vão ao Langfuse só com as categorias.

## Exclusão

| Ação | O que acontece |
|---|---|
| **Apagar conversas** | O App apaga no Supabase e chama a API, que apaga o histórico, os fatos e as lacunas ligados |
| **Excluir conta** | O App apaga o histórico na API (um erro ali não bloqueia), depois chama a RPC `delete_my_account` e encerra a sessão |
| **Apagar um fato** | `DELETE /chat/usuarios/{id}/fatos/{fato_id}` |

Apagar a conversa ou a pessoa remove também as lacunas, que só guardam a pergunta mascarada e a pessoa como pseudônimo.

## Limites do que fazemos hoje

- O Groq é reserva e depende do consentimento da sessão. Seguem pendentes a conferência da retenção zero de dados do Groq e do contrato de tratamento de dados do Langfuse (veja o [ADR 0003](../decisoes.md)).
- A exclusão de conta depende de a API estar acessível para apagar o histórico; se não estiver, o histórico na VPS permanece.
- A revisão do RIPD cobrindo dados de saúde dos fatos da pessoa segue em aberto em [pendências](../pendencias.md).
