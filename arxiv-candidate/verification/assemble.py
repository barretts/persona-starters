"""Assemble a four-file, self-contained pdflatex input from the editorial sources.

No web or model access. Run without flags to verify. Use --write on a working
copy before editing the human byline. An existing byline is never overwritten.
"""
from __future__ import annotations
import argparse
import csv
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
TEX=ROOT/'tex'
DIR=ROOT/'upload-source'
FIG={'question-position.pdf':'fig01-position.pdf','quote-effects.pdf':'fig02-effects.pdf',
     'handoff-position.pdf':'fig03-handoff.pdf'}

def require(ok,reason):
    if not ok: raise ValueError(reason)

def build():
    val={x['key']:x['tex'] for x in csv.DictReader((ROOT/'analysis/values.csv').open())}
    body=(TEX/'main.tex').read_text()
    body=body.replace(r'\input{values}','')
    used=set()
    def include(m):
        f=TEX/(m[1]+'.tex')
        require(f.is_file() and f.parent==TEX,'unexpected input')
        used.add(f.name)
        return f.read_text().strip()
    for _ in range(4):
        body,count=re.subn(r'\\(?:input|rows)\{([a-z0-9-]+)\}',include,body)
        if count==0:break
    require(not re.search(r'\\(?:input|rows)\{',body),'unexpanded input')
    def expand(m):
        cmd,key=m[1],m[2]
        if cmd=='obs':return val[key]
        point=val[key+'.pp' if cmd=='statci' else key] if cmd!='ci' else ''
        return '$'+(point+r'\,' if point else '')+'['+val[key+'.lo']+r',\,'+val[key+'.hi']+']$'
    body=re.sub(r'\\(obs|pairedCI|statci|ci)\{([A-Za-z0-9._]+)\}',expand,body)
    bib=(TEX/'main.bbl').read_text()
    bib=bib[:bib.index('\n')+1]+'\n'+bib[bib.index(r'\bibitem'):]
    def doi(m):
        return r'\href{https://doi.org/'+m[1]+'}{doi:'+m[1].replace('_',r'\_')+'}'
    bib=re.sub(r'\\doi\{([^}]+)\}',doi,bib)
    body=body.replace('\\bibliographystyle{plainnat}\n\\bibliography{references}',bib.strip())
    for old,new in FIG.items():
        require(body.count('{'+old+'}')==1,'figure driver '+old)
        body=body.replace('{'+old+'}','{'+new+'}')
    body='\n'.join(x.rstrip() for x in body.splitlines())+'\n'
    body=re.sub('\n\n\n+','\n\n',body)
    require(body.isascii(),'unescaped source character')
    require(body.count(r'\begin{document}')==body.count(r'\end{document}')==1,'entry point')
    require(not re.search(r'\\(?:obs|pairedCI|statci|rows|ci|bibliography|input|include)\{',body),'unexpanded command')
    require(set(re.findall(r'\\cite[tp]\{([^}]+)\}',body))==set(re.findall(r'\\bibitem\[.*?\]\{([a-z0-9]+)\}',body,re.S)),'bibliography coverage')
    labels=re.findall(r'\\label\{([^}]+)\}',body)
    require(len(labels)==len(set(labels)) and set(re.findall(r'\\ref\{([^}]+)\}',body)).issubset(labels),'label coverage')
    require(body.count(r'\author{}')==1,'unconfirmed byline')
    return {'main.tex':body.encode('ascii'),**{new:(TEX/old).read_bytes() for old,new in FIG.items()}}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    files=build()
    if args.write:
        DIR.mkdir(exist_ok=True)
        if (DIR/'main.tex').exists():
            require(r'\author{}' in (DIR/'main.tex').read_text(),'A human byline is already present. Save edits separately.')
        for name,data in files.items():(DIR/name).write_bytes(data)
    for name,data in files.items():
        require((DIR/name).read_bytes()==data,'upload input changed '+name)
    print('Verified four upload inputs. Author field intentionally empty.')
if __name__=='__main__':main()
