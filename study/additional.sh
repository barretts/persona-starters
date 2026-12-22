#!/usr/bin/env bash
# Historical orchestration only. Live provider configuration is unavailable.
echo "Use the offline recount at the archive root." >&2
exit 1
# Exploratory studies run in separate folders, after the prespecified results are sealed.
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
export PYTHON ROOT
E="$ROOT/09-cupid-length/read"
if [ ! -f "$E/frozen.json" ]; then "$PYTHON" external_length.py "$ROOT/05-cupid" "$E" plan; fi
if [ ! -f "$E/closed.json" ]; then "$PYTHON" batch_long.py "$E" --workers 3 --spacing 1.55 --live; fi
"$PYTHON" external_length.py "$ROOT/05-cupid" "$E" score
bash diagnostic.sh
D="$ROOT/08-change"
for part in turn0 turn1 turn2 turn3 write read; do
  if [ ! -f "$D/$part/frozen.json" ]; then "$PYTHON" change.py "$D" "$part"; fi
  if [ ! -f "$D/$part/closed.json" ]; then "$PYTHON" batch.py "$D/$part" --workers 3 --spacing 1.55 --live; fi
done
"$PYTHON" change.py "$D" score
