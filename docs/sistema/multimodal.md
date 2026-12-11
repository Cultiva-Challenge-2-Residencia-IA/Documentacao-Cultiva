# Multimodal

A pessoa pode mandar PDF e foto. Nenhum desses formatos vira registro sozinho: a API devolve a leitura com `requer_confirmacao`, o App mostra o resultado, a pessoa revisa e corrige, e **só depois do aceite** o App grava no Supabase.

[![Multimodal com confirmação](../assets/sistema/06-multimodal.svg)](../assets/sistema/06-multimodal.svg){ target=_blank }

<small>Clique na imagem para ampliar.</small>

## Endpoints usados pelo App

| Endpoint | O que faz | Regra principal |
|---|---|---|
| `POST /multimodal/pdf/texto` | Extrai o texto nativo do PDF | Sem IA |
| `POST /multimodal/imagem/rotulo` | Lê a tabela nutricional de um rótulo | Dois leitores, OCR (Tesseract) e visão do gemma; o valor só aparece quando os dois concordam |
| `POST /multimodal/imagem/documento/transcricao` | Transcreve uma foto de documento | OCR e visão do gemma |
| `POST /multimodal/plano-alimentar` | Estrutura um plano alimentar a partir de texto ou PDF | `gemma4:e4b`, depois `qwen2.5:7b`; DeepSeek só com `permitir_deepseek` |

Sem IA local e sem a autorização da pessoa para o DeepSeek, o plano alimentar responde 503 com `ia_local_indisponivel`. Quando o Ollama está fora e o servidor oferece o DeepSeek, o App pergunta uma vez por sessão antes de enviar a foto ou o documento. Como esse material pode trazer dado de saúde, o envio ao DeepSeek (China) pede esse aceite na hora.

## Resumo e pergunta sobre o documento

A API também tem `POST /multimodal/pdf/resumo`, `/pdf/pergunta`, `/imagem/documento/resumo` e `/imagem/documento/pergunta` (várias fotos de um mesmo documento), usados pela interface de teste e pela demonstração. Esses fluxos seguem regras mais rígidas:

- cada frase precisa de citação literal da página (`D<n>`) ou de um Trecho do corpus (`T<n>`);
- todo número da frase deve estar na citação, com a mesma unidade ("40 g" não passa contra "40 mg");
- um PDF com instrução dirigida à IA não vai ao modelo (falha fechada);
- a pergunta passa pelos mesmos portões do chat.

## Limites

- **Só em memória:** o material enviado não é salvo no servidor e não entra no corpus.
- **Imagem grande:** acima de um limite de pixels é recusada pelo cabeçalho, antes de descomprimir.
- **Foto de prato de comida** está fora do escopo e foi para o backlog.
- **Áudio** ainda não está no ar.

## O que medimos

| Fluxo | O que a medição mostrou | Fonte |
|---|---|---|
| Resumo e pergunta sobre PDF | Fidelidade medida por juiz externo; as falhas são omissões de condição | [`eval/multimodal/resultado_pdf.md`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/multimodal/resultado_pdf.md) |
| Rótulo em imagem sintética | Nenhum valor errado exibido; a cobertura cai bastante em foto inclinada | [`eval/multimodal/resultado_imagem.md`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/multimodal/resultado_imagem.md) |
| Explicação do rótulo com o corpus | Fidelidade abaixo da meta | [`eval/multimodal/resultado_imagem.md`](https://github.com/Cultiva-Challenge-2-Residencia-IA/CultivaProjetoFase1/blob/main/eval/multimodal/resultado_imagem.md) |

Os julgamentos foram feitos por um LLM externo, sem pessoa. As parciais do PDF são omissões de condição (por exemplo, a dose sem o "em jejum"), que a checagem de número não pega.
