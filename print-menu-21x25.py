import json, math
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit,ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
import pypdfium2 as pdfium
from pypdf import PdfReader
from tempfile import gettempdir
g={v['key']:v['items'] for v in json.loads(Path('catalog.json').read_text(encoding='utf-8-sig'))}
for font,file in [('Black','ariblk'),('Body','arial'),('Bold','arialbd'),('Italic','georgiai')]:
    pdfmetrics.registerFont(TTFont(font,'C:/Windows/Fonts/'+file+'.ttf'))
green='#173c2d'; cream='#fff4df'; orange='#f15b2a'; gold='#edc477'
W,H=A4
from reportlab.lib.units import mm
out='Brazillian Coffee - Ementa 21x25 cm.pdf'
scale=250*mm/H
extra=(210*mm/scale-W)/2
class Book(Canvas):
    def begin(self):
        self.scale(scale,scale)
        self.translate(extra,0)
    def showPage(self):
        super().showPage()
        self.begin()
c=Book(out,pagesize=(210*mm,250*mm))
c.setTitle('Brazillian Coffee | Ementa 21 x 25 cm')
c.begin()
def fill(color): c.setFillColor(HexColor(color))
def rect(x,y,w,h,color):
    if x==0 and w==W: x,w=-extra,W+2*extra
    fill(color);c.rect(x,y,w,h,stroke=0,fill=1)
def line(x,y,x2,y2,color=green):
    c.setStrokeColor(HexColor(color));c.setLineWidth(.55);c.line(x,y,x2,y2)
def label(x,y,s,font,size,color=green):
    fill(color);c.setFont(font,size);c.drawString(x,y,s)
def photo(item,x,y,w,h):
    im=Image.open(item['image']).convert('RGBA')
    c.drawImage(ImageReader(im),x,y,w,h,preserveAspectRatio=True,anchor='c',mask='auto')
def page(num,first,last,theme=green):
    rect(0,0,W,H,cream);rect(0,H-200,W,200,theme)
    fg=cream if theme==green else green
    binding(gold)
    label(32,H-35,'BRAZILLIAN COFFEE','Black',14,fg)
    label(W-81,H-34,'EMENTA','Bold',10,fg)
    line(32,H-48,W-32,H-48,fg)
    label(29,H-114,first,'Black',49,fg)
    label(31,H-171,last,'Italic',48,gold if theme==green else green)
    line(32,38,W-32,38)
    label(32,23,'Brazillian Coffee','Bold',9)
    label(W-75,23,f'{num+2:02d} / 08','Bold',9)
def group(x,y,title,items):
    label(x,y,title,'Black',15);y-=10;line(x,y,x+247,y,orange);y-=18
    for item in items:
        lines=simpleSplit(item['name'],'Bold',10,202)
        fill(green);c.setFont('Bold',10);c.drawRightString(x+247,y,item['price']+' €')
        for s in lines: label(x,y,s,'Bold',10);y-=12
        if item.get('description'):
            for s in simpleSplit(item['description'],'Body',9,241): label(x,y,s,'Body',9);y-=11
        y-=6
    return y-9
def groups(cols,y):
    for x,col in zip([32,316],cols):
        end=y
        for title,items in col:end=group(x,end,title,items)
        assert end>37,(title,end)
def gallery(picks,names):
    width=(W-64)/len(picks)
    for i,(item,name) in enumerate(zip(picks,names)):
        x=32+i*width
        photo(item,x+2,H-334,width-4,124)
        fill(green);c.setFont('Bold',8);c.drawCentredString(x+width/2,H-346,name)
    line(32,H-358,W-32,H-358)
def binding(color):
    edge=-extra if c.getPageNumber()%2 else W+extra-9
    rect(edge,0,9,H,color)
    c.saveState();c.setDash(2,4);line(edge+(14 if c.getPageNumber()%2 else -5),12,edge+(14 if c.getPageNumber()%2 else -5),H-12,gold);c.restoreState()
logo=ImageReader("branding/logo.png")
rect(0,0,W,H,green);binding(orange)
c.drawImage(logo,69,H-448,W-138,320,preserveAspectRatio=True,anchor="c",mask="auto")
line(75,H-490,W-75,H-490,gold)
fill(cream);c.setFont("Italic",69);c.drawCentredString(W/2,H-595,"Ementa")
line(75,H-635,W-75,H-635,gold);c.showPage()
page(0,"Da nossa","cozinha.",orange)
for i,item in enumerate([g['sandes'][13],g['sandes'][16],g['sandes'][17],g['aperitivos'][13]]):
    y=H-337-i*142
    photo(item,31,y-1,182,125)
    label(224,y+90,item["name"],"Black",16)
    text_y=y+65
    for part in simpleSplit(item["description"],"Body",12,295):
        label(224,text_y,part,"Body",12);text_y-=17
    label(224,text_y-12,item["price"]+" €","Bold",17)
    line(32,y-17,W-32,y-17,gold)
