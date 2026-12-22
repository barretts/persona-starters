#!/usr/bin/env bash
# Historical orchestration only. Live provider configuration is unavailable.
echo "Use the offline recount at the archive root." >&2
exit 1
# Exploratory follow-up after the primary calibration miss, never a replacement.
set -euo pipefail
cd "$(dirname "$0")"
: "${PYTHON:=python3}"
: "${ROOT:=evidence}"
: "${PS_TRANSPORT:=depot}"
export PS_TRANSPORT
if [ "$PS_TRANSPORT" = depot ]; then
  : "${AEH_ROOT:?set AEH_ROOT to a built agent-eval-harness}"
  export AEH_ROOT EVAL_AGENTS_PREFIX
fi
A="$ROOT/03-main"
B="$ROOT/07-elicitation/read"
if [ ! -f "$B/frozen.json" ]; then "$PYTHON" elicitation.py "$A" "$B" plan; fi
if [ ! -f "$B/closed.json" ]; then
  "$PYTHON" batch.py "$B" --workers 3 --spacing 1.55 --live
fi
"$PYTHON" elicitation.py "$A" "$B" score
