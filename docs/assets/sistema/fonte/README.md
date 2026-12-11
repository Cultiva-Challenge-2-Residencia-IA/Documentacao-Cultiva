# Fonte dos diagramas do sistema

Cada diagrama é um arquivo `NN-nome.architecture.json` (tipo `architecture` do [Archify](https://github.com/tt-a1i/archify), posicionado em grade) e vira `../NN-nome.svg`. O SVG é o que o site publica.

## Regenerar

```bash
docs/assets/sistema/fonte/gerar.sh
```

Precisa de Node 18+, de Chrome ou Chromium e do Archify instalado como skill (`~/.claude/skills/archify`; outro caminho em `ARCHIFY_DIR`). O script valida cada JSON pelos quatro portões do `finalize` (esquema, entrega, checagem e navegador) antes de exportar o SVG, e desliga a consulta de atualização.

## Convenções

- **Grade, não layout automático.** O modo automático sobrepõe as fronteiras quando um grupo não é contíguo. Cada fronteira (`boundaries`) envolve só um retângulo de células (`row` e `col`) que nenhuma outra fronteira ocupa.
- **Fluxos longos em zigue-zague**, para as setas não se cruzarem.
- **`size` em cada componente.** O texto precisa caber: o validador reprova rótulo ou sublabel que estoura o cartão.
- **Texto curto.** O diagrama é para leitura rápida; o detalhe fica na página.
- **Legenda em português:** `meta.translations` com `legend.title` e `meta.legend.entries` com o nome de cada tipo.
- Mostram só o que está na `main`.

A fonte JetBrains Mono embutida nos SVGs tem licença OFL (a do Archify).
