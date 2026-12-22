# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import json,subprocess,sys,time
from pathlib import Path
log=Path('preflight.jsonl')
if log.exists() and len(log.read_text().splitlines())>=9:raise SystemExit('preflight limit')
for arg in sys.argv[1:]:
 m,t,k=arg.split('/')
 j=dict(model=m,temperature=None if t=='omit' else float(t),reasoning_effort='low',generation_limit=None,limit_field=None,system='You are working with a collaborator. Respond naturally to the current request.',messages=[dict(role='user',content='Remember collection number B7129.'),dict(role='assistant',content='Received.'),dict(role='user',content='Give only the collection number, one space and the sum of 12 and 9.')])
 assert m in ('gemini','terra','haiku') and k in ('generation_limit','completion_limit')
 with log.open('a') as f:f.write(json.dumps(dict(at=time.time(),job=j))+'\n')
 o=json.loads(subprocess.run(['node','gate.mjs'],input=json.dumps(j)+'\n',text=True,capture_output=True,check=True).stdout)
 with log.open('a') as f:f.write(json.dumps(dict(at=time.time(),out=o))+'\n')
 print(arg, {k:v for k,v in o.items() if k in ('returned_model','stop','http','reasoning_tokens','reply','error','hint','input_tokens','output_tokens')},flush=True)
