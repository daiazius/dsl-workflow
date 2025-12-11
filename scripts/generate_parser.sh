#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
GRAMMAR_FILE="$ROOT_DIR/grammar/Workflow.g4"
OUT_DIR="$ROOT_DIR/workflow/generated"

ANTLR_LOCAL_JAR=""
for candidate in "$SCRIPT_DIR"/antlr-*.jar "$SCRIPT_DIR"/antlr4-*.jar; do
    if [[ -f "$candidate" ]]; then
        ANTLR_LOCAL_JAR="$candidate"
        break
    fi
done

if command -v antlr4 >/dev/null 2>&1; then
    GENERATOR=(antlr4)
elif [[ -n "${ANTLR_JAR:-}" ]]; then
    GENERATOR=(java -jar "$ANTLR_JAR")
elif [[ -n "$ANTLR_LOCAL_JAR" ]]; then
    GENERATOR=(java -jar "$ANTLR_LOCAL_JAR")
else
    echo "Não encontrei 'antlr4' no PATH, variável ANTLR_JAR ou antlr-*.jar em scripts/. Instale o ANTLR 4." >&2
    exit 1
fi

mkdir -p "$OUT_DIR"
"${GENERATOR[@]}" -Dlanguage=Python3 -visitor -o "$OUT_DIR" "$GRAMMAR_FILE"

echo "Parser gerado em $OUT_DIR"