c.showPage()
s=g['sandes'];a=g['aperitivos']
page(1,'Da chapa','e do pão.')
gallery([s[i] for i in [9,11,13,15]],['Wrap de frango','Prego no pão','Brazillian Duplo','Hambúrguer de frango'])
groups([[('Torradas e tostas',s[:4]+[s[19]]),('Baguetes',s[4:9])],[('Wraps e pregos',s[9:12]),('Hambúrgueres',s[12:16]+[s[18]])]],H-387)
for i,(item,caption) in enumerate([(s[12],'Hambúrguer Normal'),(s[18],'Hambúrguer Especial'),(s[19],'Tosta rústica')]):
    x=32+i*178;photo(item,x,65,161,99)
    fill(green);c.setFont('Bold',9);c.drawCentredString(x+80,52,caption)
c.showPage()
page(2,'Kebabs','e petiscos.',orange)
gallery([a[i] for i in [0,1,3,9,11]],['Camarão EBY FRY','Kebab','Cheddar e bacon','Cachorro a Brazillian','Kebab a Brazillian'])
groups([[('Petiscos e batatas',[a[i] for i in [0,3,4,7]] + [item for item in a[14:] if not item.get('image')]),('Panados',a[5:7])],[('Kebabs',[a[i] for i in [1,2,11,12]]),('Cachorros',a[8:11])]],H-387);c.showPage()
page(3,'Os nossos','petiscos.')
for row,(title,items,base) in enumerate([('Petiscos',[item for item in a[14:] if item.get('image')],325)]):
    width=(W-64)/len(items)
    label(32,base+178,title,'Black',18)
    line(32,base+165,W-32,base+165,orange)
    for i,item in enumerate(items):
        x=32+i*width;photo(item,x+3,base+20,width-6,139)
        y=base+1
        for part in simpleSplit(item['name'].replace('Milk Shake de ',''),'Bold',11,width-8):
            label(x,y,part,'Bold',11);y-=14
        label(x,y,item['price']+' €','Black',12);y-=15
        if row==0:
            for part in simpleSplit(item.get('description',''),'Body',9,width-8):
                label(x,y,part,'Body',9);y-=11
    if row==1:label(32,base-62,'Extras (+1,50 €): Kinder Bueno, M&M, Kit Kat','Body',11)
c.showPage()
drinks=g['cocktails']
page(4,'Drinks','e cocktails.',orange)
gallery([drinks[i] for i in [2,4,6,5]],['Caipirinha','Caipi Black','Aperol','Sangria de maracujá'])
groups([[('Cocktails',drinks[:3])],[('Cocktails',drinks[3:5]+drinks[6:]+drinks[5:6])]],H-387)
c.showPage()
page(5,'Milk','shakes.')
for row,(title,items,base) in enumerate([('Sabores',g['milk-shake'],325)],1):
    width=(W-64)/len(items)
    label(32,base+178,title,'Black',18)
    line(32,base+165,W-32,base+165,orange)
    for i,item in enumerate(items):
        x=32+i*width;photo(item,x+3,base+20,width-6,139)
        y=base+1
        for part in simpleSplit(item['name'].replace('Milk Shake de ',''),'Bold',11,width-8):
            label(x,y,part,'Bold',11);y-=14
        label(x,y,item['price']+' €','Black',12);y-=15
        if row==0:
            for part in simpleSplit(item.get('description',''),'Body',9,width-8):
                label(x,y,part,'Body',9);y-=11
    if row==1:label(32,base-62,'Extras (+1,50 €): Kinder Bueno, M&M, Kit Kat','Body',11)
c.showPage()
rect(0,0,W,H,green);binding(orange)
c.drawImage(logo,W/2-104,H/2-69,208,138,preserveAspectRatio=True,mask="auto")
Canvas.showPage(c);c.save()
reader=PdfReader(out);assert len(reader.pages)==8
assert sum(p.extract_text().count('€') for p in reader.pages)==sum(len(g[k]) for k in ['sandes','aperitivos','milk-shake','cocktails'])+2
assert 'Sangria de maracujá 1 L' in reader.pages[5].extract_text() and 'Sangria' not in reader.pages[6].extract_text()
doc=pdfium.PdfDocument(out);sheet=Image.new('RGB',(1000,596),'white')
for i,p in enumerate(doc):sheet.paste(p.render(scale=.55).to_pil().convert('RGB').resize((250,298)),(250*(i%4),298*(i//4)))
sheet.save(Path(gettempdir())/'bc-21x25-proof.png')

