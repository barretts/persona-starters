"""Vector figure for the paper. Optional dependency ReportLab 4.4.10."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from pathlib import Path
import csv,io,sys

P=Path(__file__).resolve().parent
A=P.parent/'analysis'
def counts(panel,cell):
    data=list(csv.DictReader((A/panel/'form.csv').open()))
    row,=[x for x in data if x['cell']==cell+'/direct' and x['writer']==x['reader']=='sonnet']
    assert int(row['n'])==96 and int(row['technical_stops'])==0
    return [int(row[k]) for k in ['questions','any_question','correct']]

def draw():
    buffer=io.BytesIO()
    c=canvas.Canvas(buffer,pagesize=(524,193),invariant=True,pageCompression=1)
    c.setTitle('When the question appears | Direct Sonnet replies')
    c.setAuthor('A Considerable Resemblance')
    ink='#173447';line='#CCDADB';before='#00665D';after='#AB4E29';muted='#455E69'
    def txt(x,y,t,size=10,bold=False,color=ink,align='left'):
        c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
        c.setFillColor(HexColor(color))
        {'left':c.drawString,'right':c.drawRightString,'center':c.drawCentredString}[align](x,y,str(t))
    def rule(x,y,w=0,h=0,t=.55):
        c.setStrokeColor(HexColor(line));c.setLineWidth(t);c.line(x,y,x+w,y+h)
    def rect(x,y,w,h,color):
        c.setFillColor(HexColor(color));c.rect(x,y,w,h,stroke=0,fill=1)
    txt(0,177,'Direct Sonnet replies',12,True)
    for x,lab,col in [(322,'Before',before),(407,'After',after)]:
        rect(x,178,17,6,col);txt(x+22,177,lab,10,True,col)
    rule(0,168,524)
    for i,(lab,sub) in enumerate([('Question first','First terminal group'),('Any question mark','Anywhere in the reply'),('Assigned opening','Matched the history')]):
        y=120-i*41
        txt(0,y,lab,10.5,True)
        txt(0,y-12,sub,9.4,False,muted)
    for x,title,panel,start,end in [(132,'Controlled replacement','main','pre','post'),
                                    (345,'Pi compaction','pi-main','before','next')]:
        txt(x,152,title,11,True)
        width=152
        for n in [0,48,96]:
            xx=x+width*n/96
            rule(xx,22,0,115)
            txt(xx,8,n,9,False,muted,'center')
        left=counts(panel,start);right=counts(panel,end)
        for k in range(3):
            for j,arr,col in [(0,left,before),(1,right,after)]:
                y=122-k*41-j*12;value=arr[k];w=width*value/96
                if w>0:rect(x,y,w,8,col)
                txt(x+w+4,y+.2,value,10,True,col)
    c.showPage();c.save()
    return buffer.getvalue()

if __name__=='__main__':
    b=draw();dst=P/'patterns.pdf'
    if dst.exists():
        if b!=dst.read_bytes():raise ValueError("Figure differs. Check ReportLab version and inputs.")
    elif '--save' in sys.argv:dst.write_bytes(b)
    else:raise FileNotFoundError(dst)
    print("Figure verified using all 384 direct Sonnet slots shown.")
