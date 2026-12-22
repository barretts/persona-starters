# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
from urllib.parse import unquote,urlsplit
import csv,json,re,subprocess,collections,hashlib
from bs4 import BeautifulSoup as BS
base=Path('.')/'research'
docs=sorted(base.glob('*.md'))
anchors={};links=[];bib=json.loads(subprocess.check_output(['pandoc','-f','bibtex','-t','csljson',base/'references.bib'],text=True))
rows=list(csv.DictReader((base/'sources.tsv').open(),delimiter='\t'))
assert len(rows)==len(bib)==len({v['key'] for v in rows})==len({v['citable_record'] for v in rows})
kk={v:k for k,v in json.load(open('keys.json')).items()}
for b,r in zip(bib,rows):
 assert b['id']==r['key'] and b['URL']==r['citable_record'] and b.get('author') and b.get('title') and b['issued']
 if r['pdf_sha256']:
  assert hashlib.sha256(Path(kk[r['key']]+'.pdf').read_bytes()).hexdigest()==r['pdf_sha256']
for p in docs:
 html=subprocess.check_output(['pandoc','-f','gfm','-t','html5',p],text=True); (Path('verify-'+p.stem+'.html')).write_text(html)
 doc=BS(html,'html.parser');anchors[p]={x['id'] for x in doc.select('[id]')}
 for l in doc.select('a[href]'):links.append((p,l.get('href')))
 for tb in doc.select('table'):
  ls=[len(r.select('td,th')) for r in tb.select('tr')];assert len(set(ls))==1,ls
 print(p.name,len(doc.find_all('table')),'tables',len(doc.select('a[href]')),'links')
local=0;web=[]
for p,link in links:
 x=urlsplit(link)
 if x.scheme:assert x.scheme=='https';web.append(link);continue
 t=(base/unquote(x.path)).resolve() if x.path else p
 assert t.is_file(),t
 local+=1
 if x.fragment:
  if m:=re.match(r'L(\d+)-L(\d+)',x.fragment):
   assert 0<int(m[1])<=int(m[2])<=len(t.read_text().splitlines()),x
  else:assert x.fragment in anchors[t],x
print(local,'local links;',len(set(web)), 'different web links;',sum(bool(r['pdf_sha256']) for r in rows),'PDF checksums;',len(bib),'unique bib keys with ledger match')
Path('links.json').write_text(json.dumps(sorted(set(web))))
