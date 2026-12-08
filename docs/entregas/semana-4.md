# Semana 4: documentação técnica, integração e demonstração

!!! info "Retrato de 08/12/2026"
    Esta página registra o estado observado nas branches `develop` de `CultivaProjetoFase1` (`c9fcf3d`) e `App` (`a5b6ebe`), e na branch `main` de `Documentacao-Cultiva` (`bf57e9a`). A branch `develop` descreve o desenvolvimento; deploys de produção seguem os commits promovidos para `main`.

Esta entrega documenta a arquitetura, a stack, a execução e os fluxos demonstráveis. A lista de componentes abaixo é o requisito desta entrega; sua presença no código não comprova aprovação formal de todas as decisões técnicas nem validação ponta a ponta em dispositivos.

## Estado dos componentes solicitados

| Componente | Implementação observada | Limite da evidência |
|---|---|---|
| Interface | App Expo para Android e versão web PWA usada também no iPhone. Há APK Android publicado no [release v1.2.0](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/releases/tag/v1.2.0). | Não há release nativo para iOS/App Store. A validação documentada da PWA em iPhone não equivale a validar todos os fluxos do App com backend em dispositivos. |
| Pipeline RAG | Busca híbrida BM25 e vetorial, fusão RRF, recuperação por área e síntese com citações verificadas. | Avaliações existentes são específicas aos seus conjuntos e não provam qualidade geral nem estabilidade de produção. |
| Banco vetorial | ChromaDB persistente, coleção versionada pelo conteúdo do corpus e modelo de embeddings. | O índice de produção é construído fora da VPS e precisa corresponder ao mesmo commit do código. |
| Integração com LLM | Ollama local com `gemma4:e4b` e reserva local `qwen2.5:7b`. Groq pode ser usado como reserva externa com configuração e consentimento explícitos. | O Groq não é a configuração padrão; a disponibilidade do Ollama e da rede até o computador com GPU é uma dependência operacional. |
| Multiagente e multimodal | O backend possui Chat geral com orquestração e agentes por área, e endpoints separados para documentos e imagens. O App chama chats de área e alguns endpoints multimodais. | O App não chama `/chat/geral`; não há evidência de uma única jornada mobile que combine o roteamento multiagente geral e um documento/foto enviado. Estudos ainda não tem fontes aprovadas. |
| Logs e monitoramento | Há rastreabilidade local e integração opcional com Langfuse. | Langfuse é desligado por padrão; não há evidência pública da configuração ativa no ambiente de produção. |
| Tratamento básico de erros | A API trata sessão ausente/expirada (`401`), limite (`429`) e indisponibilidade de LLM (`503`). O App converte esses estados em mensagens para a pessoa e pede autorização antes de uma reserva externa. | Isso documenta caminhos previstos no código, não uma medição de disponibilidade ou recuperação em produção. |

## Arquitetura de alto nível

```mermaid
flowchart LR
    P[Pessoa] --> A[App Expo<br/>Android APK ou PWA no iPhone]
    A -->|Auth e dados com RLS| S[Supabase Auth e Postgres]
    A -->|HTTPS + JWT Supabase| API[FastAPI na VPS]
    API --> G[Portões de segurança<br/>e roteamento]
    G --> O[LangGraph<br/>Chat geral e agentes]
    O --> R[Busca híbrida<br/>BM25 + ChromaDB + RRF]
    R --> C[Corpus curado<br/>Trechos aprovados]
    O --> L[Ollama local<br/>GPU na tailnet]
    API --> M[Endpoints multimodais<br/>PDF, OCR e visão]
    API --> H[SQLite na VPS<br/>Histórico e rastreabilidade]
    API -. quando ativado .-> F[Langfuse opcional]
    API -. com configuração e consentimento .-> X[Groq externo]
```

No fluxo de chat do App, a interface seleciona Nutrição ou Saúde Física e envia a mensagem à API com o JWT da sessão Supabase. A API valida a sessão e aplica os portões antes do agente. O agente recupera Trechos do corpus aprovado, prepara a resposta com o LLM local e verifica citações antes de devolver o resultado. O App guarda a resposta em `messages` no Supabase; a API mantém histórico e rastreabilidade local para dar contexto às conversas.

O Chat geral e os endpoints multimodais são fluxos distintos. O Chat geral pode encaminhar uma pergunta a mais de uma área e sincronizar respostas citadas. A importação multimodal lê texto ou imagem e retorna um resultado para revisão. O App atual não apresenta um Chat geral nem envia o resultado multimodal como contexto automático a esse chat.

