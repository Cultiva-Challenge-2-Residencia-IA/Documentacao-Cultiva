# App

O App é Android, feito com Expo (React Native) e distribuído por APK. Ele guarda a conta e os registros no Supabase e chama a API de IA só para o que usa inteligência artificial.

[![Abas do App, Supabase e API de IA](../assets/sistema/02-app.png)](../assets/sistema/02-app.png){ target=_blank }

<small>Clique na imagem para ampliar.</small>

## Abas

| Aba | O que faz |
|---|---|
| **Hoje** | Check-in do dia (corpo, mente, prioridade e nota), água e resumo do dia. A RPC `record_daily_checkin` cria tarefas a partir do check-in |
| **Agentes** | Chat com os agentes de Nutrição e de Saúde Física, scanner de foto e PDF, importação de plano alimentar e ficha de treino, cadernos e relatórios. Mental e Estudos aparecem como "em desenvolvimento" |
| **Agenda** | Semana e dia, tarefas e lembretes locais (notificações no aparelho) |
| **Registros** | Histórico com filtros e exportação em CSV |
| **Perfil** | Consentimentos, exclusão de conversas e exclusão da conta |

## Conta

Cadastro por e-mail com um único aceite de armazenamento, confirmação por código e recuperação de senha por código. Não há onboarding de perfil (objetivos, alergias): ele ainda não existe.

## O que o App envia à API de IA

Toda chamada leva `Authorization: Bearer <JWT do Supabase>`. O endereço base vem de `EXPO_PUBLIC_CULTIVA_API_URL`.

| Chamada | Uso |
|---|---|
| `POST /chat/nutricao` e `POST /chat/saude-fisica` | Chat. O corpo leva `conversa_id`, `mensagem`, `permitir_externo` e `compartilhar_texto` |
| `DELETE /chat/usuarios/{id}` | Apaga o histórico da pessoa na API |
| `POST /multimodal/pdf/texto` | Texto nativo de PDF, sem IA |
| `POST /multimodal/imagem/rotulo` | Leitura de rótulo nutricional |
| `POST /multimodal/imagem/documento/transcricao` | Transcrição de foto de documento |
| `POST /multimodal/plano-alimentar` | Estrutura um plano alimentar a partir de texto ou PDF |

O App salva a resposta do chat na tabela `messages` do Supabase, com `model: "cultiva-backend"`.

### Erros que a pessoa vê

- **401:** sessão expirada.
- **429:** limite de mensagens por minuto.
- **503 com `ia_local_indisponivel`:** o Ollama está fora do ar. O App pergunta uma vez por sessão se a pessoa aceita enviar ao Groq; só então repete o pedido com `permitir_externo: true`.

## Supabase

Quatro migrações criam as tabelas `checkins`, `tasks`, `notes`, `note_files`, `messages`, `events` e `preferences`. Todas têm `owner = auth.uid()` e RLS com a política `own_rows`. As RPCs são `record_checkin`, `record_daily_checkin` e `delete_my_account`. Anexos são guardados como texto em `note_files.content`, sem buckets de arquivo.

## Consentimentos no Perfil

- **Compartilhar conversas com a equipe:** vem desligado. Quando ligado, o App manda `compartilhar_texto: true` e o texto mascarado da conversa pode ir ao Langfuse.
- **Apagar conversas:** apaga no Supabase e na API.
- **Excluir conta:** o App apaga o histórico na API (um erro aí não bloqueia) e depois chama `delete_my_account`.

## Distribuição

O APK sai do GitHub Actions a cada push na `main`: `expo prebuild`, `gradlew assembleRelease`, assinatura e publicação de um GitHub Release (`cultiva-<versão>-<código>.apk`). A versão atual está na lista de releases do repositório do App. Veja [Qualidade, LLMOps e deploy](qualidade-e-deploy.md).
