#!/usr/bin/env bash
# Historical orchestration only. Live provider configuration is unavailable.
echo "Use the offline recount at the archive root." >&2
exit 1
# Runs after the main contrast, preserving every earlier attempt.
set -euo pipefail
cd "$(dirname "$0")"
: "${PYTHON:=python3}"
: "${ROOT:=evidence}"
: "${CUPID_PATH:?path to the reserved revision of CUPID test.parquet}"
: "${PS_TRANSPORT:=depot}"
export PS_TRANSPORT
if [ "$PS_TRANSPORT" = depot ]; then
  : "${AEH_ROOT:?set AEH_ROOT to a built agent-eval-harness}"
  export AEH_ROOT EVAL_AGENTS_PREFIX
fi
test -s "$ROOT/03-main/read/closed.json"
run_phase() {
  local loc=$1 driver=$2
  if [ ! -f "$loc/closed.json" ]; then
    "$PYTHON" "$driver" "$loc" --workers 3 --spacing 1.55 --live
  fi
}
T="$ROOT/04-teach"
for phase in turn0 turn1 turn2 turn3 write read; do
  if [ ! -f "$T/$phase/frozen.json" ]; then "$PYTHON" teach_cli.py "$T" "$phase"; fi
  run_phase "$T/$phase" batch.py
done
"$PYTHON" teach_cli.py "$T" score
"$PYTHON" make_long.py
C="$ROOT/05-cupid"
for phase in write read; do
  if [ ! -f "$C/$phase/frozen.json" ]; then "$PYTHON" external.py "$C" "$phase" --file "$CUPID_PATH"; fi
  run_phase "$C/$phase" batch_long.py
done
"$PYTHON" external.py "$C" score
S="$ROOT/06-sensitivity/read"
if [ ! -f "$S/frozen.json" ]; then "$PYTHON" robustness.py "$ROOT/03-main" "$S" plan; fi
run_phase "$S" batch.py
"$PYTHON" robustness.py "$ROOT/03-main" "$S" score
