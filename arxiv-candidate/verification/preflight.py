"""Offline checks on the four-file upload candidate. Python 3.11, standard library.
Verifies the byline-free review snapshot. Byline edits belong in a separate author copy.
"""
# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import csv,hashlib,json,re,sys
from pathlib import Path
from zipfile import ZipFile
import assemble

R=Path(__file__).resolve().parents[1]
PAPER='A-Considerable-Resemblance'
SOURCE=R/(PAPER+'-arXiv-source.zip')
EXPECTED={'main.tex','fig01-position.pdf','fig02-effects.pdf','fig03-handoff.pdf'}
def must(ok,label):
    if not ok:raise ValueError(label)
def scan(text):
    checks={
        'source inclusion':r'\\(?:input|include|bibliography|includeonly|openin|openout|write18|directlua|immediate|lstinputlisting|verbatiminput)\b',
        'local directory':r'/(?:Users|home|private/tmp|tmp)/[a-zA-Z0-9_.-]+',
        'access token':r'(?i)bearer[ \t]+[A-Za-z0-9_./-]{12,}|-----BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|sk-[A-Za-z0-9_-]{20,}|AKIA[A-Z0-9]{16}|gh[pousr]_[A-Za-z0-9]{22,}',
        'email or account':r'[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}',
        'editorial residue':r'(?i)\b(?:todo|fixme|tbd|redactme|working paper|draft for review)\b|(?:file|ftp)://|\.local\b|localhost'}
    for label,regex in checks.items():must(not re.search(regex,text),label)
def run():
    generated=assemble.build()
    with ZipFile(SOURCE) as archive:
        must(set(archive.namelist())==EXPECTED and len(archive.namelist())==4,'archive members')
        must(archive.testzip() is None,'CRC')
        must(all(re.fullmatch(r'[a-zA-Z0-9_+.,=-]+',k)for k in archive.namelist()),'filename')
        for name in archive.namelist():
            must(archive.read(name)==generated[name]==(R/'upload-source'/name).read_bytes(),name)
        s=archive.read('main.tex').decode('ascii')
    scan(s)
    must(set(re.findall(r'\\includegraphics\[[^]]+\]\{([^}]+)\}',s))==EXPECTED-{'main.tex'},'figure case')
    must(re.findall(r'\\author\{([^}]*)\}',s)==[''],'byline must be left for human review')
    title=re.search(r'\\title\{(.*?)\}',s)[1].replace('~',' ')
    abstract=s.split(r'\begin{abstract}')[1].split(r'\end{abstract}')[0].strip().replace(r'\%','%')
    must(len(abstract)<=1920 and not abstract.lower().startswith('abstract'),'abstract')
    must(title==re.search(r'pdftitle=\{([^}]+)\}',s)[1],'PDF title')
    for key,txt in [('title',title),('abstract',abstract),('comments','18 pages, 3 figures, 10 tables')]:
        must(txt.isascii() and '\\' not in txt and txt==(R/'review'/(key+'.txt')).read_text().strip(),'metadata '+key)
        must(txt in (R/'review/Metadata.md').read_text(),'copy field '+key)
    keys=set(re.findall(r'\\cite[pt]\{([^}]+)\}',s))
    refs=list(csv.DictReader((R/'review/source-records.csv').open()))
    must(len(refs)==10 and set(r['key'] for r in refs)==keys,'citation audit')
    for r in refs:
        if r['identifier']:must('arXiv:'+r['identifier'] in s,'eprint '+r['key'])
        if r['doi']:must('https://doi.org/'+r['doi'] in s,'doi '+r['key'])
    internal=set(re.findall(r'\\label\{([^}]+)\}',s))
    must(internal==set(re.findall(r'\\ref\{([^}]+)\}',s)),'cross-reference targets')
    must((s.count(r'\begin{figure}'),s.count(r'\begin{table}'))==(3,10),'float totals')
    urls={x['url'] for x in csv.DictReader((R/'review/link-check.csv').open())}
    must(set(re.findall(r'\\(?:href|url)\{(https://[^}]+)\}',s))==urls,'external link list')
    print('Source and archive match. Four members, 10 citations, 3 figures, 10 tables,',len(urls),'external destinations.')
    print('Title and abstract match. ASCII counts',len(title),len(abstract),'. The author field remains empty.')
if __name__=='__main__':run()
