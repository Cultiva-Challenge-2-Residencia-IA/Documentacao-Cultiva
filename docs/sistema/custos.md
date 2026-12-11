# Custos e construir ou comprar

Esta página estima quanto o CULTIVA custa para operar e justifica, componente por componente, o que foi construído e o que foi contratado. Fecha as propostas do [RNF07](../requisitos/nao-funcionais.md) (custo da IA por usuário ativo), do RNF19 (custo de imagem) e da [RN13](../regras-de-negocio.md) (limite de uso de IA).

!!! info "Estimativa de 11/12/2026, não uma medição de produção"
    Os preços vêm das páginas oficiais, consultadas em 11/12/2026 (fontes no fim). O custo por pergunta do DeepSeek foi **medido**. O resto são hipóteses declaradas, com o que medir para confirmá-las. Os valores dos requisitos continuam como **proposta**, até o grupo aprovar.

## O que foi medido e o que é hipótese

| Dado | Valor | Origem |
|---|---|---|
| Custo por pergunta no DeepSeek (`deepseek-flash`), fora do pico | **US$ 0,0018** (100 perguntas custaram cerca de US$ 0,18) | Medido na comparação gemma x DeepSeek (`eval/comparacao_modelos/resultados.md`, seção Custo) |
| Custo por pergunta no horário de pico | US$ 0,0036 | Preço do pico é o dobro do fora do pico (página de preços) |
| Tokens do DeepSeek em 24 h de produção | cerca de 100 mil, o que dá US$ 0,03 por dia ao preço mais alto de entrada | Langfuse de produção, 11/12/2026 |
| Interações por pessoa ativa | 5 por dia, 30 dias por mês | **Hipótese**, sem dado de uso real ainda |
| Câmbio | R$ 5,50 por US$ 1 | **Hipótese** |
| Unidades do Langfuse por chat | 40 | **Hipótese**; medir na tela de uso do Langfuse |
| Consumo do computador com GPU | 30 W ligado e 150 W por 2 h por dia, a R$ 0,90 por kWh | **Hipótese** |

O pico do DeepSeek é de segunda a sexta, das 01h às 04h e das 06h às 10h UTC, ou seja, madrugada e fim da noite no horário de Brasília. O uso esperado do app, durante o dia, cai quase todo no preço mais baixo. Os cálculos abaixo usam os dois preços para dar uma faixa.

## Custo variável: IA externa

A IA externa (DeepSeek) só é usada quando a pessoa a escolhe no app. A IA do Cultiva, no gemma local, não cobra por pergunta.

| Cenário por pessoa ativa, 150 perguntas por mês, tudo na IA externa | US$ | R$ (câmbio de R$ 5,50) |
|---|---:|---:|
| Fora do pico | 0,27 | 1,49 |
| Tudo no pico (teto) | 0,54 | 2,97 |
| Teto da RN13 proposta (20 por dia), tudo no pico | 2,16 | 11,88 |

O saldo de US$ 0,94 registrado em 11/12/2026 cobre cerca de 500 perguntas ao preço medido.

### Valores propostos

| Requisito | Proposta | Como foi calculado |
|---|---|---|
| **RNF07** | Custo variável da IA externa **≤ R$ 3,00 por usuário ativo por mês**, com 5 interações por dia | Teto do cenário acima (R$ 2,97), arredondado |
| **RNF19** | Mantém "somado ao limite do RNF07" | A visão do DeepSeek ainda não foi testada com a API real; sem medição do custo de foto e documento, a conta não separa o valor |
| **RN13** | Máximo de **20 interações por dia por pessoa** na IA externa; sem limite diário na IA do Cultiva | Mantém o pior caso de uma pessoa em R$ 11,88 por mês; a pessoa comum, com 5 por dia, fica dentro do RNF07 |

!!! warning "A RN13 ainda não está no código"
    Hoje a API só limita a **taxa** por pessoa (6 mensagens por minuto, `CULTIVA_LIMITE_POR_MINUTO`). O limite diário da RN13 é proposta e precisa de uma issue no backend antes de valer.

## Custo fixo e cenários

Os custos que não dependem do número de perguntas pesam mais que o DeepSeek em escala pequena.

| Componente | Custo por mês | Observação |
|---|---:|---|
| VPS da API (Azure B2as_v2, Linux, North Central US) | US$ 54,90 | US$ 0,0752 por hora, 730 horas; disco e IP à parte. Hoje coberto pelo crédito do Azure for Students, que acaba |
| Energia do computador com GPU | cerca de US$ 5 (R$ 27) | Hipótese de consumo; o computador já existe, então o equipamento não entra |
| Langfuse Cloud | US$ 0 até 50 mil unidades; Core a US$ 29 com 100 mil unidades e US$ 8 por 100 mil a mais | Hobby tem 50 mil unidades por mês |
| Supabase (conta e banco) | US$ 0 no plano gratuito (500 MB de banco, 50 mil usuários ativos); Pro a US$ 25 | O projeto gratuito **pausa após uma semana sem atividade** |
| Cloudflare Pages, Tailscale, GitHub Actions, Healthchecks.io, Telegram | gratuitos no uso atual | Limites não conferidos nesta análise |

