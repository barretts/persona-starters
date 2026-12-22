"""Regenerate the three vector figures from the verified derived tables.
Python with ReportLab 4.4.10. The compiled PDF figures are already in tex/.
"""
from pathlib import Path
import csv,io,math,sys
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase.pdfmetrics import stringWidth, registerFont
from reportlab.pdfbase.ttfonts import TTFont
import reportlab
FONT_PATH=Path(reportlab.__file__).parent/'fonts'
registerFont(TTFont("VeraReg",str(FONT_PATH/"Vera.ttf")))
registerFont(TTFont("VeraBold",str(FONT_PATH/"VeraBd.ttf")))
ROOT=Path(__file__).resolve().parents[1]
A=ROOT/'analysis'
def rows(name):
    with (A/name).open() as f:return list(csv.DictReader(f))
V={r['key']:float(r['raw']) for r in rows('values.csv') if r['raw'].replace('.','',1).lstrip('-').isdigit()}
ink='#153447';sub='#405969';line='#CBD9DE';base='#007365';after='#A7471D';accent='#57468B'
def val(x):
    x=float(x)
    return str(int(x)) if x.is_integer() else f'{x:.1f}'
class Page:
    def __init__(self,w,h,title):
        self.buf=io.BytesIO();self.w=w;self.h=h
        self.c=Canvas(self.buf,pagesize=(w,h),invariant=1,pageCompression=1,initialFontName="VeraReg")
        self.c.setTitle(title);self.c.setAuthor('');self.c.setCreator('ReportLab');self.c.setSubject('Matched model replies')
        self.c.setLineCap(0);self.c.setLineJoin(1)
    def label(self,x,y,t,fs=10,color=ink,style=0,pos='L'):
        font='VeraBold' if style else 'VeraReg'
        c=self.c;c.setFillColor(HexColor(color));c.setFont(font,fs)
        wide=stringWidth(t,font,fs)
        xx=x-wide*{'L':0,'M':.5,'R':1}[pos]
        if xx<-.1 or xx+wide>self.w+.1 or y<1 or y+fs>self.h+.5:raise ValueError('Label overflow '+t)
        c.drawString(xx,y,t)
    def ln(self,x0,y0,x1,y1,color=line,width=.65,dashed=None):
        c=self.c;c.setStrokeColor(HexColor(color));c.setLineWidth(width);c.setDash(dashed or [])
        c.line(x0,y0,x1,y1);c.setDash([])
    def dot(self,x,y,color=base,size=3.4,square=False):
        c=self.c
        c.setFillColor(HexColor(color))
        if square:c.rect(x-size,y-size,2*size,2*size,fill=1,stroke=0)
        else:c.circle(x,y,size,fill=1,stroke=0)
    def pdf(self):
        self.c.showPage();self.c.save()
        return self.buf.getvalue()

