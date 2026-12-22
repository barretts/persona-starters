#!/usr/bin/env bash
# Historical orchestration only. Live provider configuration is unavailable.
echo "Use the offline recount at the archive root." >&2
exit 1
# Invoke explicitly. Usable from any cwd. No scheduling, uploads or automatic sign-in.
set -euo pipefail
cd "$(dirname "$0")"
: "${PYTHON:=python3}"
: "${RUN:=evidence/03-main}"
: "${PS_TRANSPORT:=depot}"
export PS_TRANSPORT
if [ "$PS_TRANSPORT" = depot ]; then
  : "${AEH_ROOT:?set AEH_ROOT to the built agent-eval-harness}"
  export AEH_ROOT EVAL_AGENTS_PREFIX
fi
for part in write read; do
  if [ ! -f "$RUN/$part/frozen.json" ]; then
    "$PYTHON" design.py "$RUN" locked_main "$part"
  fi
  if [ ! -f "$RUN/$part/closed.json" ]; then
    "$PYTHON" batch.py "$RUN/$part" --workers 3 --spacing 1.55 --live
  fi
done
"$PYTHON" score.py "$RUN/read"
