#!/usr/bin/env bash
# Gera os SVGs dos diagramas (../NN-nome.svg) a partir dos JSON desta pasta, com o Archify.
# Sem argumentos gera todos; com nomes (ex.: 11-escolha-da-ia) gera só esses.
#
# Requisitos: Node 18+, Google Chrome ou Chromium, e o Archify instalado como skill
# (padrão: ~/.claude/skills/archify; outro caminho em ARCHIFY_DIR).
# Cada JSON passa pelos quatro portões do finalize (esquema, entrega, checagem e navegador);
# se um falhar, o script para sem tocar nos SVGs já publicados.
set -euo pipefail

AQUI="$(cd "$(dirname "$0")" && pwd)"
DESTINO="$(cd "$AQUI/.." && pwd)"
ARCHIFY="${ARCHIFY_DIR:-$HOME/.claude/skills/archify}"
export ARCHIFY_UPDATE_CHECK_DISABLED=1   # sem consulta de atualização no archify.si

[ -f "$ARCHIFY/bin/archify.mjs" ] || { echo "Archify não encontrado em $ARCHIFY (defina ARCHIFY_DIR)"; exit 1; }

TMP="$(mktemp -d)"
if [ "$#" -gt 0 ]; then alvos=("$@"); else alvos=($(cd "$AQUI" && ls *.architecture.json | sed 's/.architecture.json$//')); fi
for nome in "${alvos[@]}"; do
  json="$AQUI/$nome.architecture.json"
  node "$ARCHIFY/bin/archify.mjs" finalize architecture "$json" "$TMP/$nome.html" --quality showcase --json > "$TMP/$nome.recibo.json"
  node "$ARCHIFY/bin/export-svg.mjs" "$TMP/$nome.html" "$TMP/$nome.svg" light > /dev/null
  mv -f "$TMP/$nome.svg" "$DESTINO/$nome.svg"
  echo "ok: $nome.svg"
done
echo "Recibos de validação em $TMP"