def position(handoff=False):
    """Use identical scales and styling for Figures 1 and 3."""
    if handoff:
        p=Page(540,221,"Where the first question mark appeared after the handoff")
        first=rows('quote-first-mark.csv')
        p.label(2,207,'Share reaching a question mark',11.4,ink,1)
        legend=((230,base,'In-role surroundings',[]),(378,after,'Observer surroundings',[5,2]))
        slots=[('in_role','p',base),('observer','o',after)]
        field='surroundings'
        denom=184
    else:
        p=Page(540,221,'When the first question mark appeared')
        first=rows('first-mark.csv')
        p.label(2,207,'Share reaching a question mark',11.4,ink,1)
        legend=((230,base,'Before compaction',[]),(378,after,'After compaction',[5,2]))
        slots=[('before','b',base),('next','a',after)]
        field='phase'
        denom=96
    for xx,color,label,dash in legend:
        p.ln(xx,211,xx+22,211,color,2.35,dash);p.label(xx+27,207,label,10.0,color,1)
    p.ln(1,199,539,199)
    for j,(name,w) in enumerate([('Claude Sonnet 4.6','sonnet'),('GPT-4o mini','mini')]):
        x0=36+271*j;wid=222;lo=47;hi=167
        xx=lambda k:x0+wid*math.log2(k)/8
        yy=lambda pct:lo+pct/100*(hi-lo)
        p.label(x0,180,name,11.7,ink,1)
        for tick in (0,25,50,75,100):
            y=yy(tick)
            p.ln(x0,y,x0+wid,y,sub if tick==0 else line,.56)
            p.label(x0-6,y-3,f'{tick}%',9.1,sub,0,'R')
        for word in (1,2,4,8,16,32,64,128,256):
            x=xx(word)
            p.ln(x,lo-3,x,lo,sub,.6)
            p.label(x,lo-14,str(word),9.4,sub,0,'M')
        markers=[]
        for ix,(st,code,color) in enumerate(slots):
            data=[r for r in first if r['model']==w and r[field]==st and int(r['word'])<=256]
            c=p.c;path=c.beginPath();path.moveTo(x0,lo);level=0
            for k,row in enumerate(data,1):
                assert int(row['word'])==k and int(row['trials'])==denom
                now=100*int(row['reached'])/denom
                if now==level:continue
                path.lineTo(xx(k),yy(level));path.lineTo(xx(k),yy(now));level=now
            assert k==256
            path.lineTo(xx(256),yy(level))
            c.setLineWidth(1.95);c.setStrokeColor(HexColor(color));c.setDash([] if ix==0 else [4,1.7])
            c.drawPath(path,stroke=1,fill=0);c.setDash([])
            word=V[f'handoff.{w}.pooled.{code}.median_position'] if handoff else V[f'pi.{w}.{code}.position']
            markers.append(word)
            p.dot(xx(word),yy(50),color,2.8,ix!=0)
        p.label(x0,10,'Median word position',10,sub)
        p.label(x0+140,10,val(markers[0]),10.7,base,1,'R')
        p.label(x0+151,10,'to',10,sub)
        p.label(x0+173,10,val(markers[1]),10.7,after,1)
    return p.pdf()

def effects():
    p=Page(540,188,'The effect of changing the text around a proposed prompt')
    p.label(2,173,'Part replaced',10.8,ink,1)
    p.label(233,173,'Question openings (point change)',10.4,ink,1,'M')
    p.label(390,173,'Mean',10.6,ink,1,'M')
    p.label(478,173,'Projects (23)',10.6,ink,1,'M')
    p.ln(1,165,539,165)
    left,right=128,354;normalize=lambda z:left+(z+25)*(right-left)/110
    for t in [-25,0,25,50,75]:
        x=normalize(t);p.ln(x,23,x,145,sub if t==0 else line,1 if t==0 else .48,[2,2] if t==0 else None)
        p.label(x,8,str(t)if t<=0 else '+'+str(t),9.5,sub,0,'M')
    for x,l in zip((439,479,519),('Up','Tied','Down')):p.label(x,151,l,9.8,sub,1,'M')
    for w,label,y in [('sonnet','Claude Sonnet 4.6',149),('mini','GPT-4o mini',81)]:
        p.label(2,y,label,10.8,ink,1)
        for kind,text,offset,marker in [('exterior','Surrounding text',19,base),('interior','Quoted prompt',41,accent)]:
            yc=y-offset
            p.label(2,yc-3,text,10.5,ink)
            k='quote.'+w+'.question.'+kind
            m,a,b=[V[k+'.'+t] for t in ('pp','lo','hi')]
            p.ln(normalize(a),yc,normalize(b),yc,marker,1.65)
            for z in (a,b):p.ln(normalize(z),yc-4,normalize(z),yc+4,marker,1)
            p.dot(normalize(m),yc,marker,2.4 if w=='mini' else 3.4,kind=='interior')
            p.label(390,yc-3.3,f'{m:+.2f}',10.7,marker,1,'M')
            nums=[V['quote.'+w+'.'+kind+'.'+t] for t in ('positive','zero','negative')]
            assert sum(nums)==23
            for x,n in zip((439,479,519),nums):p.label(x,yc-3.4,str(int(n)),10.7,ink,0,'M')
    return p.pdf()

for name,draw in [('question-position.pdf',position),('quote-effects.pdf',effects),('handoff-position.pdf',lambda:position(True))]:
    target=ROOT/'tex'/name;obj=draw()
    if '--write' in sys.argv:target.write_bytes(obj)
    if target.read_bytes()!=obj:raise ValueError(f'Figure differs from archived rendering: {name}')
    print('OK',name)
