import json
from pathlib import Path
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.utils import simpleSplit, ImageReader
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium
from tempfile import gettempdir

groups={g['key']:g['items'] for g in json.loads(Path('catalog.json').read_text(encoding='utf-8-sig'))}
s=groups['sandes']; a=groups['aperitivos']; b=groups['bebidas']; cocktails=groups['cocktails']
def pick(items,*indices): return [items[i] for i in indices]
pages=[
('Da nossa cozinha', [s[13],s[16],s[17],a[13]], 'photo', []),
('Torradas e tostas',s[:4]+[s[19]],'list',[s[19]]),
('Baguetes e wraps',s[4:10],'list',[s[9]]),
('Pregos e hambúrgueres',s[10:16]+[s[18]],'list',[s[11],s[13],s[15]]),
('Petiscos',pick(a,0,3,4,7,14,15,16,17,18),'list',pick(a,0,3,14,15,16,17)),
('Kebabs',pick(a,1,2,11,12),'list',pick(a,1,11)),
('Cachorros e panados',pick(a,8,9,10,5,6),'list',[a[9]]),
('Milk shakes',groups['milk-shake'],'photo',[]),
('Cafetaria',b[:11],'list',[]),
('Águas e refrescos',groups['aguas']+b[11:],'list',[]),
('Cervejas',groups['cervejas'],'list',[]),
('Cocktails',cocktails,'list',pick(cocktails,5,2,4,6)),
('Gin e whisky',groups['gin']+groups['whisky'],'list',[groups['gin'][0]]),
('Espirituosas',groups['espirituosas'],'list',[])]
for font,file in [('Bold','arialbd'),('Body','arial'),('Black','ariblk'),('Italic','georgiai')]:
    pdfmetrics.registerFont(TTFont(font,'C:/Windows/Fonts/'+file+'.ttf'))
W,H=200*mm/1.13,250*mm/1.13
out='Brazillian Coffee - Ementa 20x25 cm.pdf'
c=Canvas(out,pagesize=(200*mm,250*mm));c.setTitle('Brazillian Coffee | Ementa 20 × 25 cm')
green='#173c2d';cream='#fff4df';orange='#f15b2a';gold='#edc477'
def rect(x,y,w,h,color):
    c.setFillColor(HexColor(color));c.rect(x,y,w,h,stroke=0,fill=1)
def txt(x,y,text,font,size,color=green):
    c.setFillColor(HexColor(color));c.setFont(font,size);c.drawString(x,y,text)
def art(item,x,y,w,h):
    c.drawImage(ImageReader(Image.open(item['image']).convert('RGBA')),x,y,w,h,preserveAspectRatio=True,mask='auto')
def cover(front):
    c.scale(1.13,1.13)
    rect(0,0,W,H,green);rect(0,0,6,H,orange)
    size=290 if front else 160
    c.drawImage('branding/logo.png',(W-size)/2,(H-size*2/3)/2,size,size*2/3,preserveAspectRatio=True,mask='auto')
    c.showPage()
cover(True)
for n,(title,items,layout,pics) in enumerate(pages,2):
    c.scale(1.13,1.13)
    left=30 if n%2 else 20;right=W-(20 if n%2 else 30)
    width=right-left
    rect(0,0,W,H,cream);rect(0,H-92,W,92,green)
    txt(left,H-28,'BRAZILLIAN COFFEE','Black',11,cream)
    txt(left,H-69,title,'Italic',min(31, width/pdfmetrics.stringWidth(title,'Italic',1)),gold)
    y=H-108
    if pics:
        cols=4 if len(pics)==4 else min(3,len(pics));rows=(len(pics)+cols-1)//cols
        cell=min(100,(112 if title=='Petiscos' else 155)/rows);cw=width/cols
        for k,it in enumerate(pics):
            x=left+(k%cols)*cw;top=y-(k//cols)*(cell+14)
            art(it,x,top-cell,cw-3,cell)
            cap=it['name'].replace('Hambúrguer a ','').replace('Batata c/Queijo Cheddar e Bacon','Cheddar e bacon')
            size=min(8,(cw-4)/pdfmetrics.stringWidth(cap,'Bold',1))
            txt(x,top-cell-8,cap,'Bold',size)
        y-=rows*(cell+14)+12
    if layout=='photo':
        for it in items:
            art(it,left,y-94,90,90);x=left+99;ty=y-18
            for line in simpleSplit(it['name'],'Bold',13,width-99):
                txt(x,ty,line,'Bold',13);ty-=16
            if title!='Milk shakes':
                for line in simpleSplit(it.get('description',''),'Body',10,width-99):
                    txt(x,ty,line,'Body',10);ty-=13
            txt(x,ty-4,it['price']+' €','Bold',13);y-=106
            rect(left,y+4,width,.5,gold)
        if title=='Milk shakes':txt(left,y-15,'Extras (+1,50 €): Kinder Bueno, M&M, Kit Kat','Body',10)
    else:
        for it in items:
            y-=13
            txt(right-pdfmetrics.stringWidth(it['price']+' €','Bold',11),y,it['price']+' €','Bold',11)
            for line in simpleSplit(it['name'],'Bold',11,width-46):
                txt(left,y,line,'Bold',11);y-=14
            for line in simpleSplit(it.get('description',''),'Body',10,width-8):
                txt(left,y,line,'Body',10);y-=12
            y-=5;rect(left,y+2,width,.45,gold)
    assert y>29,(title,y)
    txt(left,16,'Brazillian Coffee','Bold',8);txt(right-26,16,f'{n} / 16','Body',8)
    c.showPage()
cover(False);c.save()
reader=PdfReader(out);assert len(reader.pages)==16
full=' '.join(p.extract_text() for p in reader.pages)
assert full.count('€')==sum(map(len,groups.values()))+2
assert 'Sangria de maracujá 1 L' in full
doc=pdfium.PdfDocument(out);sheet=Image.new('RGB',(936,4*367),'white')
for i,page in enumerate(doc):sheet.paste(page.render(scale=.65).to_pil().convert('RGB').resize((234,367)),(i%4*234,i//4*367))
sheet.save(Path(gettempdir())/'bc-pocket-proof.jpg')


