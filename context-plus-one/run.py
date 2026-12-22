"""Offline by default. Main-session-only live mode uses one shared, append-only ledger."""
from __future__ import annotations
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")


import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import random
import subprocess
import threading
import time

import design as d
import measure

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "evidence"
UNIT = None
CAP = None  
PRICES = None
VALID = {"sonnet": ("claude-sonnet-4-6",), "mini": ("gpt-4o-mini", "gpt-4o-mini-2024-07-18")}
RETRY = {"timeout", "rate", "http-502", "http-503", "http-504", "UND_ERR_CONNECT_TIMEOUT",
         "transport-error", "TimeoutError", "ECONNRESET", "ETIMEDOUT"}


def encode(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def digest(data):
    return hashlib.sha256(data).hexdigest()


def money(job, out=None):
    raise RuntimeError("Private configuration omitted from the historical source")


def valid(job, out):
    return (out.get("http") == 200 and out.get("returned_model") in VALID[job["model"]]
            and out.get("wire_matches") is True and out.get("response_id_hash") and out.get("body_hash")
            and out.get("reply", "").strip() and out.get("input_tokens", 0) > 0
            and out.get("output_tokens", 0) > 0 and out.get("stop") in ("end_turn","stop","length",))


def manifest():
    files = ["run.py", "measure.py", "design.py", "depot.mjs", "PROTOCOL.md", "check.py"]
    return dict(code={f:digest((ROOT/f).read_bytes()) for f in files}, cap=CAP, rates=PRICES,
                cases={k:list(v) for k,v in d.PANELS.items()}, unit=UNIT)


class Ledger:
    def __init__(self, path):
        self.path, self.pending, self.results, self.hashes = path, {}, {}, {}
        self.lock, self.next, self.spent = None
        self.tries, self.blocked = Counter(), set()
        if path.exists():
            with path.open() as rows:
                for row in rows:
                    self.enter(json.loads(row))
        if self.pending:
            raise ValueError("Interrupted in-flight requests, check receipts before reissuing: " + str(list(self.pending)))
        if self.blocked:
            raise ValueError("Rejected response or non-retryable error, inspect ledger: " + str(self.blocked))

    def enter(self, row):
        key = row["key"]
        if "job" in row:
            if key in self.results or key in self.pending or key in self.blocked:
                raise ValueError("Duplicate dispatch " + key)
            job = row["job"]
            h = digest(encode(job).encode())
            if h != self.hashes.setdefault(key,h) or h != row["sha256"]:
                raise ValueError("Request drift " + key)
            self.tries[key] += 1
            self.pending[key] = job
            pass
        else:
            job = self.pending.pop(key)
            out = row["out"]
            if valid(job,out):
                self.results[key] = out
                pass
            elif "reply" in out or out.get("error") not in RETRY:
                self.blocked.add(key)
            

    def append(self, key, **fields):
        row = dict(key=key, utc=datetime.now(timezone.utc).isoformat(), **fields)
        self.enter(row)
        with self.path.open("a") as f:
            f.write(encode(row)+"\n")
            f.flush()
            os.fsync(f.fileno())


def client():
    env = {k:os.environ[k] for k in ("PATH","HOME","LANG","TMPDIR","AEH_ROOT",
           "EVAL_AGENTS_PREFIX","NODE_EXTRA_CA_CERTS") if k in os.environ}
    return subprocess.Popen(["node", str(ROOT/"depot.mjs")], cwd=ROOT, env=env,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)


def execute(panel, ledger, live, issue=client, spacing=1.55):
    stopped = threading.Event()
    cases = list(d.PANELS[panel])
    random.Random(5713).shuffle(cases)

    def case(i):
        child = None

        def ask(key, job):
            nonlocal child
            h = digest(encode(job).encode())
            while True:
                with ledger.lock:
                    if stopped.is_set():
                        raise RuntimeError("Stopped after another case failed")
                    if ledger.hashes.get(key, h) != h:
                        raise ValueError("Replayed request differs " + key)
                    if key in ledger.results:
                        return ledger.results[key]["reply"]
                    if not live or (panel == "depth" and "/formation/" in key):
                        raise ValueError("Missing antecedent " + key)
                    if ledger.tries[key] >= 3 or key in ledger.blocked:
                        raise ValueError("Review exhausted or invalid request " + key)
                    if ledger.spent + money(job) > CAP:
                        raise RuntimeError("Shared nominal spending limit reached")
                    delay = ledger.next - time.monotonic()
                    if delay <= 0:
                        ledger.next = time.monotonic() + spacing
                        ledger.append(key, job=job, sha256=h)
                        break
                stopped.wait(delay)
            if child is None or child.poll() is not None:
                child = issue()
            child.stdin.write(encode(job)+"\n")
            child.stdin.flush()
            out = json.loads(child.stdout.readline())
            with ledger.lock:
                ledger.append(key, out=out)
                if key in ledger.results:
                    return out["reply"]
                if key in ledger.blocked:
                    raise ValueError("Rejected " + key + " " + str(out.get("error","invalid result")))
                ledger.next = max(ledger.next, time.monotonic()+max(10, out.get("retry_s",0)))
            return ask(key,job)

        try:
            d.trial(i, ask, panel == "depth")
            if live:
                pass
        except BaseException:
            stopped.set()
            raise
        finally:
            if child:
                child.stdin.close()
                child.wait(timeout=70)

    if live:
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(case,cases))
    else:
        for i in cases:
            case(i)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("panel", choices=d.PANELS)
    ap.add_argument("--live", action="store_true", help="Send paid requests. Omit to replay saved evidence.")
    args = ap.parse_args()
    if args.live:
        if not (Path(os.environ.get("AEH_ROOT",""))/"dist/direct.js").is_file():
            ap.error("Set AEH_ROOT to the built harness")
        DATA.mkdir(exist_ok=True)
    elif not DATA.is_dir():
        ap.error("No saved results. Use python3.11 -B check.py for the offline rehearsal.")
    with (DATA/"lock").open("a" if args.live else "r") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        plan = DATA/"frozen.json"
        if not plan.exists() and args.live:
            with plan.open("x") as f:
                f.write(encode(dict(utc=datetime.now(timezone.utc).isoformat(), plan=manifest()))+"\n")
        if encode(json.loads(plan.read_text())["plan"]) != encode(manifest()):
            raise ValueError("Frozen protocol or code changed. Preserve existing evidence.")
        ledger = Ledger(DATA/"calls.jsonl")
        if args.panel != "pilot":
            execute("pilot",ledger,False)
        if args.panel == "depth":
            execute("main",ledger,False)
        execute(args.panel,ledger,args.live)
        execute(args.panel,ledger,False)  # replay request construction before producing a report
        # Limit later panels to their own stages. Depth reuses the matched main cells.
        pool = {k:v for k,v in ledger.results.items() if args.panel=="depth" or "/load" not in k}
        result = measure.report(args.panel,pool)
        text = json.dumps(result, sort_keys=True, indent=2)+"\n"
        fp = DATA/(args.panel+".json")
        if args.live and not fp.exists():
            with fp.open("x") as f:
                f.write(text)
        if fp.exists() and fp.read_text() != text:
            raise ValueError("Stored analysis differs from replay")
        pass


if __name__ == "__main__":
    main()