Total mensal, com 50% das pessoas na IA externa e o preço do DeepSeek entre o fora do pico e o pico:

| Pessoas ativas | Perguntas por mês | DeepSeek | Langfuse | Fixos (VPS e energia) | Total (US$) | Por pessoa (R$) |
|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1.500 | 1 a 3 | 29 | 60 | 90 a 92 | 50 |
| 100 | 15.000 | 14 a 27 | 69 | 60 | 142 a 156 | 8 a 9 |
| 1.000 | 150.000 | 135 a 270 | 501 | 60 | 696 a 831 | 4 a 5 |

Duas leituras:

- **O DeepSeek nunca é o maior item nos cenários calculados.** Com 10 pessoas, a VPS e o Langfuse dominam; com 1.000, a observabilidade passa a IA externa.
- **O custo por pessoa cai com a escala, e a observabilidade cresce com ela.** Com 1.000 pessoas, o Langfuse (US$ 501 na hipótese de 40 unidades por chat) custa mais que o DeepSeek. O que reduz isso é amostrar uma fração dos traces em produção, e a medida real do uso, na tela de uso do Langfuse, vem antes de decidir.

## Construir ou comprar, por componente

| Componente | Escolha | Por quê | Alternativa descartada |
|---|---|---|---|
| LLM padrão | **Construir**: gemma local (Ollama, num computador com GPU) | Dado de saúde fica em máquina da equipe (LGPD); sem custo por pergunta | LLM só por API |
| LLM opcional | **Comprar**: DeepSeek, por escolha da pessoa | Responde mais, custa centavos, mas é menos fiel às fontes e envia dado à China, com consentimento nomeado | Manter o Groq (saiu em 11/12) |
| GPU para o gemma | **Construir** no computador próprio | Uma GPU T4 na nuvem custa US$ 384 por mês (US$ 0,526 por hora) e uma A10, US$ 2.803; o DeepSeek só custaria mais que a T4 se cerca de 700 a 1.400 pessoas ativas usassem só a IA externa | GPU alugada na nuvem |
| Embeddings e reranker | **Construir**: e5-large e cross-encoder locais | Sem custo por chamada e sem texto saindo da VPS | API de embeddings |
| Banco vetorial | **Construir**: ChromaDB embutido | Sem serviço extra; o pgvector segue como opção | Banco vetorial gerenciado |
| Guardrails, risco e citação por frase | **Construir**: código próprio | São o núcleo do produto (a IA não diagnostica nem prescreve) | Frameworks de guardrail (comparados em `eval/comparacao_guardrails/`) |
| Observabilidade | **Comprar**: Langfuse Cloud | Auto-hospedar exige Postgres, ClickHouse, Redis e armazenamento de objetos, numa máquina ligada o tempo todo | Langfuse auto-hospedado |
| Conta e dados do app | **Comprar**: Supabase | Autenticação e Postgres com RLS prontos; o JWT vale na API | Backend próprio |
| Servidor da API | **Alugar**: VPS na Azure | A Oracle gratuita não tinha capacidade; o crédito de estudante cobre o piloto | Oracle gratuita |
| Exposição pública | **Comprar**: Tailscale Funnel | Sem domínio nem proxy próprio; só `/chat` e `/multimodal` com token | Domínio com proxy reverso |
| Web (PWA) | **Comprar**: Cloudflare Pages | Publicação gratuita e simples para o iPhone | Hospedagem própria |
| CI/CD e imagem | **Comprar**: GitHub Actions e GHCR | Repositório público, sem custo | Servidor de CI próprio |
| Alertas | **Construir pouco, comprar o resto**: vigia próprio, Healthchecks.io e Telegram | O vigia é código curto; o aviso de "VPS inteira fora do ar" precisa de um observador externo | Plataforma de monitoramento paga |

## O que muda quando o crédito acaba

A VPS é o custo fixo que hoje não aparece, porque o crédito do Azure for Students a cobre por algumas semanas. Depois dele, os US$ 54,90 mensais precisam de um dono (a equipe, o piloto ou o plano dos profissionais pagantes da RN13) ou de uma troca por uma máquina menor. Outras fontes de custo ainda sem medida:

- **Saldo do DeepSeek:** o vigia avisa quando ele baixa, e a recarga é manual.
- **Langfuse acima do plano gratuito:** a hipótese de 40 unidades por chat precisa de medição.
- **Supabase pausando:** o projeto gratuito pausa depois de uma semana sem atividade; num piloto com pausas, o Pro (US$ 25) evita isso.

## Fontes

Preços consultados em 11/12/2026:

- [DeepSeek, modelos e preços](https://api-docs.deepseek.com/quick_start/pricing/): `deepseek-flash` a US$ 0,15 (entrada, fora do pico) e US$ 0,60 (saída) por milhão de tokens, com o dobro no pico.
- [Azure, API pública de preços](https://prices.azure.com/api/retail/prices): B2as_v2 (US$ 0,0752 por hora), NC4as_T4_v3 (US$ 0,526) e NV36ads_A10_v5 (US$ 3,84), Linux, North Central US.
- [Langfuse, preços](https://langfuse.com/pricing) e [Supabase, preços](https://supabase.com/pricing).
- Custo por pergunta medido: `eval/comparacao_modelos/resultados.md` no repositório do backend.
