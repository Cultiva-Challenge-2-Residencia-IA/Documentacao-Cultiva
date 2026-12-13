# Sistema em produção

Esta seção descreve o que está no ar hoje: o backend de IA na `main` do repositório [CultivaProjetoFase1](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1) e o App, em Android e na versão web. O que não está no ar não aparece aqui.

!!! note "Sem versões nem números aqui"
    Versões, contagens de fontes e medições mudam a cada release. Esta seção descreve como o sistema é feito; os valores atuais estão nos repositórios (`eval/`, `eval/gates.toml`, `corpus/manifest.yaml` e a lista de releases do App).

[![Visão geral do sistema em produção](../assets/sistema/01-visao-geral.svg)](../assets/sistema/01-visao-geral.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

## As peças

| Peça | O que é | Onde roda |
|---|---|---|
| **App CULTIVA** | App feito com Expo, com 5 abas: Hoje, Agentes, Agenda, Registros e Perfil | No Android, instalado por APK; no iPhone e em navegadores, pela versão web (PWA) adicionada à Tela de Início |
| **Supabase** | Conta (e-mail e código) e Postgres com RLS para os dados do App | Nuvem do Supabase |
| **API de IA** | FastAPI com o chat, os agentes, os guardrails e o multimodal | Container Docker numa VPS, exposta pelo Tailscale Funnel |
| **Ollama** | Roda o LLM local (`gemma4:e4b`, reserva `qwen2.5:7b`) | PC com GPU, ligado à VPS pela tailnet |
| **DeepSeek** | IA externa, só quando a pessoa a escolhe no chat. Também lê foto e documento se o Ollama não responde e a pessoa autoriza na hora | Nuvem do DeepSeek (empresa na China) |
| **Langfuse** | Traces e scores de qualidade | Langfuse Cloud (EUA) |

O App fala com o Supabase para conta e dados, e com a API de IA para tudo o que usa inteligência artificial. A API valida o mesmo JWT que o Supabase emitiu, então não existe um segundo login.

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
- **Resumo semanal** na tela do App. O endpoint existe na API (`POST /resumo/semanal`), mas o App ainda não o chama.
- **Agenda de 30 dias e hora local** no check-in e o novo texto de consentimento: estão na `develop` do App e saem na próxima versão. O assistente de rotina (registros e planejamento) já está na API em produção e, até lá, usa só o que o App envia hoje.
- Chat dos agentes de **Saúde Mental** e de **Estudos** no App (aparecem como "em desenvolvimento"). O agente de Estudos existe na API, com fontes aprovadas, mas o App ainda não tem o chat dele.
- Geração de PDF e fila de operação offline.

## Estado das decisões

!!! note "ADRs ainda como proposta"
    Os registros de decisão 0002 (contrato do corpus), 0004 (modelo local), 0005 (multiagentes), 0006 (embeddings e banco vetorial) e 0007 (custos e construir ou comprar) seguem como **proposta**, com aprovação do grupo pendente. O 0003 (provedor de LLM e dados pessoais) é decisão técnica provisória, com os adendos 6, 7 e 8 aprovados pelo grupo e, em 11/12/2026, os do DeepSeek e da saída do Groq aprovados pelo mantenedor. Veja o [registro de decisões](../decisoes.md).

!!! warning "Limites que nenhum texto pode contradizer"
    A IA **não diagnostica nem prescreve**, **sempre cita fonte** e só salva registros vindos de foto, áudio ou PDF **depois da confirmação** da pessoa. As [regras de negócio](../regras-de-negocio.md) e os [requisitos](../requisitos/index.md) continuam valendo como estão.
