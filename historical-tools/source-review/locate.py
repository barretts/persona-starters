# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import re,sys
def scan(k,needle,n=4,w=76,offset=0):
 t=Path(k+'.txt').read_text()
 pages=t.split('\f')
 print(k,end=' ')
 rows=[]
 for p,x in enumerate(pages,1):
  x=re.sub(r'\s+',' ',x.replace('\0','').replace('-\n',''))
  for m in re.finditer(needle,x,flags=re.I):
   if not rows or p!=rows[-1][0] or m.start()>rows[-1][1]+w:
    rows.append((p,m.start(),x[max(m.start()-w,0):m.end()+w]))
 for p,_,s in rows[offset:n+offset]:print('p'+str(p),s)
 if not rows:print('no match')
if __name__=='__main__':
 for line in sys.stdin:
  if not line.strip(): continue
  a,b=line.strip().split(' ',1); k,*v=a.split(':'); scan(k,b,*map(int,v))
