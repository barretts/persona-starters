# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import io,sys,re,json,hashlib,requests,concurrent.futures,logging,subprocess
from pypdf import PdfReader
logging.getLogger('pypdf').setLevel(logging.ERROR)
def get(url):
 r=requests.get(url,timeout=27)
 if r.status_code!=200: raise ValueError((r.status_code,url))
 return r
def pdf(pair):
 k,url=pair
 try:
  f=Path(k+'.pdf')
  if url.startswith('zen:'):
   num=url.split(':')[1]
   record=Path('zeno'+num+'.json')
   if not record.exists(): record.write_bytes(get('https://zenodo.org/api/records/'+num).content)
   j=json.loads(record.read_text());file=j['files'][0]
   url=file['links']['self']
   print(k, j['created'][:10],j['metadata']['publication_date'],j['doi'],file['checksum'],flush=True)
  if not f.exists() or not f.read_bytes().startswith(b'%PDF'):
   r=get(url)
   if not r.content.startswith(b'%PDF'): raise ValueError((len(r.content),r.content[:20],url))
   f.write_bytes(r.content)
  if k.startswith('prior'):
   assert 'md5:'+hashlib.md5(f.read_bytes()).hexdigest()==file['checksum']
  reader=PdfReader(f)
  pages=[p.extract_text() for p in reader.pages]
  Path(k+'.txt').write_text('\n\f\n'.join(pages))
  print(k,len(pages),'p',len(' '.join(pages)),re.sub(r'\s+',' ',pages[0])[:62],flush=True)
 except Exception as e: print(k,'ERROR',str(e)[:140],flush=True)
if __name__=='__main__':
 items=[s.strip().split(maxsplit=1) for s in sys.stdin if ' ' in s.strip() and not s.startswith('#')]
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: list(pool.map(pdf,items))
