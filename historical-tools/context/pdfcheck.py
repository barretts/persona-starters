# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

import pypdf,pdfplumber,pypdfium2 as pp,unicodedata,sys,re
from pathlib import Path
from PIL import Image,ImageDraw
doc=Path(sys.argv[1]);out=Path(sys.argv[2]);paper=pp.PdfDocument(str(doc));r=pypdf.PdfReader(doc)
w=142;h=int(w*792/612+.5);m=Image.new('RGB',(6*(w+4),((len(paper)+5)//6)*(h+4)),'#dce3e5')
xmin=999;xmax=0;ymin=999;ymax=0;small=[];odd=[];captions=[]
with pdfplumber.open(doc) as text:
 for i,p in enumerate(text.pages):
  im=paper[i].render(scale=w/612).to_pil().convert('RGB');m.paste(im,((i%6)*(w+4),(i//6)*(h+4)))
  words=p.extract_words()
  body=[x for x in words if x['top']>=60 and x['bottom']<737]
  xmin=min(xmin,*[x['x0']for x in words]);xmax=max(xmax,*[x['x1']for x in words])
  ymin=min(ymin,*[x['top']for x in words]);ymax=max(ymax,*[x['bottom'] for x in words])
  chars=' '.join(unicodedata.normalize("NFKC",r.pages[i].extract_text()).split())
  if len(chars)<1100:small.append((i+1,len(chars)))
  if '??' in chars or '\ufffd' in chars:odd.append(i+1)
  if i==0:
   assert "A project can be finished, with nothing left to hand off" in chars and '65.8' in chars
  captions.extend((label,j,i+1) for label,j in re.findall(r'(Table|Figure) ([1-9][0-9]?):',chars))
print('Page count',len(paper),'boxes',tuple(round(v,1)for v in[xmin,ymin,xmax,ymax]),'sparse',small,'missing chars',odd)
print('Table counts',sum(c[0]=='Table' for c in captions),'figures',[(c[1],c[2]) for c in captions if c[0]=='Figure'])
assert xmin>35 and xmax<578 and ymin>=34 and ymax<771 and not odd
m.save(out)
