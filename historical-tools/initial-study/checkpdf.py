# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from pathlib import Path
import pypdfium2 as pdfium
from PIL import Image,ImageDraw
from pypdf import PdfReader
import pdfplumber,re,math
d=pdfium.PdfDocument("main.pdf")
r=PdfReader("main.pdf")
print('pages',len(r.pages),'figures',sum('Figure ' in p.extract_text() for p in r.pages),'tables',sum(len(re.findall(r'Table \d+:',p.extract_text())) for p in r.pages))
for k in range(0,len(d),8):
    img=Image.new('RGB',(4*255,2*345),'#BCC3C3')
    for i in range(k,min(len(d),k+8)):
        p=d[i];q=p.render(scale=.40).to_pil()
        img.paste(q,(((i-k)%4)*255+5,((i-k)//4)*345+9))
        p.render(scale=1.14).to_pil().save("page-%02d.png"%(i+1))
    img.save('proof-'+str(k//8)+'.png')
with pdfplumber.open("main.pdf") as a:
    bad=[]
    for i,p in enumerate(a.pages,1):
        for w in p.extract_words():
            if w['x0']<65 or w['x1']>547 or w['bottom']>766 or w['top']<32:bad.append((i,w['text'][:30]))
print('outside edges',bad[:8])
s='\n\n'.join(p.extract_text() for p in r.pages)
print('question markers',s.count('??'),'pending',s.lower().count('pending'),'test IDs',s.count('465'))
Path('content.txt').write_text(s)
