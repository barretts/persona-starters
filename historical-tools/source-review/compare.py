# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import json,subprocess as s
def load(a,n):
 return json.loads(s.check_output(['git','show',a+':prompt-system/experts/expert-'+n+'.json']))
if __name__=='__main__':
 for n in ['ux-rogers','manager-blackmore','qa-popper','performance-knuth']:
  for a in ['c2959d9a','db0b374c']:
   d=load(a,n);print(n,a,d['personaIntro'][:390]);print("Voice:",str(d.get('voice'))[:175])
 for a in ['c2959d9a','db0b374c','a7c84124','dfd1cad2']:
  ds=[load(a,p.stem[7:]) for p in sorted(Path('prompt-system/experts').glob('expert*.json'))]
  print(a,len(ds),len(json.dumps(ds,ensure_ascii=False)),sum(len(d['personaIntro'].split()) for d in ds),sum(len(str(d.get("voice")).split()) for d in ds))
