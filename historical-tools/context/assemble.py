"""Local build and integrity checks for the revised working paper and its replication packet."""
from __future__ import annotations
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib,re,sys,os,io,json,datetime,unicodedata,subprocess,tempfile,stat
ROOT=Path.cwd()
PAPER=ROOT/'manuscript'
OUT=ROOT/'distribution'
PDF="A-Considerable-Resemblance.pdf"
ORIGINAL='A-Considerable-Resemblance-reproduction.zip'
def sha(data):return hashlib.sha256(data).hexdigest()
def matches(f,digest):return sha(f.read_bytes())==digest
def safe(b,name):
    for q in (b'BEGIN PRIVATE KEY',b'-----BEGIN OPENSSH',
              b'proxy-authorization:',b'api_key=sk-',b'@example.org'):
        if q.lower() in b.lower():raise ValueError('Inspect host path or credential marker in '+name+' ('+q.decode()+')')
    if re.search(br'/(?:Users|private/tmp)/[A-Za-z0-9_.-]+|\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{28,}|AIza[\w-]{33,})\b|Header [a-zA-Z0-9_./+-]{14,}',b):
        raise ValueError("Inspect authentication marker in "+name)
def info(name):
    assert not name.startswith('/') and '..' not in Path(name).parts
    z=ZipInfo(name,(2026,12,19,0,0,0));z.create_system=3;z.external_attr=(stat.S_IFREG|0o644)<<16;z.compress_type=ZIP_DEFLATED
    return z
def manifest(entries):return ''.join(f"{s}  {k}\n" for k,s in sorted(entries.items())).encode()
def paper_source():
    files=[p for p in PAPER.iterdir() if p.suffix in ('.tex','.bbl','.bib') or p.name in ('recovery.pdf','patterns.pdf')]
    assert {'main.tex','main.bbl','references.bib','recovery.pdf'}<={f.name for f in files}
    return sorted(files)
def make_source(root):
    with ZipFile(root/'A-Considerable-Resemblance-revised-source.zip','x') as z:
        for f in paper_source():
            b=f.read_bytes()
            if f.suffix!='.pdf':safe(b,f.name)
            z.writestr(info(f.name),b,compresslevel=9)
def included():
    direct=['PROTOCOL.md','README.md','design.py','measure.py','check.py','depot.mjs','run.py','audit.py',
        'tables.py','form.py','identities.py','quote_sensitivity.py','make_case.py','reproduce.py','inspect_pair.py','crosscheck.py',PDF,'Results.md','Pair.md']
    files=[ROOT/name for name in direct]
    for folder in ['native','fork-check','quote-check','evidence','analysis']:
        for p in (ROOT/folder).rglob('*'):
            if not p.is_file() or p.is_symlink() or p.name.startswith('.') or '__pycache__' in p.parts:continue
            if p.name=='lock' or p.suffix in {'.md','.json','.jsonl','.mjs','.py','.csv','.tsv','.tex','.bib'}:files.append(p)
    files.extend(paper_source())
    for f in ('numbers.py','build_tables.py','guide.md','inspect.py','figure.py','README.md'):
        if (PAPER/f).is_file():files.append(PAPER/f)
    for f in ('decision-ledger.md','references.md','analysis_guide.md','write_tables.py','make_report.py'):
        if (ROOT/f).is_file():files.append(ROOT/f)
    return sorted(set(files))
def make_repro(folder):
    prefix='resemblance/'
    if not matches(ROOT.parent/ORIGINAL,'2fee1552204cc3349d5c5641a0ba107c91ac1065e563a74fbba97de09922b86a'):
        raise ValueError('Original package digest changed')
    orig=(ROOT.parent/ORIGINAL).read_bytes()
    with ZipFile(folder/'A-Considerable-Resemblance-revised-reproduction.zip','x') as z:
        digests={}
        def put(name,b,check=True):
            if check:safe(b,name)
            assert name not in digests
            digests[name]=sha(b)
            z.writestr(info(prefix+name),b,compresslevel=7)
        for f in included():
            name=f.relative_to(ROOT).as_posix()
            if name=="analysis/Sources.md":
                s=f.read_text()
                # The project-relative links point inside the intact older archive.
                s=s.replace('../../draft/A-Considerable-Resemblance.pdf','../previous/'+ORIGINAL)
                s=s.replace('../../research/Evidence.md','../previous/'+ORIGINAL)
                b=s.encode()
            else:b=f.read_bytes()
            put(name,b,f.suffix!='.pdf')
        put('previous/'+ORIGINAL,orig,False)
        put('HANDOFF.md', ("# Offline replication\n\nThis public-facing note replaces local installation paths and operational details. "
           "Use Python 3.11 from this directory and run " + chr(96)+"python3.11 -B reproduce.py"+chr(96)+". "
           "The source experiments used a locally configured evaluation depot with its own credentials. "
           "No credentials or private researcher conversations are supplied. The optional Pi SDK replay uses "
           "version 1.4.0 and Node 22.23.1. The receipt-only audit uses the Python standard library. "
           "The earlier research packet is preserved byte for byte in the previous directory.\n").encode())
        z.writestr(info(prefix+'SHA256SUMS.txt'),manifest(digests))
    print(len(digests),'reproduction files')
def assemble():
    assert Path.cwd().joinpath('evidence/frozen.json').is_file()
    with tempfile.TemporaryDirectory(prefix='dist-proof-') as td:
        stage=Path(td)
        make_source(stage);make_repro(stage)
        entries={f.name:sha(f.read_bytes()) for f in stage.iterdir()}
        entries['../'+PDF]=sha((ROOT/PDF).read_bytes())
        for n in entries:
            if n.endswith('.zip'):
                with ZipFile(stage/n) as z:assert z.testzip() is None
        OUT.mkdir(exist_ok=True)
        for n in entries:
            if n.endswith('.zip'):
                if (OUT/n).exists() and not matches(OUT/n,entries[n]):raise ValueError("Existing release differs "+n)
                if not (OUT/n).exists():(OUT/n).write_bytes((stage/n).read_bytes())
        digest_file=OUT/'release.sha256'
        if digest_file.is_file():assert digest_file.read_bytes()==manifest(entries)
        else:digest_file.write_bytes(manifest(entries))
        print('Local releases and digests written')
if __name__=="__main__":assemble()
