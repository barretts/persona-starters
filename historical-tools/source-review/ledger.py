# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import csv,hashlib,json
import logging
logging.getLogger("pypdf").setLevel(logging.ERROR)
from pypdf import PdfReader
keys=json.load(open('keys.json'));lib=json.load(open('library.json'));sources=json.load(open('sources.json'))['sources']
rows=[r.split('|') for r in Path('notes.psv').read_text().splitlines()];assert set(keys)=={r[0] for r in rows}
with open('sources.tsv','w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n')
 w.writerow(['key','title','citable_record','material_checked','access','location','bearing_on_paper','pdf_pages','pdf_sha256'])
 for k,loc,claim in rows:
  v=lib[k];u=sources.get(k,v['url']);pdf=Path(k+'.pdf')
  h=hashlib.sha256(pdf.read_bytes()).hexdigest() if pdf.exists() else ''
  n=len(PdfReader(pdf).pages) if h else ''
  if not u.startswith('http'):
   u='https://arxiv.org/pdf/'+v.get('eprint',dict(migrate='2007.05801v3',lee='2601.13188v3',jain='2509.12517v3',dong='2511.23271v2',wang='2308.15022v4',compaction='2608.22752v1').get(k,u))
  u={'mourn':v['url'],'agent':v['url'],'prior2':v['url'],'jiang':v['url'],'cheng':'https://arxiv.org/pdf/2510.01395v1'}.get(k,u)
  access={'corti':'article text via web','autobio':'author copy via web','mourn':'publisher abstract','agent':'public Git snapshot and history','jiang':'publisher abstract and highlights','cheng':'publication abstract and earlier PDF','prior2':'complete corrected PDF and original edition'}.get(k,'targeted PDF check')
  w.writerow([keys[k],v['title'].replace('{','').replace('}',''),v['url'],u,access,loc,claim,n,h])
