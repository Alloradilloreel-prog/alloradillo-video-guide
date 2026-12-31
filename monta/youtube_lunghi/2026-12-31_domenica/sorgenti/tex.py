from PIL import Image,ImageDraw,ImageFont
import random,os
os.makedirs('tx',exist_ok=True)
F=lambda n,s:ImageFont.truetype({'b':'/usr/share/fonts/opentype/inter/Inter-Bold.otf','r':'/usr/share/fonts/opentype/inter/Inter-Regular.otf'}[n],s)
import subprocess
fr=[l for l in subprocess.run("find /home/claude/alloradillo-video-guide/fonts/fraunces /home/claude/alloradillo-video-guide/fonts/crimsontext -name '*.ttf'",shell=True,capture_output=True,text=True).stdout.split()]
print(fr)
SE=[f for f in fr if 'Fraunces' in f][0]
def S(s):
    f=ImageFont.truetype(SE,s); f.set_variation_by_axes([min(144,max(9,s)),700,0,0][:len(f.get_variation_axes())]); return f
def righe(d,x,y,w,n,p,k='#8d8270',sp=5,seme=1):
    r=random.Random(seme)
    for i in range(n):
        xx=x
        while xx<x+w*(1 if i%6!=5 else .5): l=r.randint(20,70); d.line((xx,y+i*p,min(xx+l,x+w),y+i*p),fill=k,width=sp); xx+=l+13
def libro(nome,tit,sotto,ev=None):
    im=Image.new('RGB',(1600,1100),'#efe4c8'); d=ImageDraw.Draw(im)
    for i in range(60): d.line((800-i,0,800-i,1100),fill=tuple(int(c-(60-i)*.9) for c in(239,228,200))); d.line((800+i,0,800+i,1100),fill=tuple(int(c-(60-i)*.9) for c in(239,228,200)))
    d.text((400,150),tit,font=S(84),fill='#2a2018',anchor='mm'); d.text((400,225),sotto,font=S(44),fill='#6a5a48',anchor='mm'); righe(d,110,310,570,22,33,seme=2); righe(d,920,130,570,8,33,seme=3)
    if ev:
        y=430
        for l in ev: w=d.textlength(l,font=S(62)); d.rectangle((905,y-36,905+w+24,y+38),fill='#f2cf52'); d.text((917,y),l,font=S(62),fill='#1d1510',anchor='lm'); y+=84
        righe(d,920,y+10,570,int((1020-y)/33),33,seme=4)
    im.save(f'tx/{nome}.png')
libro('civile','CODICE CIVILE','1973',['Il marito è il capo','della famiglia']); libro('penale','CODICE PENALE','1973')
im=Image.new('RGB',(1400,900),'#e9b9ac'); d=ImageDraw.Draw(im); d.rectangle((40,40,1360,860),outline='#8a3a34',width=6); d.text((700,140),'CARTOLINA PRECETTO',font=S(104),fill='#5a1f1c',anchor='mm'); d.line((90,215,1310,215),fill='#8a3a34',width=4); righe(d,110,300,560,9,58,'#9a5a50',7,5); righe(d,760,520,520,5,58,'#9a5a50',7,6); d.ellipse((960,270,1160,470),outline='#5a3a6a',width=9); d.ellipse((985,295,1135,445),outline='#5a3a6a',width=4); im.save('tx/cartolina.png')
im=Image.new('RGB',(1200,560),'#dfe6d2'); d=ImageDraw.Draw(im)
for i in range(0,1200,14): d.arc((i-300,-100,i+300,660),0,360,fill='#c9d6bd',width=2)
d.rectangle((24,24,1176,536),outline='#4a6a58',width=8); d.text((600,120),'ASSEGNO CIRCOLARE',font=S(80),fill='#2f4a3c',anchor='mm'); d.text((600,310),'LIRE 100',font=S(190),fill='#2f4a3c',anchor='mm'); righe(d,120,460,960,2,34,'#6a8a78',6,8); im.save('tx/assegno.png')
im=Image.new('RGB',(1000,700),'#24382f'); d=ImageDraw.Draw(im); d.text((500,180),'Tema:',font=S(110),fill='#e8ebe0',anchor='mm'); d.text((500,340),'La domenica a piedi',font=S(96),fill='#e8ebe0',anchor='mm'); im.save('tx/lavagna.png')
im=Image.new('RGB',(900,600),'#7d2a22'); d=ImageDraw.Draw(im); im.save('tx/rosso.png')
