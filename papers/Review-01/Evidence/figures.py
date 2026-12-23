"""Build the four vector figures from the derived data with ReportLab 4.4.10."""
from pathlib import Path
import argparse, csv, json, math, statistics
from collections import defaultdict
import reportlab
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("data", type=Path)
p.add_argument("destination", type=Path)
opt=p.parse_args()
data=opt.data
target=opt.destination
target.mkdir(parents=True,exist_ok=True)
F=Path(reportlab.__file__).parent/"fonts"
for alias,file in [("rv","Vera.ttf"),("bv","VeraBd.ttf")]:
    pdfmetrics.registerFont(TTFont(alias,str(F/file)))
models=["sonnet","mini","gemini","terra","haiku"]
names=["Sonnet","Mini","Gemini","Terra","Haiku"]
ink="#172D3C"
sub="#3D5360"
rule="#CBD7DC"
pale="#EDF2F4"
blue="#125F86"
teal="#007569"
rust="#B64A17"
paper="#FFFFFF"
W=462
R=json.loads((data/"results.json").read_text())

def read(f):
    with (data/f).open(encoding="utf-8") as g:
        return list(csv.DictReader(g))

def new(name,h):
    global c,H
    H=h
    c=Canvas(str(target/(name+".pdf")),pagesize=(W,h),invariant=True,pageCompression=1,initialFontName="rv")
    c.setTitle(name.replace("-"," "))
    c.setAuthor("")
    c.setSubject("Model-only measurements")
    c.setLineJoin(1)

def txt(x,y,s,fs=9,col=ink,align="l",bold=False):
    ft="bv" if bold else "rv"
    w=pdfmetrics.stringWidth(str(s),ft,fs)
    x-= w if align=="r" else w/2 if align=="m" else 0
    if x < -.1 or x+w>W+.1 or y>H-1 or y-fs < -1:
        raise ValueError((s,x,y,w,H))
    c.setFont(ft,fs)
    c.setFillColor(HexColor(col))
    c.drawString(x,H-y,str(s))

def line(x,y,u,v,color=rule,size=.6,dash=()):
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(size)
    c.setDash(list(dash))
    c.line(x,H-y,u,H-v)
    c.setDash([])

def disk(x,y,rad,color,fill=True):
    c.setFillColor(HexColor(color if fill else paper))
    c.setStrokeColor(HexColor(color))
    c.setLineWidth(.8)
    c.circle(x,H-y,rad,stroke=1,fill=1)

def diamond(x,y,rad,color):
    a=c.beginPath()
    a.moveTo(x,H-y+rad)
    for xx,yy in [(x+rad,y),(x,y+rad),(x-rad,y)]:
        a.lineTo(xx,H-yy)
    a.close()
    c.setStrokeColor(HexColor(paper))
    c.setLineWidth(.7)
    c.setFillColor(HexColor(color))
    c.drawPath(a,stroke=1,fill=1)

def finish():
    c.showPage()
    c.save()


