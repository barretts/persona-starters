# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,hashlib
D=Path(__file__).parent
sources={
 "comp":"2611.25673v1", "wang":"2606.08081v2","mem":"2610.30485v1","anchor":"2607.28818v1","migrate":"2007.05801v3","cupid":"2508.01674v2","sclar":"2310.11324"}
urls={}
for k,slug in sources.items():
 urls[k+'.pdf']='https://arxiv.org/pdf/'+slug
 urls[k+'.html']='https://arxiv.org/abs/'+slug
 urls[k+'-current.html']='https://arxiv.org/abs/'+slug.split('v')[0]
for k,slug in {'kc':'2026.emnlp-main.738','liu':'2024.tacl-1.9'}.items():
 for ext in ('html','pdf','bib'):
  urls[k+'.'+ext]='https://aclanthology.org/'+slug+('/' if ext=='html' else '.'+ext)
for k,x in {'kc':'10.18653/2026.emnlp-main.738','liu':'10.1162/tacl_a_00638','migrate':'10.1109/RO-MAN47096.2020.9223436'}.items():
 urls[k+'-cr.json']='https://api.crossref.org/works/'+x
 urls[k+'-doi.html']='https://doi.org/'+x
for k,slug in [('corrected','withheld'),('original','withheld')]:
 urls[k+'-zen.json']='https://zenodo.org/api/records/'+slug
 urls[k+'-zen.html']='https://zenodo.org/records/'+slug
 urls[k+'-dc.json']='https://api.datacite.org/dois/10.5281/zenodo.'+slug
 urls[k+'-doi.html']='https://doi.org/10.5281/zenodo.'+slug
urls['iclr.pdf']='https://proceedings.iclr.cc/paper_files/paper/2024/file/6c0e99d736da621403018ca7b32b1a4d-Paper-Conference.pdf'
urls['iclr.html']='https://proceedings.iclr.cc/paper_files/paper/2024/hash/6c0e99d736da621403018ca7b32b1a4d-Abstract-Conference.html'
urls['pi.html']='https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/compaction.md'
urls['pi-tag.html']='https://github.com/earendil-works/pi/blob/v1.4.0/packages/coding-agent/docs/compaction.md'
urls['pi-tag.md']='https://raw.githubusercontent.com/earendil-works/pi/v1.4.0/packages/coding-agent/docs/compaction.md'
urls['pi-current.md']='https://raw.githubusercontent.com/earendil-works/pi/main/packages/coding-agent/docs/compaction.md'
def get(it):
 k,u=it
 dest=D/k
 out={'url':u}
 p=subprocess.run(['curl','-q','-sSL','--proto','=https','--proto-redir','=https','--connect-timeout','12','--max-time','75','--retry','1','-o',str(dest),'-w','%{http_code}\t%{url_effective}',u],capture_output=True,text=True)
 stat,_,url=p.stdout.partition('\t')
 data=dest.read_bytes() if dest.exists() else b''
 out.update(code=stat,endpoint=url,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),pdf=data.startswith(b'%PDF'))
 return k,out
def run(urls,name):
 with ThreadPoolExecutor(4) as pool:report=dict(pool.map(get,urls.items()))
 (D/name).write_text(json.dumps(report,indent=2))
 print('fetched',len(report),'failures',[(k,s['code'])for k,s in report.items()if s['code']!='200' or k.endswith('pdf')and not s['pdf']])
if __name__=='__main__':run(urls,'fetched.json')
