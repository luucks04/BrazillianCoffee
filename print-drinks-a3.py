import json
from pathlib import Path
from tempfile import gettempdir
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
import pypdfium2 as pdfium

root = Path(__file__).resolve().parent
groups = {g['key']: g['items'] for g in json.loads((root/'catalog.json').read_text(encoding='utf-8-sig'))}
for family, file in [('Heavy','ariblk'), ('Body','arial'), ('Bold','arialbd'), ('Italic','georgiai')]:
    pdfmetrics.registerFont(TTFont(family, f'C:/Windows/Fonts/{file}.ttf'))
green, cream, orange, gold = map(HexColor, ['#173c2d','#fff4df','#f15b2a','#edc477'])
w,h = landscape(A3)
out = root/'Brazillian Coffee - Carta de bebidas A3.pdf'
c = Canvas(str(out),pagesize=(w,h))
c.setTitle('Brazillian Coffee | Carta de bebidas')
def box(x,y,width,height,color):
    c.setFillColor(color)
    c.rect(x,y,width,height,stroke=0,fill=1)
def title(x,y,value,font,size,color):
    c.setFillColor(color)
    c.setFont(font,size)
    c.drawString(x,y,value)
box(0,0,w,h,cream)
box(0,h-161,w,161,green)
box(0,0,9,h,orange)
c.setDash(2,4)
c.setStrokeColor(gold)
c.line(15,10,15,h-10)
c.setDash()
title(48,h-37,'BRAZILLIAN COFFEE','Heavy',14,cream)
box(48,h-51,w-96,0.7,gold)
title(46,h-126,'Carta de','Heavy',55,cream)
title(304,h-126,'bebidas.','Italic',60,gold)
c.drawImage(str(root/'branding/logo.png'),w-216,h-153,164,94,preserveAspectRatio=True,anchor='c',mask='auto')
drinks=groups['bebidas']
columns=[
    [('Cafetaria',drinks[:11]),('Sumos e refrigerantes',drinks[11:])],
    [('Águas',groups['aguas']),('Cervejas',groups['cervejas'])],
    [('Gin',groups['gin']),('Whisky',groups['whisky']),('Espirituosas',groups['espirituosas'])]
]
gap=40
width=(w-96-2*gap)/3
for index,sections in enumerate(columns):
    x=48+index*(width+gap)
    y=h-207
    for heading,items in sections:
        title(x,y,heading,'Heavy',20,green)
        box(x,y-10,width,1.3,orange)
        y-=35
        for item in items:
            price=item['price']+' €'
            assert pdfmetrics.stringWidth(item['name'],'Body',15)+pdfmetrics.stringWidth(price,'Bold',15)+12<width
            title(x,y,item['name'],'Body',15,green)
            c.setFont('Bold',15)
            c.drawRightString(x+width,y,price)
            y-=24
        y-=17
    assert y+41>40
box(48,38,w-96,.7,green)
title(48,21,'Brazillian Coffee','Bold',10,green)
c.showPage()
c.save()
pages=PdfReader(out).pages
assert len(pages)==1 and all(abs(float(a)-b)<0.01 for a,b in zip(pages[0].mediabox[2:],(w,h)))
text=pages[0].extract_text()
assert text.count('€')==52
for sections in columns:
    for _,items in sections:
        for item in items:
            assert item['name']+'\n'+item['price']+' €' in text
pdfium.PdfDocument(out)[0].render(scale=.86).to_pil().save(Path(gettempdir())/'bc-a3-bebidas.png')
