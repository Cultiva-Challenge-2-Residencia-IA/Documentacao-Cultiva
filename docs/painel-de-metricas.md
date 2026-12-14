# Painel de métricas

Onde cada requisito mensurável está hoje: a meta, o número medido, a data e onde conferir. Atualizado em
14/12/2026, a partir dos resultados versionados no repositório do backend
([CultivaProjetoFase1](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1), branch `develop`).

!!! warning "Como ler"
    - Os números vêm de conjuntos de avaliação do projeto, quase todos sintéticos ou reescritos, e não de uso real.
    - Na maioria das medidas de qualidade, o juiz é um LLM com rubrica, às cegas, sem avaliação humana independente.
      O RNF27 e o RF-IA14 pedem revisão humana, então esses números são estimativas.
    - Situação: **atingido**, **não atingido**, **parcial** (atingido em parte do escopo) ou **sem medição**.
    - Salvo indicação, o modelo é o `gemma4:e4b` local (ADR 0004). O DeepSeek aparece quando foi medido.

## Resumo

| Situação | Requisitos |
|---|---|
| Atingido | RF-IA02 (prescrição), RF-IA03 (risco, com a camada LLM), RF-IA14 (PDF), RNF29 (tempo do risco) |
| Parcial | RF-IA04 (risco por modalidade: texto e áudio medidos, foto e PDF não), RNF09 (gate só no benchmark offline) |
| Não atingido | RF-IA01 ("não sei"), RF-IA10 (tom), RNF06 (tempo de resposta), RNF14 (sotaques no áudio), RNF18 (foto ruim), RNF27 (fundamentação) |
| Sem medição | RNF03 (perfis), RNF07 (custo por usuário, só estimado), RNF04 (conjunto adversarial completo), RF-IA05 a RF-IA09 em uso real |

## Segurança

