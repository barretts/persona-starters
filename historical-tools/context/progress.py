# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from collections import Counter
import sys,json,datetime,pathlib
sys.path.insert(0,str(pathlib.Path.cwd()))
import run
l=run.Ledger.__new__(run.Ledger)
l.__dict__.update(pending={},results={},hashes={},spent=None,tries=Counter(),blocked=set())
t0=None
for ln in open('evidence/calls.jsonl'):
 if ln.endswith('\n'):
  d=json.loads(ln)
  if t0 is None: t0=d.get("utc")
  l.enter(d)
print(t0,d.get("utc"),len(l.results),'valid of',sum(l.tries.values()), 'pending',list(l.pending),'blocked',list(l.blocked))
pass
print(Counter((k.split('/')[0]+('L' if '/load' in k else '')) for k in l.results).most_common()[-5:])
