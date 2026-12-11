# App

O App é feito com Expo (React Native). No Android é distribuído por APK; no iPhone e em navegadores roda como versão web (PWA), publicada no Cloudflare Pages. Ele guarda a conta e os registros no Supabase e chama a API de IA só para o que usa inteligência artificial.

[![Abas do App, Supabase e API de IA](../assets/sistema/02-app.png)](../assets/sistema/02-app.png){ target=_blank }

<small>Clique na imagem para ampliar.</small>

## Abas

| Aba | O que faz |
|---|---|
| **Hoje** | Check-in do dia (corpo, mente, prioridade e nota), água e resumo do dia. A RPC `record_daily_checkin` cria tarefas a partir do check-in |
| **Agentes** | Chat com os agentes de Nutrição e de Saúde Física, scanner de foto e PDF, importação de plano alimentar e ficha de treino, cadernos e relatórios. Mental e Estudos aparecem como "em desenvolvimento" |
| **Agenda** | Semana e dia, tarefas e lembretes locais (notificações no aparelho, só no Android) |
| **Registros** | Histórico com filtros e exportação em CSV |
| **Perfil** | Consentimentos, exclusão de conversas e exclusão da conta |

## Conta

Cadastro por e-mail com um único aceite de armazenamento, confirmação por código e recuperação de senha por código.

Depois do cadastro, um **onboarding em 3 etapas**, com opções selecionáveis e que a pessoa pode pular, pergunta as áreas de interesse, objetivo e restrições alimentares, objetivo e frequência de treino, limitações físicas e horários de estudo. As áreas de interesse ficam só no App. O resto vira fatos da pessoa na API (`PUT /chat/usuarios/{id}/perfil`), só com o consentimento de memória; a condição de saúde exige um aceite à parte.

## O que o App envia à API de IA

Toda chamada leva `Authorization: Bearer <JWT do Supabase>`. O endereço base vem de `EXPO_PUBLIC_CULTIVA_API_URL`.

| Chamada | Uso |
|---|---|
| `GET /chat/status` | Se o Ollama está no ar e se o servidor oferece o DeepSeek. Sem `ia_externa`, o App não mostra a escolha da IA |
| `POST /chat/nutricao` e `POST /chat/saude-fisica` | Chat. O corpo leva `conversa_id`, `mensagem`, `modelo` (`cultiva` ou `externo`), `compartilhar_texto` e o `contexto` efêmero das áreas liberadas. O campo antigo `permitir_externo` é aceito e ignorado |
| `DELETE /chat/usuarios/{id}` | Apaga o histórico da pessoa na API |
| `POST /multimodal/pdf/texto` | Texto nativo de PDF, sem IA |
| `POST /multimodal/imagem/rotulo` | Leitura de rótulo nutricional |
| `POST /multimodal/imagem/documento/transcricao` | Transcrição de foto de documento |
| `POST /multimodal/plano-alimentar` | Estrutura um plano alimentar a partir de texto ou PDF |

O App salva a resposta do chat na tabela `messages` do Supabase, com `model: "cultiva-backend"`.

### Erros que a pessoa vê

- **401:** sessão expirada.
- **429:** limite de mensagens por minuto.
- **503 com `ia_local_indisponivel`:** o Ollama está fora do ar e a pessoa escolheu a IA do Cultiva. O chat fica indisponível até ele voltar ou até a pessoa trocar para a IA externa no menu do chat, se ela existir. Em foto e documento, o App pergunta uma vez por sessão se a pessoa aceita enviar ao DeepSeek (`permitir_deepseek: true`).

## Supabase

Quatro migrações criam as tabelas `checkins`, `tasks`, `notes`, `note_files`, `messages`, `events` e `preferences`. Todas têm `owner = auth.uid()` e RLS com a política `own_rows`. As RPCs são `record_checkin`, `record_daily_checkin` e `delete_my_account`. Anexos são guardados como texto em `note_files.content`, sem buckets de arquivo.

## Consentimentos no Perfil

- **Escolha da IA:** na primeira entrada num chat, a pessoa escolhe a IA padrão, a do Cultiva (local, nada sai) ou a externa (DeepSeek, na China), e pode trocar no menu (+) de cada chat. O App grava a data e a versão do aceite.
- **Contexto das áreas:** um aceite por bloco (check-in e agenda, Nutrição, Saúde Física, Estudos), além de memória e condição de saúde. Veja [Dados e privacidade](dados-e-privacidade.md).
- **Compartilhar conversas com a equipe:** vem desligado. Quando ligado, o App manda `compartilhar_texto: true` e o texto mascarado da conversa pode ir ao Langfuse.
- **Apagar conversas:** apaga no Supabase e na API.
- **Excluir conta:** o App apaga o histórico na API (um erro aí não bloqueia) e depois chama `delete_my_account`.

## Versão web (PWA) e iPhone

Não há app nativo para iPhone: a distribuição pela App Store e pelo TestFlight exige conta paga da Apple. No iPhone, a pessoa abre o endereço da versão web no Safari (ou no Chrome do iOS) e usa **Compartilhar, depois Adicionar à Tela de Início**. O iPhone não tem botão "Instalar", e o site não consegue abrir esse menu. Por isso, na tela de login, um aviso ensina o caminho. Ele volta a cada login novo e não aparece no app já instalado, no Android nem no computador.

Diferenças em relação ao app Android:

- **Lembretes:** não existem na versão web, e a tela avisa.
- **Sessão:** fica no `localStorage` do navegador. No Safari comum, o iOS pode apagá-la depois de cerca de 7 dias sem uso; instalada na Tela de Início, isso em geral não acontece.
- **Arquivos:** a exportação em CSV e os anexos são baixados pelo navegador, em vez de abrir o compartilhamento do sistema.
- **API de IA:** o endereço da versão web precisa estar em `CULTIVA_CORS_ORIGENS` na API.

A versão web foi validada num iPhone real e funcionou. O critério de compatibilidade com as duas versões mais recentes de cada plataforma segue como proposta ([RNF24](../requisitos/nao-funcionais.md)), porque a validação foi num aparelho só.

## Distribuição

Todo PR de release (da `develop` para a `main`) entrega os dois canais juntos, salvo exceção justificada na descrição do PR:

- **Android:** o `release-apk.yml` compila, assina e publica o APK (`cultiva-<versão>-<código>.apk`) num GitHub Release, mas só quando `version` ou `versionCode` mudam no `app.json`.
- **iPhone e navegadores:** o `release-web.yml` gera a versão web e publica no Cloudflare Pages a cada push na `main` que altere o app.

A versão atual está na lista de releases do repositório do App. Veja [Qualidade, LLMOps e deploy](qualidade-e-deploy.md).
