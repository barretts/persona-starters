"""Print-safe paired cell changes. Requires ReportLab. Input is actual scored rows."""
import csv,sys,itertools
from pathlib import Path
from collections import defaultdict
from statistics import mean
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth
MOVE=['breadth','opening','uncertainty','exposition','editing','initiative']
CUE=['readers','stage','timing','channel']
def paint(v):
    m=min(abs(v)/.25,1)
    base=(244,246,246)
    target=(13,95,90) if v>0 else (155,52,36)
    color='#'+''.join('%02x'%round(a+(b-a)*m) for a,b in zip(base,target))
    return color,'#ffffff' if m>.59 else '#112d37'
def chart(src,target):
    vals=defaultdict(list)
    with open(src) as f:
        for row in csv.DictReader(f):
            vals[row['family'],row['axis'],row['arm']].append(int(float(row['correct'])))
    W,H=524,227
    doc=Canvas(str(target),pagesize=(W,H),invariant=True)
    doc.setTitle('Recovery contrasts by decision and contextual cue')
    doc.setAuthor('A Considerable Resemblance')
    ink='#16354c'
    def label(left,top,t,size=10,col=ink,bold=False,center=False):
        f='Helvetica-Bold' if bold else 'Helvetica'
        w=stringWidth(t,f,size)
        doc.setFillColor(HexColor(col));doc.setFont(f,size)
        x=left-w/2 if center else left
        assert 0<=x and x+w<=W
        doc.drawString(x,H-top,t)
    def box(x,y,w,h,color):
        doc.setFillColor(HexColor(color));doc.rect(x,H-y-h,w,h,fill=1,stroke=0)
    cw=52;ch=23.2
    for j,(arm,title) in enumerate([('starter','Broad minus ordinary'),('conditional','Conditional minus ordinary')]):
        x0=84+j*225
        label(x0+2*cw,16,title,12,bold=True,center=True)
        for k,t in enumerate(['Readers','Stage','Timing','Channel']):label(x0+(k+.5)*cw,37,t,9.6,center=True)
        for i,m in enumerate(MOVE):
            top=44+i*ch
            if not j:label(3,top+14.7,m.capitalize(),10)
            for k,c in enumerate(CUE):
                a=vals[m,c,arm];b=vals[m,c,'ordinary']
                assert len(a)==len(b)==32
                diff=mean(a)-mean(b);bg,fg=paint(diff);x=x0+k*cw
                box(x,top,cw-2,ch-2,bg)
                label(x+.5*cw-1,top+14.4,('%+.1f'%(100*diff)) if diff!=0 else '0',10,fg,bold=True,center=True)
    label(3,202,'Percentage points',9.4,bold=True)
    label(3,218,'Each cell compares 32 decisions per method. Color intensity is capped at 25 points.',9.7)
    for j,v in enumerate([-.25,-.125,0,.125,.25]):
        x=253+j*53;bg,fg=paint(v);box(x,189,51,17,bg)
        label(x+25.5,200.8,('%+g'%(100*v)) if v else '0',9,fg,bold=True,center=True)
    doc.showPage();doc.save()
if __name__=='__main__':
    d=Path(__file__).parent
    chart(d/'evidence/03-main/read/trials.csv',d.parent/'draft/recovery.pdf')
