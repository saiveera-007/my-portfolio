import json
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import simpleSplit

site = Path(__file__).resolve().parents[1]
p = json.loads((site/'profile.js').read_text().split(' = ',1)[1].strip().rstrip(';'))
pdf = canvas.Canvas(str(site/'Sai-Veeraballe-Resume.pdf'), pagesize=A4)
pdf.setTitle(p['name'] + ' - Resume')
pdf.setAuthor(p['name'])
w,h = A4
ink, muted, green, pale = map(HexColor, ['#18372d','#53675c','#245841','#dce8d1'])
left,right=48,w-48
def clean(s):
    return s.replace('’',"'").replace('·',' / ')
def text(x,y,s,font='Helvetica',size=10.5,color=ink):
    pdf.setFillColor(color)
    pdf.setFont(font,size)
    pdf.drawString(x,y,clean(s))
def heading(y,label):
    text(left,y,label.upper(),'Helvetica-Bold',10,green)
    pdf.setStrokeColor(pale)
    pdf.line(left,y-7,right,y-7)
def paragraph(s,y,size=10.5):
    for line in simpleSplit(clean(s),'Helvetica',size,right-left):
        text(left,y,line,'Helvetica',size,muted)
        y-=15
    return y
def link(x,y,label,url):
    text(x,y,label,'Helvetica',10,green)
    length=pdf.stringWidth(label,'Helvetica',10)
    pdf.linkURL(url,(x,y-2,x+length,y+10),relative=0,thickness=0)
pdf.setFillColor(pale)
pdf.roundRect(left,h-61,72,19,9,fill=1,stroke=0)
text(left+11,h-55,'RESUME','Helvetica-Bold',9,green)
text(left,h-103,p['name'],'Helvetica-Bold',30)
text(left,h-124,p['title']+' / '+p['location'],'Helvetica',11,muted)
link(left,h-141,p['github'].replace('https://',''),p['github'])
y=h-173
heading(y,'Profile')
y=paragraph(p['summary'],y-25)-19
heading(y,'Education')
y-=25
for item in p['education']:
    text(left,y,item['institution'],'Helvetica-Bold',12)
    y-=15
    text(left,y,item['detail']+' / '+item['location'],'Helvetica',10.5,muted)
    y-=23
y-=5
heading(y,'Projects')
y-=25
for project in p['projects']:
    text(left,y,project['name'],'Helvetica-Bold',12)
    y-=15
    text(left,y,project['type'],'Helvetica',10,green)
    y=paragraph(project['description'],y-17)
    text(left,y, 'Tools: '+project['tools'],'Helvetica',10,muted)
    y-=15
    link(left,y,project['url'].replace('https://',''),project['url'])
    y-=26
heading(y,'Focus areas')
paragraph('  /  '.join(p['skills']),y-25)
pdf.showPage()
pdf.save()
