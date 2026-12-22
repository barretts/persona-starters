"""Inspect a clean build against the untitled-by-author review snapshot.
Optional dependencies pypdf, pypdfium2, pdfplumber and Pillow.
"""
from pathlib import Path
import hashlib,sys,json,re,csv,unicodedata
from pypdf import PdfReader
import pypdfium2 as px
import pdfplumber

R=Path(__file__).resolve().parents[1]
def require(x,label):
    if not x:raise ValueError(label)
def normal(t):return ' '.join(unicodedata.normalize('NFKC',t).split())
def sha(data):return hashlib.sha256(data).hexdigest()
def inspect(build,report=None,grid=None):
    proof=R/'A-Considerable-Resemblance-review.pdf'
    reader=PdfReader(proof)
    rendered=PdfReader(build)
    text=[normal(p.extract_text()) for p in reader.pages]
    require(len(text)==18 and text==[normal(p.extract_text())for p in rendered.pages],'page text')
    require(not any('??' in t or '\ufffd' in t for t in text),'unresolved reference or glyph')
    require('A project can be finished, with nothing left to hand off' in text[0],'opening')
    require(reader.metadata.title==(R/'review/title.txt').read_text().strip(),'metadata')
    require(not reader.metadata.author,'unconfirmed author')
    require(all(k in ' '.join(text) for k in ['65.76','89.1%','20,780','20,742','47.28','63.04',
         '20,780','171/192','Use of generative AI','All 192 replies contained a question mark']), 'paper checks')
    require('89.1%' in text[8] and 'inconclusive' in text[8], 'gate')
    cap=[(kind,int(j),i) for i,t in enumerate(text,1)
        for kind,j in re.findall(r'\b(Table|Figure) (\d+):',t)]
    require([n for t,n,i in cap if t=='Table']==list(range(1,11)),'tables')
    require([(n,i) for t,n,i in cap if t=='Figure']==[(1,4),(2,7),(3,8)],'figures')
    with pdfplumber.open(proof) as pdf:
        coords=[t for page in pdf.pages for t in page.extract_words()]
    margins=[min(x['x0']for x in coords),min(x['top']for x in coords),
             max(x['x1']for x in coords),max(x['bottom']for x in coords)]
    require(margins[0]>38 and margins[1]>25 and margins[2]<575 and margins[3]<775,'page bounds')
    urls=set();fonts=set();dest=set()
    def resources(x):
        r=x.get_object()
        for z in r.get('/Font',{}).values():
            f=z.get_object();fd=f.get('/FontDescriptor')
            require(fd and any(k.startswith('/FontFile') for k in fd.get_object()),'unembedded font')
            fonts.add(str(f['/BaseFont']).split('+')[-1])
        for z in r.get('/XObject',{}).values():
            x=z.get_object()
            if x.get('/Resources'):resources(x['/Resources'])
    for pdf_input in [proof,*sorted((R/'upload-source').glob('fig*.pdf'))]:
        doc=PdfReader(pdf_input)
        root=doc.root_object
        require(not doc.is_encrypted and '/AcroForm' not in root,'encrypted or form PDF')
        ns=root.get('/Names')
        if ns:require(set(ns.get_object())<=set(['/Dests']),'embedded file or script')
        if root.get('/OpenAction'):
            require(root['/OpenAction']['/S']=='/GoTo','non-local action')
        for pg in doc.pages:
            require('/AA'not in pg,'additional page action')
            resources(pg['/Resources'])
            for ann in pg.get('/Annots',[]):
                link=ann.get_object()
                require(link.get('/Subtype')=='/Link' and '/AA' not in link,'unexpected annotation')
                act=link.get('/A',{})
                require(act.get('/S') in ('/GoTo','/URI'),'unexpected link operation')
                if act.get('/URI'):urls.add(act['/URI'])
                if act.get('/D') and isinstance(act['/D'],str):
                    require(act['/D'] in doc.named_destinations,'unresolved destination')
                    dest.add(act['/D'])
        require(not doc.metadata.author,'author metadata')
    require(len([x for x in dest if x.startswith('cite.')])==10,'citation targets')
    require(urls=={x['url']for x in csv.DictReader((R/'review/link-check.csv').open())},'PDF external links')
    inputs=px.PdfDocument(str(proof)),px.PdfDocument(str(build))
    if grid:
        from PIL import Image
        mosaic=Image.new("RGB",(6*200,3*256),'#cad6d7')
    hashes=[]
    for i in range(18):
        a,b=[d[i].render(scale=2).to_pil().convert('RGB') for d in inputs]
        require(a.size==b.size==(1224,1584) and a.tobytes()==b.tobytes(),'rendered page '+str(i+1))
        hashes.append(sha(a.tobytes()))
        if grid:mosaic.paste(a.resize((194,251),Image.Resampling.LANCZOS),((i%6)*200,(i//6)*256))
    if grid:mosaic.save(grid)
    result=dict(pages=18,text_identical=True,render_identical_144dpi=True,
        pdf_bytes_identical=proof.read_bytes()==build.read_bytes(),review_pdf_sha256=sha(proof.read_bytes()),
        page_sha256_at_144dpi=hashes,table_count=10,figure_count=3,external_links=len(urls),citation_targets=10,
        content_bounds_points=[round(b,2)for b in margins],embedded_fonts=sorted(fonts))
    if report:Path(report).write_text(json.dumps(result,indent=2)+'\n')
    print('18 matching text and rendered pages,',len(fonts),'embedded fonts,',len(urls),
          'checked external links and 10 internal citation targets.')
    return result
if __name__=='__main__':
    if len(sys.argv)<2:raise SystemExit("Give the path of the PDF built from the four upload files.")
    inspect(Path(sys.argv[1]),*sys.argv[2:])
