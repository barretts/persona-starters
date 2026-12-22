# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import pathlib,sys,re,hashlib,subprocess,tarfile,concurrent.futures,os
from pathlib import Path
os.chdir(Path(__file__).parent)
db={s.splitlines()[0][5:]:s for s in Path('texlive.tlpdb').read_text().split('\n\n') if s.startswith('name ')}
p=Path("packages");p.mkdir(exist_ok=True)
def dependencies(keys):
 packages=set()
 def walk(k):
  k=k.replace('.ARCH','.universal-darwin')
  if k in packages:return
  if k not in db: print("unknown",k);return
  packages.add(k)
  for d in re.findall(r'^depend (.*)$',db[k],re.M):
   if d.startswith('setting_'):continue
   walk(d)
 for k in keys:walk(k)
 return sorted(k for k in packages if 'containersize' in db[k] and not k.startswith(('scheme-','collection-')))
def get(k):
 s=db[k];f=p/(k+'.tar.xz')
 chk=re.search(r'^containerchecksum (.*)$',s,re.M).group(1)
 if not f.exists()or hashlib.sha512(f.read_bytes()).hexdigest()!=chk:
  result=subprocess.run(['curl','-q','-fsSL','--proto','=https','--max-time','100','--retry','2','-o',str(f),'https://ftp.math.utah.edu/pub/tex/historic/systems/texlive/2025/tlnet-final/archive/'+f.name],capture_output=True)
  if result.returncode: return (k,result.stderr.decode()[:94])
 if hashlib.sha512(f.read_bytes()).hexdigest()!=chk: return(k,'Hash mismatch')
 return (k,'ok')
def extract(keys):
 home=Path('texlive');home.mkdir(exist_ok=True)
 for k in keys:
  root=home/'texmf-dist' if 'relocated 1' in db[k].splitlines()else home
  with tarfile.open(p/(k+'.tar.xz'))as t:
   for f in t.getmembers():
    if f.name.startswith('tlpkg/tlpobj/'):continue
    target=root/f.name
    if target.is_file() or target.is_symlink():continue
    if f.isdir():continue
    assert target.resolve().is_relative_to(home.resolve()) and (f.isfile()or f.issym()or f.islnk())
    if f.issym():assert (target.parent/f.linkname).resolve().is_relative_to(home.resolve())
    if f.islnk():assert (root/f.linkname).resolve().is_relative_to(home.resolve())
    t.extract(f,path=root,filter='data')
if __name__=="__main__":
 k=dependencies(sys.argv[1:]or ['scheme-basic','lm','microtype','fancyhdr','booktabs','xcolor','natbib','hyperref','geometry','amsmath','tools','texlive-scripts','iftex','cm-super','url'])
 print("pkgs",len(k),"size",round(sum(int(re.search(r'^containersize (.*)$',db[x],re.M).group(1))for x in k)/1e6,2),flush=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=5)as pool:results=dict(pool.map(get,k))
 err={a:s for a,s in results.items()if s!='ok'}
 print("verified",len(k)-len(err),"errors",len(err),list(err.items())[:8],flush=True)
 extract([key for key in k if key not in err])
