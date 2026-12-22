"""One-time administrative closure of the specified app-interrupted dispatches.
No network. Does not generate or recover a provider response.
"""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()))
from collections import Counter
import datetime, json, fcntl, time, os
import run, audit
from audit import require
p=run.DATA/'calls.jsonl'
original="614d18f93d02e466c58a626cccfd78a634b38dd12a1b5801f346b7b70cfaf1c2"
lost={'11/mini/1/post/project/free/read/sonnet/1':943875,'17/sonnet/1/short/observer/free/read/mini/0':39900}
with (run.DATA/'lock').open('r') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 raw=p.read_bytes()
 require(run.digest(raw)==original and raw.endswith(b'\n'),'Journal prefix changed')
 require(run.encode(json.load(open(run.DATA/'frozen.json'))['plan'])==run.encode(run.manifest()),'Changed method')
 l=run.Ledger.__new__(run.Ledger)
 l.__dict__.update(path=p,pending={},results={},hashes={},spent=None,tries=Counter(),blocked=set())
 ids=set(); attempted={}
 for line in raw.splitlines():
  o=json.loads(line);k=o['key']
  if 'job'in o:attempted[k]=o['utc']
  elif 'reply' in o['out']:
   require(o['out']['body_hash']==audit.body(l.pending[k]),'Wrong request')
   ids.add(o['out']['response_id_hash'])
  l.enter(o)
 require(len(ids)==len(l.results)==5736 and not l.blocked and sum(l.tries.values())==5739,'Ledger changed')
 pass
 pass
 now=datetime.datetime.now(datetime.timezone.utc)
 for k in lost:
  require(l.tries[k]==1 and (now-datetime.datetime.fromisoformat(attempted[k])).total_seconds()>60,'Wait past client timeout')
 event=dict(origin="local reconciliation",event="desktop app update interrupted active runner",
     cause="Process absent, exclusive file lock released, no response received by surviving ledger, client timeout elapsed.",
     completion="Unknown at provider. No generated reply, receipt ID, HTTP response or usage attributed.",
     mode="Append local transport-error records for the two missing outcomes. Preserve the full reservation and retry the original request only.",
     utc=now.isoformat(),prefix_sha256=original,prefix_bytes=len(raw),accepted_prior=5736,attempted_prior=5739,
     prior_units=None,reserve_units=None,affected=[dict(key=k,dispatch=attempted[k],sha256=l.hashes[k],reserve=None)for k in lost])
 with (run.DATA/'interruption-01.json').open('x') as f:
  json.dump(event,f,indent=2,sort_keys=True);f.write('\n');f.flush();os.fsync(f.fileno())
 for k in lost:
  l.append(k,out=dict(error="transport-error",origin="local-reconciliation",reason="app-update-interruption",
      provider_status="unknown",reference="interruption-01.json"))
 post=run.Ledger(p)
 pass
 pass
