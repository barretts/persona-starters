# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import csv,json,re,unicodedata,sys,hashlib
from bs4 import BeautifulSoup as BS
from pypdf import PdfReader

here=Path.cwd()
refdir=Path(sys.argv[1])
def get(name):
    return json.loads((refdir/name).read_text())
def html(name):
    return BS((refdir/(name+'.html')).read_bytes(),'html.parser')
def norm(t):
    t=t.replace(r'{\"O}','Ö').replace(r'{\"u}','ü').replace(r'{\i}','ı').replace(r'\i{}','ı').replace(r"{\'a}",'á').replace('ı','i')
    return re.sub('[^a-z0-9]','',unicodedata.normalize('NFD',t.lower()))
def authors(s):
    names=s.split(' and ')
    return [n.split(', ',1)[1]+' '+n.split(', ',1)[0] for n in names]
def parsebib(path):
    records={}
    for chunk in re.split(r'(?=^@)',path.read_text(),flags=re.M):
        if not chunk.strip():continue
        k=chunk.split('{',1)[1].split(',')[0]
        records[k]={m[1]:m[2] for m in re.finditer(r'^  (\w+) = \{(.*)\},?$',chunk,re.M)}
    return records
entries=parsebib(Path('tex/references.bib'))
check={
'chen2026compactbench':('comp','comp','2611.25673v1','Historical note omitted in public copy.'),
'kc2026handoff':('kc','kc','','sections 2.3 and 4.4'),
'wang2026aligned':('wang','wang','2606.08081v2','section 3.4, matched pseudo-dyads'),
'li2026mempabench':('mem','mem','2610.30485v1','abstract and p. 7, preference selection and behavior'),
'venkit2026anchor':('anchor','anchor','2607.28818v1','p. 5, figure 2 and section 3.4'),
'tejwani2020migration':('migrate','migrate','2007.05801v3','section IV, study design and perception measures'),
'prior2026indexing':('prior-corrected','corrected-zen','','sections 3.5, 4.1 and 4.7'),
'kim2025cupid':('cupid','cupid','2508.01674v2','p. 2 and sections 3.1-3.2'),
'sclar2024format':('iclr','sclar-version','2310.11324v2','pp. 3-5, prompt format specification and performance spread'),
'liu2024middle':('liu','liu-ar','2307.03172v3','sections 2-3, multi-document QA and key-value retrieval')}
assert set(entries)==set(check)
rows=[]
source=Path('upload-source/main.tex').read_text()
for key,b in entries.items():
    pdf,meta,aid,where=check[key]
    title=b['title'].strip('{}')
    aut=authors(b['author'])
    url='';extras=[];doi=b.get('doi','')
    if aid:
        t=html(meta)
        tit=t.select_one('meta[name=citation_title]')['content']
        assert norm(tit)==norm(title),(key,tit,title)
        names=[z['content'] for z in t.select('meta[name=citation_author]')]
        names=[n.split(', ',1)[1]+' '+n.split(', ',1)[0] if ', ' in n else n for n in names]
        assert list(map(norm,names))==list(map(norm,aut)),(key,names,aut)
        assert t.select_one('meta[name=citation_arxiv_id]')['content']==aid.split('v')[0]
        assert aid in source
        extras.append('arXiv')
        url='https://arxiv.org/abs/'+aid
    if pdf in ['kc','liu','migrate']:
        cr=get(pdf+'-cr.json')['message']
        assert norm(cr['title'][0])==norm(title) and norm(cr['container-title'][0])==norm(b.get('booktitle',b.get('journal'))),(key,'venue or title')
        assert list(map(norm,aut))==[norm(x['given']+' '+x['family'])for x in cr['author']],(key,'authors')
        assert cr['page'].replace('-','--')==b['pages'] and int(b['year'])==cr['published']['date-parts'][0][0]
        assert cr['DOI'].lower()==doi.lower()
        extras.append('Crossref')
        if pdf in ['kc','liu']:
            assert doi in (refdir/(pdf+'.bib')).read_text()
            extras.append('ACL Anthology')
            url=b['url']
    if pdf=='prior-corrected':
        dc=get('corrected-dc.json')['data']['attributes'];zn=get('corrected-zen.json')
        assert dc['doi']==doi==zn['doi']
        assert norm(dc['titles'][0]['title'])==norm(title)==norm(zn['metadata']['title'])
        assert dc['creators'][0]['name']==b['author'] and str(dc['publicationYear'])==b['year']
        assert 'md5:'+hashlib.md5((refdir/(pdf+'.pdf')).read_bytes()).hexdigest()==zn['files'][0]['checksum']
        extras+=['Zenodo','DataCite'];url='https://example.invalid/reference'
    if pdf=='iclr':
        assert norm(html('iclr').title.text)==norm(title)
        assert 'ICLR 2024' in (refdir/'iclr.txt').read_text().splitlines()[0]
        extras.append('ICLR proceedings')
    if pdf=='cupid':
        assert 'COLM 2025' in (refdir/'cupid.txt').read_text().splitlines()[0]
        extras.append('COLM paper')
    if not doi and pdf!='iclr':assert b['year']==('20'+aid[:2])
    if doi:assert 'https://doi.org/'+doi in source
    assert norm(title) in norm(source.split(r'\begin{thebibliography}')[1]),key
    rows.append(dict(key=key,title=title,authors=' | '.join(t.replace(r'{\"O}','Ö').replace(r'{\"u}','ü').replace(r'\i{}','ı').replace(r"{\'a}",'á')for t in aut),
       year=b['year'],identifier=aid,doi=doi,reference=url,primary_pdf=get('fetched.json').get(pdf+'.pdf',{}).get('url') or 'https://example.invalid/reference'+get('corrected-zen.json')['files'][0]['key']+'?download=1',
       pdf_sha256=hashlib.sha256((refdir/(pdf+'.pdf')).read_bytes()).hexdigest(),pdf_pages=len(PdfReader(refdir/(pdf+'.pdf')).pages),claim_location=where,checked='2026-12-20',metadata=' / '.join(extras)))
actual=set()
for pg in PdfReader('A-Considerable-Resemblance-review.pdf').pages:
    for r in pg.get('/Annots',[]):
        a=r.get_object().get('/A',{})
        if a.get('/URI'):actual.add(a['/URI'])
linkreg=get('pdf-links.json')
assert actual=={v['url']for v in linkreg.values()}
def table(p,z):
    with Path(p).open('w')as fd:
        w=csv.DictWriter(fd,fieldnames=list(z[0]),lineterminator='\n');w.writeheader();w.writerows(z)
table('review/source-records.csv',rows)
table('review/link-check.csv',[dict(url=d['url'],status=d['code'],destination=d['endpoint'],date='2026-12-20')for d in linkreg.values()])
print('Metadata verified for',len(rows),'references. PDF destinations verified for',len(actual),'URLs.')
