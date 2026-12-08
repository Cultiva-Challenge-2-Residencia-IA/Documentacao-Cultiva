# Sistema em produção

Esta seção descreve o que está no ar hoje: o backend de IA na `main` do repositório [CultivaProjetoFase1](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1) e o App, em Android e na versão web. O que não está no ar não aparece aqui.

!!! note "Sem versões nem números aqui"
    Versões, contagens de fontes e medições mudam a cada release. Esta seção descreve como o sistema é feito; os valores atuais estão nos repositórios (`eval/`, `eval/gates.toml`, `corpus/manifest.yaml` e a lista de releases do App).

```mermaid
flowchart LR
    P[Pessoa] --> A[App Expo<br/>Android APK ou PWA no iPhone]
    A -->|Auth e dados com RLS| S[Supabase Auth e Postgres]
    A -->|HTTPS + JWT| API[FastAPI na VPS]
    API --> G[Portões e roteamento]
    G --> O[LangGraph e agentes]
    O --> R[BM25 + ChromaDB]
    R --> C[Corpus aprovado]
    O --> L[Ollama local na tailnet]
    API -. opcional .-> F[Langfuse local por padrão]
```

## As peças

| Peça | O que é | Onde roda |
|---|---|---|
| **App CULTIVA** | App feito com Expo, com 5 abas: Hoje, Agentes, Agenda, Registros e Perfil | No Android, instalado por APK; no iPhone e em navegadores, pela versão web (PWA) adicionada à Tela de Início |
| **Supabase** | Conta (e-mail e código) e Postgres com RLS para os dados do App | Nuvem do Supabase |
| **API de IA** | FastAPI com o chat, os agentes, os guardrails e o multimodal | Container Docker numa VPS, exposta pelo Tailscale Funnel |
| **Ollama** | Roda o LLM local (`gemma4:e4b`, reserva `qwen2.5:7b`) | PC com GPU, ligado à VPS pela tailnet |
| **Groq** | Reserva externa de LLM, apenas com `ALLOW_EXTERNAL_LLM=true` e consentimento no pedido/sessão | Nuvem do Groq |
| **Langfuse** | Observabilidade opcional: traces e scores de qualidade | Desligado por padrão; destino local por padrão. Destino externo exige `ALLOW_EXTERNAL_LANGFUSE=true` |

O App fala diretamente com o Supabase para conta e dados, e com a API de IA para o chat e a importação de documentos. Envia o JWT da sessão do Supabase, que a API valida; não há Edge Function no caminho atual.

## Como ler esta seção

Os diagramas seguem do geral para o detalhe:

1. [App](app.md): o que cada aba grava e chama.
2. [Chat](chat.md): o caminho de uma mensagem e o agente de Nutrição, passo a passo.
3. [Guardrails](guardrails.md): os limites que o código impõe antes e depois da resposta.
4. [Multimodal](multimodal.md): PDF e foto, sempre com confirmação.
5. [Corpus e busca](corpus.md): de onde vêm as fontes e como o agente as encontra.
6. [Dados e privacidade](dados-e-privacidade.md): onde cada dado fica.
7. [Qualidade, LLMOps e deploy](qualidade-e-deploy.md): como medimos e como a mudança chega à produção.

## O que ainda não está no ar

- Entrada por **áudio**.
- **Onboarding** de perfil, contexto do App enviado ao chat, ações propostas pela IA e resumo semanal.
- Chat dos agentes de **Saúde Mental** e de **Estudos** no App (aparecem como "em desenvolvimento"). O agente de Estudos existe no backend, mas não tem fontes aprovadas e responde sempre com "não sei".
- Geração de PDF e fila de operação offline.

## Estado das decisões

!!! note "ADRs ainda como proposta"
    Os registros de decisão 0002 (contrato do corpus), 0004 (modelo local), 0005 (multiagentes) e 0006 (embeddings e banco vetorial) seguem como **proposta**, com aprovação do grupo pendente. O 0003 (provedor de LLM e dados pessoais) é decisão técnica provisória, com os adendos 6, 7 e 8 aprovados pelo grupo. Veja o [registro de decisões](../decisoes.md).

!!! warning "Limites que nenhum texto pode contradizer"
    A IA **não diagnostica nem prescreve**, **sempre cita fonte** e só salva registros vindos de foto, áudio ou PDF **depois da confirmação** da pessoa. As [regras de negócio](../regras-de-negocio.md) e os [requisitos](../requisitos/index.md) continuam valendo como estão.