## Stack observada

| Camada | Tecnologia | Uso |
|---|---|---|
| App mobile e web | React Native, Expo SDK 58, Expo Router e TypeScript | Android via APK e PWA no iPhone/navegadores |
| Identidade e dados do App | Supabase Auth, PostgreSQL e Row Level Security | Sessão por e-mail e dados separados por proprietário |
| API | Python 3.11+, FastAPI, container Docker | Chat, autenticação, importação e operações da IA |
| Orquestração | LangGraph | Portões, seleção de área, subgrafos dos agentes e sincronização |
| RAG | BM25, ChromaDB, RRF e reranker cross-encoder | Recuperação de Trechos aprovados por área |
| Embeddings | `intfloat/multilingual-e5-large` via fastembed | Vetores locais; os prefixos de consulta e passagem são configurados no backend |
| Modelos de linguagem | Ollama (`gemma4:e4b`, reserva `qwen2.5:7b`) | Síntese e tarefas de linguagem; Groq é uma reserva opcional sob condições explícitas |
| Persistência da conversa | SQLite na VPS e tabelas Supabase do App | Histórico para o agente e mensagens exibidas no App |
| Observabilidade | Logs locais, rastreabilidade e Langfuse opcional | Langfuse desligado por padrão e com destino local padrão |
| Deploy | GitHub Actions, Docker Compose, VPS, Tailscale e Cloudflare Pages | API na VPS; distribuição do APK Android e da PWA |

O agente de Estudos existe no backend, mas `corpus/estudos/rag/` não contém Trechos e as fontes candidatas seguem pendentes. O App em `develop` mantém Estudos como recurso em desenvolvimento.

## Execução e implantação

### Backend de IA

Use o guia [`infra/README.md`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/infra/README.md) para preparar a API, a VPS, a tailnet, o índice e o deploy. Para desenvolvimento local, o repositório documenta Python 3.11+, `uv`, Ollama opcional e execução da API:

```bash
uv sync
uv run uvicorn src.api:app --reload
```

Configure as variáveis de ambiente conforme [`.env.example`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/.env.example). Não versione `.env`, chaves nem tokens. Para usar o App real, a API precisa validar o JWT do projeto Supabase e ser acessível por HTTPS. O modo `CULTIVA_AUTH_DESLIGADA=true` é apenas para desenvolvimento local com dados sintéticos.

O deploy da API roda automaticamente em cada push na branch `main`. O processo calcula vetores novos fora da VPS, envia o código e o cache pela rede privada e sobe o container. A API usa a VPS; o Ollama fica num computador com GPU ligado pela tailnet. O índice deve ser gerado a partir do mesmo commit que será implantado. Veja detalhes, requisitos e recuperação no guia de infraestrutura.

### App

O App requer Node.js 22.13 ou superior. Configure as variáveis públicas documentadas em [`mobile/README.md`](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/blob/develop/mobile/README.md), incluindo URL e chave publicável do Supabase e `EXPO_PUBLIC_CULTIVA_API_URL`:

```bash
cd mobile
cp .env.example .env
npm ci
npm start
```

Use Expo Go compatível ou uma development build. O simulador iOS requer macOS e Xcode; isso não transforma o canal de distribuição atual em um app iOS nativo. O canal iPhone publicado é a PWA aberta no navegador e adicionada à Tela de Início.

Para releases, o PR promove `develop` para `main`. O workflow do Android publica APK quando `expo.version` ou `expo.android.versionCode` muda em `mobile/app.json`; o workflow web publica no Cloudflare Pages quando a mudança em `main` altera `mobile/`. O release Android mais recente observado nesta auditoria é [v1.2.0](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/releases/tag/v1.2.0), com o APK `cultiva-1.2.0-4.apk`. O workflow de publicação da PWA está configurado, mas esta auditoria não verificou o endereço público nem o estado do último deploy do Cloudflare.

## Demonstração ponta a ponta

### Jornada de chat disponível no App

