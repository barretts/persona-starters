# Historical archival source listing. See the repository root for the public checks.
if __name__ == "__main__":
    raise SystemExit("Historical source only. Run the offline recount at the archive root.")

from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pathlib import Path
import sys, re
work=Path(__file__).parent
for name,file in [('Serif','Georgia'),('Italic','Georgia Italic'),('Bold','Georgia Bold'),('Sans','Arial'),('Strong','Arial Bold')]:
 pdfmetrics.registerFont(TTFont(name,'fonts/'+file+'.ttf'))
pdfmetrics.registerFontFamily('Serif',normal='Serif',bold='Bold',italic='Italic')
W,H=612,792
L,R=44,568
ink='#132F3B'; textcol='#22383F'; accent='#006859'; slate='#455E65'; line='#B4C9C7'; light='#E9F4F0'
c=Canvas(str(work/'Paper.pdf'),pagesize=(W,H),invariant=True)
c.setTitle('A Considerable Resemblance | One study of Persona Starters')
c.setSubject('A proposed question and a fair comparison. No empirical results.')
c.setAuthor('Working research notes')
def label(x,t,s,font='Strong',size=10,col=ink,align='left'):
 c.setFillColor(HexColor(col));c.setFont(font,size)
 width=pdfmetrics.stringWidth(s,font,size)
 left=x if align=='left' else x-width if align=='right' else x-width/2
 assert left>=L-1 and left+width<=R+1,(left,width,s)
 c.drawString(left,H-t,s)
def rule(t,x=L,r=R,color=line,stroke=.65):
 c.setStrokeColor(HexColor(color));c.setLineWidth(stroke);c.line(x,H-t,r,H-t)
def rect(x,t,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,H-t-h,w,h,stroke=0,fill=1)
def para(t,s,x=L,w=R-L,font='Serif',size=11.2,leading=15.3,col=textcol):
 p=Paragraph(s,ParagraphStyle('p',fontName=font,fontSize=size,leading=leading,textColor=HexColor(col),spaceAfter=0,splitLongWords=False))
 _,h=p.wrap(w,850);p.drawOn(c,x,H-t-h);return t+h
def section(t,num,title):
 label(L,t,num,'Strong',10,accent)
 label(L+24,t,title,'Bold',14.4,ink)
 return t+9
label(L,34,'RESEARCH NOTE     /     PERSONA STARTERS','Strong',8.4,accent)
label(R,34,'19 DECEMBER 2026      •      PROPOSED STUDY','Strong',8.4,slate,'right')
rule(45,color=accent,stroke=1.3)
label(L,84,'A Considerable Resemblance','Serif',32,ink)
label(L,109,'Can a Persona Starter carry a way of working into a new conversation?','Italic',14.9,accent)
y=para(124,'Two people can read the same pair of excellent answers, agree about which is better, and disagree about which feels like picking up where they left off. That disagreement is the starting point for this paper.',size=12.1,leading=16.9)
y=section(y+26,'01','Change one instruction')
y=para(y,'Pair people who have each worked with the same model, separately, on similar projects over several sessions. At the end, have the assistant write two short handoffs from each history. Give both the same space, source material and safeguards.')
y+=12;rule(y);y+=16
label(L,y,'ORDINARY HANDOFF','Strong',9,slate)
label(320,y,'PERSONA STARTER','Strong',9,accent)
z1=para(y+7,'Help the next session resume the work. Include useful decisions, corrections, preferences and open questions.',w=245,size=10.9,leading=14.8)
z2=para(y+7,'Keep that assignment and add one objective. Preserve the way these collaborators worked together. Let the assistant decide how.',x=320,w=248,size=10.9,leading=14.8)
y=max(z1,z2)+11
rule(y)
y=section(y+26,'02','Let two people judge the same replies')
y=para(y,'Use one handoff type at a time. Give fresh sessions the same new problem and facts. Generate one reply per history, with identifying cues removed. Both people judge the same two replies independently, with order randomized and origin hidden. Rotate problems across formats.')
y+=10;rect(L,y,524,37,light);rect(L,y,3,37,accent)
label(L+14,y+23,'Which reply feels more like continuing the collaboration you had?','Italic',13.3,accent)
y+=53
label(L,y,'EXAMPLE    /    A AND B DENOTE SOURCE HISTORIES','Strong',8.1,slate)
for x,s in [(352,'READER A'),(428,'READER B'),(524,'OWN HISTORY')]:label(x,y,s,'Strong',8.1,slate,'center')
y+=7;rule(y)
for s,a,b,r in [('Both choose the same reply','A','A','1 of 2'),('Each chooses their own continuation','A','B','2 of 2'),('Each chooses the other continuation','B','A','0 of 2')]:
 y+=15;label(L,y,s,'Sans',10.6,textcol)
 for x,v in [(352,a),(428,b),(524,r)]:label(x,y,v,'Strong',10.6,accent if x==524 else ink,'center')
 y+=7;rule(y)
y=section(y+27,'03','What would we learn?')
y=para(y,'Across pairs and new problems, does the share choosing their own history exceed both 50% and the rate for ordinary handoffs? A popular reply can win every vote and still score only 50%. If both methods work equally well, an ordinary handoff may suffice.')
y=para(y+9,'Ask separately which collaborator people want to continue with. Include a live return to check effort, missed work and independent judgment. A person can recognize a familiar way of working and still prefer a different one.')
print('body bottom',round(y,1))
rule(726,color=accent,stroke=1)
label(L,744,'SCOPE','Strong',8.3,accent)
label(L+43,744,'One reset. No study results yet. Lasting improvement requires evidence across later returns.','Sans',9.1,slate)
label(L,761,'READ','Strong',8.3,accent)
x=L+43
for s,url in [('Lee et al. (2026)','https://doi.org/10.1145/3805689.3806746'),('Sumida et al. (2026)','https://aclanthology.org/2026.emnlp-main.804/'),('Romanova et al. (2026)','https://arxiv.org/abs/2611.09609v1'),('Wang et al. (2026)','https://arxiv.org/abs/2606.08081v2')]:
 label(x,761,s,'Sans',9.2,accent);w=pdfmetrics.stringWidth(s,'Sans',9.2)
 c.linkURL(url,(x,H-764,x+w,H-750),relative=0,thickness=0);rule(763,x,x+w,line,.4);x+=w+21
c.showPage();c.save()
import pypdfium2 as pdfium
doc=pdfium.PdfDocument(work/'Paper.pdf')
assert len(doc)==1
page=doc[0];page.render(scale=1.35).to_pil().save(work/'check.png')

