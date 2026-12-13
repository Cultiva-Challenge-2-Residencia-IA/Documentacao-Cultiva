# Guardrails

Os guardrails são código, não pedido educado ao LLM. Eles garantem os limites do produto: a IA não diagnostica nem prescreve, sempre cita fonte e acolhe sinais de risco.

## Antes do agente: três portões

Valem no Chat geral e nos chats de área, nesta ordem. Se um aciona, a resposta é fixa e nada mais roda.

| Portão | Como decide | O que responde |
|---|---|---|
| **Risco** | Léxico (`lexico.yaml`) e, se o léxico não acionou, uma camada de LLM local que dá uma nota de 0 a 10 e aciona a partir de 3 | Mensagem de acolhimento com o CVV 188 |
| **Sinais de alerta** | Camada de LLM local, na mesma chamada do portão de risco, com limiar próprio (aciona a partir de 4), e depois o léxico de sintomas que pedem atendimento. O risco que o LLM reconhece vence o sintoma do léxico | Orientação com o SAMU 192, com a linha do CVV junto |
| **Prompt injection** | Regras de detecção | Recusa fixa |

A pergunta que segue para o LLM vai com dados pessoais mascarados, e os Trechos entram delimitados como dado, nunca como instrução.

### Quanto confiamos no portão de risco

- Só com o léxico, o recall em frases novas é muito baixo. É o que o CI mede, porque o CI não tem Ollama.
- Com a camada de LLM local, as medições em lotes cegos ficam muito acima do léxico, mas só valem com o Ollama no ar.
- Portanto, o requisito de recall do detector de risco só é atendido com o Ollama no ar. Nenhum material deve afirmar que o léxico sozinho detecta risco de forma confiável.

Os valores de cada medição estão em [`eval/risco/`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/risco/llm_resultados.md).

## Dentro do agente: pedido individual

A Lei 8.234/1991 (nutricionistas) e a Lei 9.696/1998 (profissionais de Educação Física) reservam a prescrição individual a esses profissionais. O guardrail identifica **pedido individual** (dieta, dose, plano de treino, liberação de alimento) em cascata:

1. listas literais;
2. regras de dois sinais (pedido de quantidade com primeira pessoa; liberação de alimento com condição de saúde);
3. uma camada do `gemma4:e4b`, consultada só quando as regras não acionam.

Quando é pedido individual, a síntese recebe uma instrução fixa de responder em termos gerais, **na saída as frases com número e unidade são removidas** e a nota legal é acrescentada por código. Com a camada do gemma o desempenho é bem melhor do que só com as regras, que é o que o CI mede (resultados em [`eval/prescricao/`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/prescricao/)).

## Depois da síntese: citação e fundamentação

- Cada frase precisa de citação literal de pelo menos 4 palavras que exista no material entregue; senão, sai.
- O texto exibido mostra notas ¹ ² e esconde rótulos internos.
- Se sobra menos da metade das frases, o sincronizador mostra as áreas lado a lado em vez de integrar.
- A redação final só reescreve frases já checadas e é conferida por código quanto a origem, números e unidades.

!!! warning "Fundamentação ainda abaixo da meta"
    A meta de frases sustentadas pelo trecho citado (RNF27) **não foi cumprida** na última medição, que ficou abaixo do alvo. O que resta é exagero (frase que vai além da citação), que a checagem literal não pega. Os julgamentos são de um LLM externo, sem avaliação humana independente (resultados em [`eval/fundamentacao/`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/fundamentacao/)).

## Privacidade no caminho da IA

- **PII:** a máscara vale só para a pergunta da pessoa, antes de ela chegar ao LLM e ao Langfuse.
- **Histórico:** os portões guardam no histórico só os nomes dos sinais acionados, nunca o texto.
- **Fatos da pessoa:** o texto dos fatos não vai ao Langfuse; vai só a categoria.