def length_plot():
    new("paired-length",238)
    inp=read("A-length-pairs.csv")
    grouped=defaultdict(list)
    for v in inp:
        if v["comparison"]=="event":
            grouped[v["reader"],int(v["p"])].append(float(v["change"]))
    left,right=69,389
    scale=lambda v:left+v*(right-left)/750
    txt(1,11,"Model",9,sub,bold=True)
    txt(left,11,"Mean change in words within each project",9,sub,bold=True)
    txt(W-1,11,"Longer",9,sub,"r",True)
    line(0,18,W,18,ink)
    for tick in [0,150,300,450,600,750]:
        x=scale(tick)
        line(x,18,x,193,sub if tick==0 else rule,.65)
        txt(x,205,str(tick) if tick==0 else "+"+str(tick),8,sub,"m")
    for i,m in enumerate(models):
        y=36+35*i
        v=sorted(statistics.mean(grouped[m,p]) for p in range(2,26))
        txt(1,y+3,names[i],9.3,ink,bold=True)
        txt(W-1,y+3,str(R["A"]["lengths"]["event"][m]["up"])+" / 96",9.1,ink,"r")
        if i<4:line(0,y+17,W,y+17,pale,.5)
        # Deterministic vertical spreading. Horizontal positions are exact.
        placed=[]
        for val in v:
            xx=scale(val)
            levels=[0,-4.5,4.5,-9,9,-13.5,13.5]
            def space(d):
                return min([math.hypot(xx-b,y+d-c) for b,c in placed]+[math.hypot(xx-scale(statistics.mean(v)),d)-2.2])
            offset=next((k for k in levels if space(k)>=4.3),max(levels,key=space))
            placed.append((xx,y+offset))
        for x0,y0 in placed:
            disk(x0,y0,1.65,blue,False)
        diamond(scale(statistics.mean(v)),y,4.2,rust)
    disk(4,227,1.8,blue,False)
    txt(12,230,"One project (four paired replies)",8.2,sub)
    diamond(173,227,4.2,rust)
    txt(181,230,"Mean across 24 projects",8.2,sub)
    txt(W-1,230,"After minus before",8.2,ink,"r",True)
    finish()


def position():
    new("first-question",237)
    groups=defaultdict(list)
    for r in read("A-position-curves.csv"):
        groups[r["model"],r["arm"]].append((int(r["word"]),int(r["reached"])/int(r["n"])))
    left,right=57,381
    x=lambda v:left+(right-left)*math.log(1+v)/math.log(601)
    line(2,7,19,7,blue,1.65)
    txt(25,10,"Before",8.7,blue,bold=True)
    line(90,7,107,7,rust,1.65,[4,2])
    txt(113,10,"After",8.7,rust,bold=True)
    txt(W-1,10,"Reached by word 25",8.3,sub,"r",True)
    for i,m in enumerate(models):
        top=20+i*37.5
        pos=lambda y:top+30*(1-y)
        for frac in [0,.5,1]:
            line(left,pos(frac),right,pos(frac),rule if frac!=.5 else pale,.55)
        for tick in [0,5,10,25,50,100,250,600]:
            line(x(tick),top,x(tick),top+30,sub if tick==25 else rule,.65 if tick==25 else .45)
        txt(1,top+18,names[i],9,ink,bold=True)
        txt(53,top+5,"100%",6.8,sub,"r")
        txt(53,top+29,"0",6.8,sub,"r")
        for arm,col,ls in [("pi_before",blue,[]),("pi_next",rust,[4,1.6])]:
            seq=groups[m,arm]
            path=c.beginPath()
            path.moveTo(left,H-pos(0))
            last=0
            for w,frac in seq:
                if frac!=last:
                    path.lineTo(x(w),H-pos(last))
                    path.lineTo(x(w),H-pos(frac))
                    last=frac
            path.lineTo(right,H-pos(last))
            c.setStrokeColor(HexColor(col));c.setDash(ls);c.setLineWidth(1.55)
            c.drawPath(path)
            c.setDash([])
            txt(416 if not ls else 457,top+18, str(R["A"]["arms"][m][arm]["by25"]),9.6,col,"r",True)
        txt(427,top+18,"to",8,sub,"m")
    for tick in [0,5,10,25,50,100,250,600]:
        txt(x(tick),212,str(tick),8.2,ink,"m",tick==25)
    txt(1,232,"Share of all replies with a mark",8.1,sub)
    txt(W-1,232,"Word position (log spacing from 1 + position)",8.1,ink,"r",True)
    finish()

def mix(a,b,t):
    aa,bb=HexColor(a),HexColor(b)
    return Color(*[getattr(aa,v)*(1-t)+getattr(bb,v)*t for v in ('red','green','blue')])

