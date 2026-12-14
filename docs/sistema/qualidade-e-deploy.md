# Qualidade, LLMOps e deploy

## LLMOps

[![LLMOps: avaliação e observação](../assets/sistema/09-llmops.svg)](../assets/sistema/09-llmops.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

### Antes do merge

| Peça | O que é |
|---|---|
| **Golden sets** | Conjuntos com Trecho e página esperados: o benchmark que serve de gate no CI, o v2 (com `dev` e `test`), a régua de perguntas reais, risco, alerta, prescrição, Saúde Física e outros. Os holdouts têm o SHA-256 registrado em `eval/holdouts.sha256.json` |
| **Medição** | `run_benchmark.py`, `benchmark_v2.py`, `benchmark_respostas.py`, a régua (`regua.py`, com a régua grande) e a comparação de modelos (gemma e DeepSeek) e de guardrails. Os experimentos de ablação rodam no Langfuse (`llm-puro`, `llm-rag`, `llm-rag-grafo`, `completo`), e só o `dev` sobe para o dataset |
| **Régua** | O chat inteiro respondendo perguntas reais, medido por dois juízes às cegas, com rubrica 0/1. O próprio juiz tem ruído, e qualquer comparação precisa descontá-lo |
| **`gates.toml`** | Limite de regressão entre execuções, guardrail legal sem falhas, recall e precisão mínimos para o risco e limites do "não sei". Os valores estão em [`eval/gates.toml`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/gates.toml) |

!!! warning "O que o gate não pega"
    O gate de recall no holdout de risco é **falha conhecida**: o CI mede só o léxico, sem Ollama, então o piso é baixo. Os gates de avaliação são **informativos**, não bloqueiam o merge. O que bloqueia é ruff, pytest e a integridade do corpus.

### Em produção

- Cada resposta leva `release` (commit ou arquivo `RELEASE`), versão do prompt e `corpus_version`.
- Os scores 0/1 por resposta alimentam as taxas do painel: `tipo_resposta`, `citacoes_validas`, `nao_sei`, `risco_acionado`, `prompt_injection`, `guardrail_lei_8234` e `lacuna_relevancia`.
- `POST /feedback/incorrect` grava o score `resposta_incorreta` no trace da resposta.
- O painel é importado no Langfuse a partir dos JSON de `docs/observabilidade-painel/` do repositório do backend. Os cards de latência, falhas e tokens cobrem o gemma e o DeepSeek, e há cards do modelo que respondeu e da relevância do melhor Trecho.
- **Alertas:** um serviço `vigia` na VPS confere a API, o Ollama, o saldo do DeepSeek, o disco e a memória e avisa pelo Telegram, com um sinal ao Healthchecks.io. O workflow `monitoramento.yml` (de hora em hora) julga as taxas e o p95 do chat no Langfuse, e o `drift.yml` (segundas-feiras) compara a semana. Os limites estão em `eval/operacao.toml` e são proposta, sem tráfego real por trás: com menos de 20 chats na janela, taxas e p95 não são julgados.
- Cada resposta de agente também entra num registro de rastreabilidade local, que sustenta o feedback de resposta incorreta.

### De volta ao corpus

A curadoria lê as lacunas exportadas, traz novas fontes pelo coletor e escreve novos casos nos golden sets. Esse último passo é **manual**: nada alimenta os golden sets sozinho.

## CI e deploy

[![CI e deploy](../assets/sistema/10-ci-e-deploy.svg)](../assets/sistema/10-ci-e-deploy.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

### Backend

- **Branches:** `develop` é a branch padrão e não faz deploy; `main` é só produção. A `main` recebe a `develop` por um PR de release.
- **CI do PR:** ruff, pytest e a integridade do corpus bloqueiam o merge. O job "Gates de avaliação" é informativo, com caches de modelo, de vetores e de notas do reranker; só roda quando o PR mexe em código ou dados que o benchmark usa. Duas execuções sobre o mesmo índice precisam dar relatórios idênticos.
- **Regressão do chat:** `tests/test_regressao_chat.py` passa casos fixos pelo serviço de chat com agentes e LLM falsos, sem Ollama.
- **Deploy** (`deploy.yml`), a cada push na `main` e só com o ambiente `producao`: calcula os vetores novos fora da VPS e constrói a imagem uma vez, no runner, publicando-a no GHCR com a tag do commit. A VPS só baixa e sobe a imagem: o `infra/atualizar.sh` espera a API ficar saudável e, se ela não ficar, **volta sozinho para a tag anterior**. O Trivy lista vulnerabilidades críticas e altas, só como informação. O arquivo `RELEASE` guarda o commit no ar. O rollback à mão é Actions, Deploy, Run workflow com a tag anterior, sem construir imagem nem recalcular vetores.
- **Imagem no CI:** quando o PR mexe em `infra/`, `pyproject.toml`, `uv.lock` ou `.dockerignore`, o job "Imagem (build)" constrói a imagem sem publicar. O Dependabot abre PRs semanais para a `develop`.

### VPS

- A VPS tem pouca memória; por isso o índice vetorial e os vetores são calculados fora dela, e a API roda em um único worker, com teto de 6 GB no container e rotação dos logs.
- A API escuta só no loopback. O Tailscale Funnel expõe `/chat` e `/multimodal`, todos com token.
- O LLM local roda num PC com GPU, na tailnet; a IA externa (DeepSeek) é chamada direto pela API, sem passar pelo Ollama. Perguntas do Chat geral, que chamam o LLM várias vezes, são as mais lentas.

### App

Todo PR de release da `develop` para a `main` entrega o APK (Android) e a versão web (iPhone e navegadores) juntos, salvo exceção justificada na descrição do PR. A cada push na `main`:

- o `release-apk.yml` decide primeiro se `version` ou `versionCode` mudaram em relação ao commit anterior; se não mudaram, o job do APK fica ignorado. Se mudaram, roda `expo prebuild` e `gradlew assembleRelease`, alinha e assina o APK com os segredos do ambiente `release` e publica um GitHub Release com `cultiva-<versão>-<código>.apk`. O fluxo falha se o release daquela versão já existir;
- o `release-web.yml`, quando o push altera o app, roda o typecheck e os testes, gera a versão web e publica no Cloudflare Pages, no mesmo ambiente `release`.

## Onde estão os números

Os valores medidos mudam a cada ciclo, então não ficam aqui. Cada um tem a fonte primeira no repositório do backend:

| O que | Onde |
|---|---|
| Todas as metas, com o número medido e a situação | [Painel de métricas](../painel-de-metricas.md) |
| Escolha do modelo local | [Escolha do modelo local](../qualidade/modelo-local.md) (retrato de 19/11/2026) |
| Fundamentação das respostas (RNF27) | `eval/fundamentacao/` |
| Risco e sinais de alerta | `eval/risco/` e `eval/alerta/` |
| Prescrição | `eval/prescricao/` |
| Régua de perguntas reais | `eval/regua/resultados.md` |
| LLM x RAG | [Relatório da semana 3](../entregas/semana-3.md) (retrato de 20/11/2026) |
| Estado geral de números e decisões do código | `docs/agentes/estado-do-codigo.md` |
