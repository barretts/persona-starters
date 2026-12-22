# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import json,zipfile as z,hashlib,io,sys,os,re,csv
from urllib.parse import unquote
D=Path.cwd()
out=Path(sys.argv[1])
def digest(b):return hashlib.sha256(b).hexdigest()
def comp(title,files,wrap=''):
    f=out/title
    data={}
    for p in sorted(files):
        assert p.is_file() and not p.is_symlink(),p
        key=str(files[p]).replace(os.sep,'/')
        assert not key.startswith('/') and not '..' in key.split('/') and key not in data,key
        b=p.read_bytes()
        if p.suffix.lower() not in ['.pdf']:
            assert not any(t in b for t in [b'/USER_ROOT/',b'/USER_ROOT',b'sensitive marker',b'AWS_SECRET_ACCESS_KEY=',b'.invalid',b'PRIVATE KEY-----',b'private-file',b'private-directory',b'sample-marker',b'test-marker',b'sample-text']),key
        data[key]=b
    if wrap:
        data['SHA256SUMS.txt']=''.join(digest(b)+'  '+name+'\n' for name,b in sorted(data.items())).encode()
    with z.ZipFile(f,'w',compression=z.ZIP_DEFLATED,compresslevel=8) as a:
        for name,b in sorted(data.items()):
            path=wrap+name
            a.writestr(path,b)
    with z.ZipFile(f) as a:
        assert a.testzip()==None
        assert all(a.read(wrap+name)==b for name,b in data.items())
    print(title,len(data),f.stat().st_size,digest(f.read_bytes())[:16])
paper=list((D/'draft').glob('*.tex'))+[D/'draft'/t for t in ['main.bbl','recovery.pdf','references.bib']]
comp('A-Considerable-Resemblance-source.zip',{p:p.name for p in paper})
files=dict()
for sub in ['human','study','draft']:
    for p in (D/sub).rglob('*'):
        if not p.is_file() or p.name.startswith('.') or p.name in ('Interim-results.pdf','run.lock') or '__pycache__' in p.parts or p.suffix in ('.tmp','.pyc','.log','.lock'):continue
        if p.suffix not in ('.tex','.json','.jsonl','.txt','.bbl','.bib','.md','.html','.cjs','.mjs','.sh','.py','.csv','.tsv','.pdf'):raise ValueError(p)
        files[p]=str(p.relative_to(D))
for f in ('README.md','research/references.bib'):files[D/f]=f
for f,key in files.items():
    if f.suffix=='.md' and not key.startswith('study/evidence'):
        for item in re.findall(r'\]\(([^)]+)\)',f.read_text()):
            if not item.startswith(('https:','#')):assert str((f.parent/unquote(item.split('#')[0])).resolve().relative_to(D)) in files.values(),(key,item)
comp('A-Considerable-Resemblance-reproduction.zip',files,'persona-starter/')

