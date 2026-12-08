# Dados e privacidade

```mermaid
flowchart LR
    APP[App] -->|conta e dados com RLS| SB[Supabase]
    APP -->|JWT e pedido de IA| API[API na VPS]
    API -->|histórico e rastreabilidade| DB[SQLite]
    API -->|só se ativado| LF[Langfuse opcional<br/>local por padrão]
    API -->|só com permissão| GQ[Groq externo]
    API -->|fontes, sem dados de usuário| VS[ChromaDB]
```

## Onde cada dado fica

| Lugar | O que guarda | Quem controla |
|---|---|---|
| **Supabase** | Conta (e-mail), `checkins`, `tasks`, `notes`, `note_files`, `messages`, `events` e `preferences`, todas com RLS por dono | A pessoa, pelo Perfil |
| **SQLite da API** (na VPS) | Conversas (`conversas.sqlite3`), com posse de cada `conversa_id`, fatos da pessoa, consentimentos e lacunas. Um segundo arquivo guarda a rastreabilidade de cada resposta | A pessoa, pelo Perfil e pela API |
| **Langfuse (opcional)** | Quando ativado, traces e scores; por padrão, só metadados do chat | Desligado por padrão; destino local (`http://localhost:3000`). Servidor externo, inclusive Langfuse Cloud, exige `ALLOW_EXTERNAL_LANGFUSE=true` |
| **Groq** | Pode receber a mensagem do chat como reserva ou o conteúdo de operações multimodais que admitem reserva externa, só com configuração e consentimento explícitos. Retenção e contrato do provedor seguem pendentes de confirmação | A pessoa, por consentimento no pedido/sessão |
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

Quando o Langfuse está ativado, o padrão de produção registra só **metadados**. No modo `LANGFUSE_TEXTO_DO_CHAT=consentimento`, o texto do chat só é incluído com `compartilhar_texto: true`; o SDK mascara o texto. A variável também aceita `sempre` e `nunca`. O texto dos fatos do Usuário não vai aos traces. A configuração de produção não é pública; não afirmamos que o Langfuse esteja ativo no ambiente implantado.

## Mascaramento

Dados pessoais da pergunta são mascarados antes de chegar ao LLM, ao Groq ou aos traces do Langfuse. Documentos e imagens enviados para processamento podem conter dados pessoais; se o fluxo usar o Groq como reserva, o conteúdo necessário ao processamento externo só é enviado com consentimento explícito. Mensagens detectadas pelo portão de risco são registradas no Langfuse só com as categorias; o portão é baseado em léxico e pode não detectar frases novas de risco.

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
