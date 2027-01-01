from PIL import Image,ImageDraw,ImageFont
import random
CR='/home/claude/r/avg/fonts/crimsontext/'
import glob
F=lambda s,i=0:ImageFont.truetype(sorted(glob.glob('/home/claude/alloradillo-video-guide/fonts/crimsontext/*'+('Italic' if i else 'Regular')+'.ttf'))[0],s)
W,H=1320,1780
def foglio(): im=Image.new('RGB',(W,H),'#eadcb8'); return im,ImageDraw.Draw(im)
def righe(d,y0,y1,seme,x0=130,x1=W-130,salta=()):
    r=random.Random(seme); y=y0
    while y<y1:
        x=x0
        while x<x1-30: w=r.randint(28,110); w=min(w,x1-x); d.line((x,y+r.randint(-1,1),x+w,y+r.randint(-1,1)),fill='#6a5238',width=7); x+=w+20
        y+=50
def titolo(d,t,y,s,i=0,k='#3a2414'): d.text((W/2,y),t,font=F(s,i),fill=k,anchor='mm')
im,d=foglio(); titolo(d,'DELLA',150,70); titolo(d,'TRASPORTATIONE',250,118); titolo(d,"DELL'OBELISCO",370,96); titolo(d,'VATICANO',480,96)
d.polygon([(600,1260),(720,1260),(695,690),(660,640),(625,690)],outline='#5a3a20',width=8); d.rectangle((560,1260,760,1340),outline='#5a3a20',width=8); [d.line((a,1340,660+(a-660)*.55,600),fill='#5a3a20',width=7) for a in(330,430,890,990)]; [d.line((330+i*32,1340-i*110,990-i*32,1340-i*110),fill='#5a3a20',width=4) for i in range(1,6)]; titolo(d,'In Roma, 1590',1510,76,1); im.save('tx/lib_ordine_s.png')
im,d=foglio(); righe(d,140,420,1)
y=520
for l in('nissuno parlasse, sputasse','o facesse strepito di sorte','alcuna sotto gravi pene'):
    w=F(88,1).getlength(l); d.rectangle((W/2-w/2-18,y-46,W/2+w/2+18,y+56),fill='#f2cf52'); titolo(d,l,y,88,1); y+=118
righe(d,930,1640,2); im.save('tx/lib_ordine_d.png')
im,d=foglio(); righe(d,140,1640,3); im.save('tx/lib_pagine_s.png')
im,d=foglio(); righe(d,140,1640,4); im.save('tx/lib_pagine_d.png')
