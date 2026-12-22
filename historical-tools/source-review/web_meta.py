# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import requests,pathlib,concurrent.futures
paths={'j-oa':'https://api.openalex.org/works/https://doi.org/10.1016/j.daai.2026.100087','j-cr':'https://api.crossref.org/works/10.1016/j.daai.2026.100087','j-elsevier':'https://api.elsevier.com/content/article/doi/10.1016/j.daai.2026.100087','j-ref':'https://www.sciencedirect.com/science/article/pii/S3050741326000261','j-sem':'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.daai.2026.100087?fields=title,openAccessPdf,publicationDate','j-keaip':'https://www.keaipublishing.com/en/journals/design-and-artificial-intelligence/most-downloaded-articles/'}
def get(i):
 try:
  k,u=i
  r=requests.get(u,timeout=12)
  print(k,r.status_code,len(r.content),r.headers.get('content-type','')[:20],flush=True)
  if r.status_code==200:pathlib.Path(k).write_bytes(r.content)
 except Exception as e: print(k,str(e)[:70])
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(get,paths.items()))
