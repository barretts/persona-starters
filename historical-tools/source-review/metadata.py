# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import requests, json, pathlib, concurrent.futures, sys, time
D=json.load(open('sources.json'))
def one(t):
 k,u=t
 f=pathlib.Path(k+'.meta')
 if f.exists(): return
 try:
  if k in D['doi']: url='https://api.crossref.org/works/'+D['doi'][k]
  elif 'aclanthology.org' in u: url=u.replace('.pdf','.bib')
  elif len(u)==10 and u[0].isdigit(): url='https://arxiv.org/abs/'+u
  else: return
  a=requests.get(url,timeout=17)
  if a.status_code==200: f.write_bytes(a.content)
  else: print('missing',k,a.status_code,flush=True)
 except Exception as e:print('error',k,str(e)[:64],flush=True)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as tp: list(tp.map(one, {**D['sources'],**D['doi']}.items()))
 print('records',len(list(pathlib.Path('.').glob('*.meta'))))
