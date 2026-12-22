# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import json,re
from pathlib import Path
for key in json.load(open("keys.json")):
 f=Path(key+'.txt')
 if not f.exists():continue
 s=f.read_text()
 versions=re.findall(r'arXiv:\s*(\d{4}\.\d{4,5}v\d+)\s+\[',s[:12000])
 if versions:
  k=json.load(open('library.json'))[key]
  if k.get('eprint',versions[0])!=versions[0]: print('version mismatch',key,versions[0],k['eprint'])
for line in __import__('sys').stdin:
 k,parts=line.rstrip().split(' ',1);pages=[re.sub(r'\s+',' ',t.replace('-\n','')).lower() for t in Path(k+'.txt').read_text().split('\f')]
 print(k,*[p+'='+','.join(str(n) for n,x in enumerate(pages,1) if p.lower() in x)[:23] for p in parts.split('|')])
