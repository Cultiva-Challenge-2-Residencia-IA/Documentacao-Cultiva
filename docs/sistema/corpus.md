# Corpus e busca

O agente só responde com fontes aprovadas. O corpus é versionado no repositório, e a aprovação de cada fonte é humana.

## Ingestão

[![Ingestão do corpus](../assets/sistema/07-corpus.svg)](../assets/sistema/07-corpus.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

| Etapa | O que acontece |
|---|---|
| **Coletor de fontes** | `coletar_fonte.py` busca no Europe PMC e no PubMed e baixa originais só dos domínios de `corpus/fontes_confiaveis.yaml` (HTTPS, com cada redirecionamento conferido). Guarda o SHA-256 e registra a fonte como `pendente` |
| **Manifesto** | `corpus/manifest.yaml` é o catálogo único: origem, licença, versão, SHA-256, tipo e `approval_status` de cada fonte |
| **Conversão** | PDF (PyMuPDF) e HTML viram Markdown, com OCR quando precisa |
| **Trechos** | O texto é dividido em Trechos em JSONL, cada um com cabeçalho contextual e nível de evidência derivado do tipo de fonte |
| **Verificação** | O CI confere o hash e a integridade, e que os Trechos batem com o manifesto e a origem |
| **Embeddings** | `multilingual-e5-large` rodando local pelo fastembed, com os prefixos `query:` e `passage:` |
| **Índices** | ChromaDB persistente (HNSW por cosseno) e índice BM25 |

O portão de aprovação deixa entrar no índice **só** fontes `aprovado`. O coletor nunca grava Trechos nem índice, e nunca envia pergunta de uma pessoa a serviço externo.

### Tamanho do corpus

Nutrição, Saúde Física e Estudos têm fontes aprovadas e Trechos no índice. Estudos ainda tem também candidatas pendentes, que ficam fora do índice até a aprovação. A contagem atual de fontes e de Trechos está em [`corpus/manifest.yaml`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/corpus/manifest.yaml) e nos relatórios de cada área. Licenças restritivas ou `pendente` seguem o aceite de risco registrado nas [decisões](../decisoes.md) e não bloqueiam o uso acadêmico.

!!! info "Índice novo a cada mudança"
    Mudar Trechos, modelo de embeddings, prefixos ou parâmetros do HNSW gera uma coleção nova no ChromaDB. Os vetores vêm de um cache por modelo e texto, então só Trechos novos ou alterados são recalculados. Indexar tudo em CPU é lento, e na VPS a indexação estourou a memória, por isso o índice é calculado fora dela.

## Busca híbrida

[![Busca híbrida](../assets/sistema/05-busca-hibrida.svg)](../assets/sistema/05-busca-hibrida.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

1. **BM25** com sinônimos clínicos e **busca densa** no ChromaDB rodam em paralelo. Em Saúde Física, a consulta também ganha os termos das fontes em inglês para gírias de academia (glossário), e uma chamada curta ao LLM gera uma consulta extra em inglês, porque quase todos os Trechos dessa área estão em inglês.
2. A **fusão RRF** junta as listas, com no máximo 2 Trechos por documento.
3. O **reranker** cross-encoder `jina-reranker-v2-base-multilingual` reordena os primeiros candidatos. Está ligado em Nutrição e em Saúde Física e desligado em Estudos. A licença é CC BY-NC 4.0; uso comercial exige trocar o modelo.
4. Ficam **4 Trechos**, que seguem para a síntese.

Antes da síntese, o "não sei" age sobre perguntas fora do domínio: o cosseno do Trecho mais próximo fica abaixo de um limiar calibrado para o modelo de embeddings **e** a pergunta não tem termo do vocabulário da área. O filtro de relevância (nota do reranker abaixo de um limiar) está ligado só em Saúde Física, onde separa melhor o que o corpus cobre; quando nenhum Trecho passa, o LLM reformula a busca uma vez antes da lacuna. Em Nutrição e em Saúde Física, o avaliador de evidência ainda pede ao LLM que diga quais Trechos respondem à pergunta, e sem nenhum a resposta é a lacuna (veja [Chat e agentes](chat.md#agente-de-nutricao)).

### Medição

Os resultados do reranker e do filtro de relevância, com critérios e limitações, estão em [`eval/relevancia/resultados.md`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/relevancia/resultados.md).

## Lacunas

Cada "não sei", lacuna de relevância ou resposta sem base de um agente vira uma linha no SQLite do histórico, com a pergunta mascarada, a área, o tipo e a data. A exportação (`python -m src.chat.lacunas exportar`) é material interno da curadoria: não entra em issues nem em PRs.
