# Riscos

| Risco | Impacto | Mitigação |
|---|---|---|
| IA parecer diagnosticar ou prescrever | Alto | Definir funções permitidas por agente; testar solicitações fora do escopo; revisar conteúdos de saúde com profissionais; orientar busca de atendimento |
| Respostas incorretas, desatualizadas ou com fontes que não sustentam a informação | Alto | Avaliar correspondência entre afirmações e documentos; informar quando não há evidência; permitir sinalizar erros |
| Dados sensíveis de saúde expostos | Alto | Coletar o mínimo; consentimento claro; segurança e conformidade com a LGPD |
| Impacto na saúde mental (dependência, ansiedade, crise) | Alto | Sem aconselhamento clínico; orientar a buscar ajuda em sinais de risco |
| Escopo grande demais (quatro abas) | Alto | Priorizar o fluxo principal nas três áreas iniciais; manter saúde mental, área do profissional e recursos sociais no backlog |
| Falhas de reconhecimento de áudio ou imagem | Alto | Mostrar o conteúdo reconhecido para confirmação; permitir correção; nada entra no histórico automaticamente |
| Erros de coordenação entre agentes (perda de contexto, contradições, acesso desnecessário) | Alto | Delimitar responsabilidades e permissões; compartilhar só o contexto necessário; testar solicitações entre áreas |
| Resumos que inventam, omitem ou distorcem registros | Alto | Comparar resumos com os registros originais; distinguir fatos de interpretações; permitir revisão antes de salvar ou compartilhar |
| Computador com GPU desligado ou sem placa: o chat da IA do Cultiva fica em 503, sem reserva automática | Alto | A IA externa continua atendendo; o vigia e o Healthchecks avisam no Telegram em até cerca de 10 min; mais de uma máquina com GPU é o próximo passo |
| Mudança do provedor ou do modelo sem aviso (por exemplo, o `deepseek-flash`), com os portões de risco calibrados no gemma | Médio | Relatório semanal de drift por modelo; rodar a régua e medir os portões antes de aceitar uma troca; versão do modelo registrada em cada trace |
| Saldo do DeepSeek esgotado ou custo da IA externa acima do previsto | Médio | Alerta de saldo; limite de 6 mensagens por minuto por pessoa; limite diário da RN13 proposto, ainda não implementado |
| Baixa adesão e abandono por esforço de registro | Médio | Registro rápido, resumos úteis e lembretes simples |
| Viés ou recomendações inadequadas a perfis diferentes | Médio | Testar com públicos variados e revisar as recomendações |
| Recomendação de profissionais vista como propaganda | Médio | Critérios transparentes de cadastro e indicação |
| Excesso de confiança na IA ou culpa por metas | Médio | Explicitar limitações; metas e lembretes ajustáveis; evitar linguagem culpabilizadora e comparações obrigatórias; avaliar a percepção nos testes |