def routes():
    new("handoff-grid",302)
    rows={(r["arm"],r["writer"],r["reader"]):r for r in read("B-routes.csv") if r["stage"]=="pre"}
    for arm,name,y0 in [("participant","In role",0),("observer","Observer",145)]:
        txt(0,11+y0,name,9.8,ink,bold=True)
        for col,label in enumerate(("Question first","Matches assignment")):
            x=61+col*206
            txt(x+94,11+y0,label,9.8,ink,"m",True)
            for j,n in enumerate(names):txt(x+j*38+18.6,26+y0,n,8,sub,"m")
        txt(1,26+y0,"Writer",8,sub,bold=True)
        for i,w in enumerate(models):
            y=31+y0+i*20
            txt(1,y+12.5,names[i],8.8,ink,bold=True)
            for j,m in enumerate(models):
                r=rows[arm,w,m]
                assert int(r["n"])==96
                for col,field in enumerate(("q","correct")):
                    v=int(r[field])
                    x=61+col*206+j*38
                    if col==0:
                        t=min(1,v/64)
                        fill=mix("#EFF4F5","#065D74",t)
                    else:
                        t=abs(v-48)/48
                        fill=mix("#EEF3F4",blue if v>48 else rust,t)
                    c.setFillColor(fill);c.rect(x,H-y-18.7,36.5,18.7,fill=1,stroke=0)
                    txt(x+18.25,y+12.4,v,9,paper if t>.55 else ink,"m",t>.49)
        if y0==0:line(0,136,W,136,rule,.65)
    txt(0,291,"Columns give the reader. Each cell counts 96 replies.",8.1,sub)
    txt(W,291,"A constant choice matches 48.",8.1,ink,"r",True)
    finish()


def quotation():
    new("quotation-changes",232)
    l,r=75,333
    x=lambda v:l+(v+32)/112*(r-l)
    fields=[("outerO-outerP","q",blue,"circle"),("insideO-insideP","q",rust,"square"),
            ("outerO-outerP","correct",teal,"dia")]
    def marker(x0,y,col,shape):
        if shape=="circle":disk(x0,y,2.3,col)
        elif shape=="square":
            c.setStrokeColor(HexColor(col));c.setLineWidth(1.05)
            c.setFillColor(HexColor(paper));c.rect(x0-2.2,H-y-2.2,4.4,4.4,stroke=1,fill=1)
        else:diamond(x0,y,3.6,col)
    for j,(label,x0) in enumerate([("Surroundings, asks first",4),("Quote, asks first",161),
                                   ("Surroundings, matches assignment",275)]):
        col,shape=fields[j][2:]
        marker(x0,8,col,shape)
        txt(x0+7,11,label,8.2,ink)
    for v in (-20,0,20,40,60,80):
        line(x(v),24,x(v),202,sub if v==0 else rule,1 if v==0 else .55)
        txt(x(v),215,("+" if v>0 else "")+str(v),8,sub,"m")
    for j,(text,x0) in enumerate([("Outer",362),("Inner",401),("Match",445)]):
        txt(x0,24,text,8.2,fields[j][2],"m",True)
    for i,m in enumerate(models):
        y=42+i*35
        txt(0,y+3,names[i],9,ink,bold=True)
        if i<4:line(0,y+17.5,W,y+17.5,pale,.6)
        for j,(contrast,field,col,shape) in enumerate(fields):
            s=R["quote"]["by_reader"][m]["contrasts"][contrast]["delivered"][field]
            yy=y+(j-1)*8
            line(x(s["lo"]),yy,x(s["hi"]),yy,col,1.05)
            for side in ("lo","hi"):line(x(s[side]),yy-1.6,x(s[side]),yy+1.6,col,.75)
            marker(x(s["pp"]),yy,col,shape)
            txt([362,401,445][j],y+3,f"{s['pp']:+.1f}" if s["pp"] else "0.0",8.2,col,"m",True)
    txt(0,230,"Observer minus in-role text, percentage points",8.3,ink,bold=True)
    txt(W,230,"95% whole-project intervals",8.3,sub,"r")
    finish()

length_plot()
position()
routes()
quotation()

