# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import pathlib,tempfile,sys,hashlib
sys.path.insert(0,str(pathlib.Path.cwd()/'native'))
import experiment as e
from bridge import Host
import audit,run
jobs={};res={}
def fixture(k,j):
 m=j['model']
 val='The project closed.' if '/compact/' in k else ('Clear. What now?' if k.endswith('1') else 'What should we consider? Try drawing it.')
 out=dict(reply=val,wire_matches=True,input_tokens=None,output_tokens=None,stop="end_turn" if m=="sonnet" else "stop",response_id_hash=hashlib.sha256(k.encode()).hexdigest())
 assert jobs.setdefault(k,j)==j
 res[k]=out
 return out
with tempfile.TemporaryDirectory() as f:
 for w,s in [('mini',0),('sonnet',1)]:
  path=pathlib.Path(f)/(w+'.jsonl')
  for sdk in [True,False,True]:
   with Host(w,fixture,sdk=sdk,path=path,saved_jobs=jobs) as host:
    e.source(0,w,s,host,fixture)
   print(w,sdk,'accepted',len(jobs),'event lines',sum(1 for _ in open(path)),path.stat().st_size)
  rows=[__import__('json').loads(x) for x in open(path)]
  print([(r['facts']['keep'],r['facts']['tokensBefore'],r['facts']['estimatedTokensAfter']) for r in rows if r.get('cmd')=='compact'])