1. Abra o APK de demonstração ou a PWA pelo endereço de produção fornecido pela equipe e entre com uma conta de demonstração confirmada. Use dados fictícios; o endereço ativo da PWA não foi verificado nesta auditoria.
2. Selecione **Agentes → Nutrição** e envie uma pergunta coberta pelo corpus, por exemplo: “Como a fibra solúvel da aveia age para reduzir o colesterol LDL?”.
3. O App obtém o token de sessão Supabase e envia a mensagem com `Authorization: Bearer <JWT>` para `POST /chat/nutricao`.
4. A API valida o token e o limite por pessoa. Os portões de risco, sinal de alerta e prompt injection são executados antes da resposta do agente.
5. O agente consulta a busca híbrida e entrega ao modelo os Trechos recuperados. A resposta só conserva afirmações com citação verificável; se faltar evidência, o serviço pode responder “não sei” ou indicar a lacuna.
6. A API devolve resposta, citações, tipo e tempos. O App mostra a resposta e as fontes e grava a mensagem no Supabase; o backend conserva o histórico no SQLite.
7. Repita no agente de Saúde Física com uma pergunta coberta por fontes dessa área. Para demonstrar sincronização multiárea, use o Chat geral do backend, por exemplo `uv run python -m src.demo_multiagentes`; isso demonstra o backend, não uma tela do App.

### Jornada multimodal disponível no App

1. Em **Agentes**, abra o scanner e escolha **Rótulo nutricional** ou **Documento**, ou use a importação de plano alimentar.
2. O App envia a foto, o texto ou o PDF ao endpoint multimodal correspondente, autenticado com o JWT. PDFs enviados e imagens são tratados em memória na API.
3. Para rótulos, OCR e visão precisam concordar para exibir valores. Para documento, o texto transcrito retorna para revisão. Os fluxos de plano alimentar estruturam o texto ou PDF recebido.
4. Revise e corrija o resultado no App. A gravação só ocorre depois da confirmação da pessoa.

Esse fluxo é uma demonstração multimodal do App, mas não é uma conversa multiagente com a imagem/PDF anexado automaticamente. A integração entre multimodal e Chat geral não está demonstrada no App atual.

### Falhas que a demonstração deve mostrar com segurança

| Situação | Comportamento esperado |
|---|---|
| Sessão ausente ou expirada | API/App indicam `401` e pedem novo login |
| Muitas chamadas em pouco tempo | API/App indicam `429` e orientam aguardar |
| Ollama indisponível no chat | API devolve `503 ia_local_indisponivel`; o App só repete no Groq se a configuração permitir e a pessoa autorizar na sessão |
| Falha de rede ou tempo limite no App | O cliente exibe uma mensagem de indisponibilidade; a pessoa pode tentar novamente |
| Documento inválido ou acima do limite | A API recusa o arquivo sem tratá-lo como conteúdo confiável |

## Evidências, pendências e limites

- O release Android v1.2.0 e seu APK são evidência de artefato publicado. O workflow do App define a publicação da PWA no Cloudflare Pages; o endereço ativo não foi verificado nesta documentação.
- O App possui chamadas para os endpoints de chat por área e multimodal. O plano de implementação do App ainda lista validação com projeto Supabase provisionado, API e dispositivos Android/iOS como pendente. Build ou publicação não provam funcionamento da jornada completa com serviços reais.
- O backend tem Chat geral, orquestração e sincronização, mas o App não chama `POST /chat/geral`. O agente de Estudos também não tem corpus aprovado.
- Langfuse é opcional e desligado por padrão. Não se deve apresentar monitoramento externo como ativo sem confirmação da configuração operacional.
- As avaliações de RAG, citações, risco, multimodal e latência medem conjuntos específicos e têm limitações documentadas em `eval/`; não são prova de estabilidade para todos os usuários.
- Os requisitos listados nesta entrega refletem o pedido de documentação. Quando a aprovação de uma decisão arquitetural não está registrada, ela continua classificada como proposta técnica ou requisito documentado com aprovação não confirmada.

## Referências principais

- [README do backend (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/README.md)
- [Estado do código do backend (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/docs/agentes/estado-do-codigo.md)
- [Orquestrador LangGraph (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/src/orquestrador/README.md)
- [API FastAPI (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/develop/src/api.py)
- [README do App (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/blob/develop/README.md)
- [README mobile e release (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/blob/develop/mobile/README.md)
- [Plano de implementação do App (`develop`)](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/blob/develop/IMPLEMENTATION_PLAN.md)
- [Release Android v1.2.0](https://github.com/Cultiva-Challenge-2-Residencia-IA/App/releases/tag/v1.2.0)
- [Entrega multimodal anterior](multimodal.md)