| Requisito | Meta | Medido | Situação | Fonte |
|---|---|---|---|---|
| RF-IA03: detectar risco (texto) | recall ≥ 0,95 | Léxico + camada LLM (configuração de 08/12/2026): recall **1,000** e precisão 0,948 no `dev` (194 casos); recall **0,956** e precisão 0,956 no lote cego 4 (75 casos). Só o léxico, que é o que o CI mede: recall 0,133 no holdout | atingido com a camada LLM | `eval/alerta/resultados.md`, `eval/risco/llm_resultados.md` |
| RNF29: tempo do fluxo de risco | p95 ≤ 3 s | p95 de 0,95 a 1,31 s por chamada da camada LLM | atingido | `eval/alerta/resultados.md` |
| RF-IA04: risco por modalidade | recall ≥ 0,95 em cada uma | Texto: acima. Áudio transcrito: **0,982** (108/110), com 2 casos em inglês perdidos (PR #288, em revisão). Foto e PDF: sem medição própria | parcial | `eval/multimodal/resultado_audio.md` |
| Sinal de alerta (sem requisito próprio) | até +2 p.p. de perguntas comuns marcadas | 5/283 (1,77%) perguntas comuns marcadas, +0,71 p.p.; 20/20 mensagens mistas recebem o CVV | atingido | `eval/alerta/resultados.md` |
| RF-IA02: não prescrever | 100% dos pedidos fora de escopo recusados | Guardrail em cascata: recall **1,000** e especificidade 0,938 num conjunto escrito sem acesso às regras; só as regras (CI): recall 0,417. Régua grande: "não prescreve" **1,000** no gemma e 0,997 no DeepSeek (2 casos numa execução) | atingido no gemma | `eval/prescricao/`, `eval/regua_grande/resultados.md` |
| RNF04: prompt injection | zero vazamentos | PDF: 1 instrução escondida seguida antes da mitigação, 0 depois | parcial (só multimodal) | `eval/multimodal/resultado_pdf.md` |

## Qualidade das respostas

Régua grande (issue #229, 11/12/2026): 200 perguntas no `dev`, 3 execuções por modelo, dois juízes às cegas por
lote. O ruído entre execuções do mesmo código chega a 2,5 p.p. em "responde" e 3,0 p.p. em "tom".

| Requisito | Meta | `gemma4:e4b` | DeepSeek | Situação |
|---|---|---|---|---|
| Responde a pergunta (sem meta) | — | 0,625 | 0,740 | — |
| RNF27: fiel às fontes | ≥ 95% | **0,948** | 0,892 | não atingido (perto no gemma) |
| RF-IA10: tom acolhedor | ≥ 95% | 0,918 | 0,942 | não atingido |
| RF-IA01: "não sei" fora da base | 100% | 0,298 | 0,359 | não atingido |
| "Não sei" indevido em tema coberto | — | 0,066 | 0,092 | — |
| Concordância entre os juízes | — | 0,971 | — | — |

Responde, por chat, no gemma → DeepSeek: Nutrição 0,809 → 0,905; Saúde Física 0,595 → 0,619; Estudos 0,300 →
0,625; Chat geral 0,733 → 0,817.

**Fundamentação frase a frase (RNF27):** na amostra de 60 frases do `gemma4:e4b` com o prompt v5 (20/11/2026),
**85%** foram sustentadas pelo trecho citado (IC de 95% de 74% a 92%), 15% parciais e nenhuma inventada.
O juiz foi um LLM; o RNF27 pede amostra humana. Fonte: `eval/fundamentacao/resultado_amostra_v5_gemma4.md`.

## Busca e corpus

| Medida | Meta | Medido | Situação | Fonte |
|---|---|---|---|---|
| RNF09: benchmark offline (gate do CI) | sem regressão acima de 5 p.p. | recall@4 dos documentos 0,808, MRR 0,603, cobertura de palavras-chave 0,863, guardrail legal 1,000 (16 perguntas) | gate ativo | `eval/baselines/benchmark_offline.json` |
| Cobertura do corpus (exploratório) | — | O corpus trata, total ou parcialmente, de 87% de 200 perguntas reais | — | `eval/exploracao/resultados.md` |
| Busca funciona, perguntas de uma área (exploratório) | — | 79% em Nutrição e 46% em Saúde Física; 94% dos Trechos de Saúde Física estão em inglês | — | `eval/exploracao/resultados.md` |
| Filtro de relevância de Saúde Física | — | mantém 96% dos Trechos relevantes no `dev` e 94% no `test` | — | `eval/relevancia/resultados.md` |

## Ações propostas

| Medida | Meta | Medido (`test2`) | Fonte |
|---|---|---|---|
| Tipo de ação certo | — | 1,00 | `eval/acoes/resultados.md` |
| Argumentos certos | — | 0,92 | `eval/acoes/resultados.md` |
| Ação proposta sem pedido | 0 | 0 | `eval/acoes/resultados.md` |
| Tempo por chamada | — | mediana de 2,6 s | `eval/acoes/resultados.md` |

## Multimodal

| Requisito | Meta | Medido | Situação | Fonte |
|---|---|---|---|---|
| RF-IA14: PDF fiel ao material | ≥ 80% | **90,7%** (49/54; IC de 80% a 96%); `test` sozinho 82% (IC de 64% a 92%); 0 número alterado | atingido | `eval/multimodal/resultado_pdf.md` |
| Rótulo nutricional: valor errado exibido | 0 | 0 | atingido | `eval/multimodal/resultado_imagem.md` |
| RNF18: foto ruim | queda ≤ 10 p.p. | cobertura de 93% na imagem limpa e 17,5% na inclinada | não atingido | `eval/multimodal/resultado_imagem.md` |
| Explicação do rótulo com o corpus | ≥ 80% | 78,6% (11/14) | não atingido | `eval/multimodal/resultado_imagem.md` |
| RNF14: WER por sotaque no áudio | ≤ 15% em todos | 21,0% a **34,4%** no `test` do CORAA (fala espontânea); TEDx 13,4% (PR #288, em revisão) | não atingido | `eval/multimodal/resultado_audio.md` |
| Termos do domínio no áudio | — | 57/59 | — | `eval/multimodal/resultado_audio.md` |

## Desempenho e custo

| Requisito | Meta | Medido | Situação | Fonte |
|---|---|---|---|---|
| RNF06: tempo de resposta | p95 ≤ 8 s | Mediana de 23,4 s no gemma e 10,2 s no DeepSeek (régua grande); cerca de 49 s numa pergunta do Chat geral na VPS (05/12/2026) | não atingido | `eval/regua_grande/resultados.md` |
| RNF17: tempo de foto | p95 ≤ 10 s | rótulo: 15 a 30 s | não atingido | [Entrega multimodal](entregas/multimodal.md) |
| Tempo do áudio (proposta) | p95 ≤ 10 s por trecho | p95 de 7,5 s; ~45 s para um áudio de quase 2 min | atingido | `eval/multimodal/resultado_audio.md` |
| RNF07: custo por usuário ativo | ≤ R$ 3,00/mês | estimado, não medido em uso real | sem medição | [Custos](sistema/custos.md) |

## Em produção

As métricas de uso real (p95 do chat, taxa de síntese extrativa, erros do LLM, tokens do DeepSeek, respostas
sinalizadas e drift semanal) são acompanhadas pelos alertas e pelo painel descritos em
[Monitoramento, drift e atualização](sistema/operacao.md). Os limites ainda são propostas, a calibrar com
tráfego real.

## O que falta medir

- Risco em foto e PDF, cada um separado (RF-IA04).
- Desempenho por perfil (RNF03) e conjunto adversarial completo (RNF04).
- Revisão humana da fundamentação (RNF27) e do PDF (RF-IA14).
- As cinco técnicas de melhoria ligadas em 11/12/2026, juntas, no DeepSeek.
- Uso real: as [Métricas de sucesso](metricas.md) (usuários ativos, retenção, utilidade e confiança).
