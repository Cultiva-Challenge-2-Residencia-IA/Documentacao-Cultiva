---
hide:
  - navigation
  - toc
---

<div class="hero" markdown>

# :material-sprout-outline: CULTIVA

<p class="tagline">Empoderando pessoas com IA para compreender melhor, decidir melhor e viver melhor.</p>

<span class="badge">ODS 3</span> <span class="badge">ODS 4</span> <span class="badge warn">Grupo 12</span>

</div>

> **Pergunta essencial:** como a IA pode transformar bons hábitos em decisões simples e sustentáveis, sem substituir o profissional?

O CULTIVA é um aplicativo, para Android (APK) e para iPhone e navegadores (versão web instalável pela Tela de Início), que reúne registros, agenda e agentes de IA por área. Em produção, o App tem check-in diário, agenda e chat com os agentes de **Nutrição** e de **Saúde Física**, que esclarecem dúvidas **sempre com fontes** e apoiam o planejamento da rotina. **Estudos** e **Saúde Mental** ainda estão em desenvolvimento.

!!! warning "Limite inegociável"
    A IA oferece apoio educativo e organizacional. **Não diagnostica, não prescreve** e não substitui a avaliação ou a orientação individualizada de profissionais.

## Navegue pela documentação

<div class="grid cards" markdown>

- :material-lightbulb-on-outline: **[Projeto](projeto/index.md)**

    Visão geral, problema, stakeholders, personas e premissas.

- :material-scale-balance: **[Regras de Negócio](regras-de-negocio.md)**

    As 18 regras (RN01 a RN18) que o sistema deve respeitar.

- :material-clipboard-check-outline: **[Requisitos](requisitos/index.md)**

    Funcionais, aplicados à IA, não funcionais e backlog.

- :material-shield-alert-outline: **[Riscos](riscos.md)**

    O que pode dar errado e como mitigamos.

- :material-chart-line: **[Métricas de Sucesso](metricas.md)**

    Como vamos medir uso, qualidade da IA, impacto e confiança.

- :material-source-branch: **[Sistema em produção](sistema/index.md)**

    App, API de IA, guardrails, corpus, dados e deploy, com diagramas.

- :material-scale-balance: **[Decisões](decisoes.md)**

    ADRs e decisões da equipe, com data e registro.

- :material-history: **[Histórico](historico.md)**

    O que mudou depois de cada entrega, por tema.

- :material-help-circle-outline: **[Guiding Questions](guiding-questions.md)**

    Perguntas que orientam as decisões de produto.

</div>

## Em uma frase por pilar

| Pilar | O que entrega |
|---|---|
| Integração | Aba Hoje com check-in e água, agenda e registros no mesmo App; o chat geral cruza Nutrição e Saúde Física |
| Confiança | Respostas só com fontes aprovadas, ou "não sei" |
| Segurança | Recusa de diagnóstico e prescrição; acolhimento e CVV 188 em sinais de risco |
| Privacidade | Coleta mínima, consentimento revogável e controle total dos dados (LGPD) |
