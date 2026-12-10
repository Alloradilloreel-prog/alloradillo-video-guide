from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math
W,H=2048,1152
INK=(28,30,38); PAPER=(240,232,216); OCHRE=(196,140,62); RUST=(150,62,40)
img=Image.new('RGB',(W,H),INK); d=ImageDraw.Draw(img)
# soft vertical gradient
for y in range(H):
    t=y/H; c=tuple(int(INK[i]*(1-t*0.35)+ (52,44,40)[i]*t*0.35) for i in range(3)); d.line([(0,y),(W,y)],fill=c)
# skyline silhouette (generic spires, domes, bridge arches) bottom, behind safe area
random.seed(7); base=1000
sil=Image.new('L',(W,H),0); s=ImageDraw.Draw(sil)
x=0
while x<W:
    w=random.randint(40,110); h=random.randint(50,150)
    s.rectangle([x,base-h,x+w,H],fill=255)
    r=random.random()
    if r<0.3:  # spire
        cx=x+w//2; s.polygon([(x+w*0.2,base-h),(cx,base-h-random.randint(90,200)),(x+w*0.8,base-h)],fill=255)
    elif r<0.45: # dome
        s.pieslice([x,base-h-w//2,x+w,base-h+w//2],180,360,fill=255)
    x+=w+random.randint(-10,8)
# twin gothic towers near center-right
for cx in (1420,1500):
    s.rectangle([cx-26,base-280,cx+26,H],fill=255)
    s.polygon([(cx-30,base-280),(cx,base-400),(cx+30,base-280)],fill=255)
# bridge arches
s.rectangle([0,base+40,W,H],fill=255)
for i in range(-1,W//190+2):
    ax=i*190+40
    s.ellipse([ax,base+70,ax+150,base+230],fill=0)
s.rectangle([0,base+150,W,H],fill=0)
img.paste(Image.new('RGB',(W,H),(58,52,50)),(0,0),sil.filter(ImageFilter.GaussianBlur(1)))
# thin ochre river line
d.rectangle([0,base+150,W,base+154],fill=OCHRE)
# safe area text (center 1235x338 → x 406-1641, y 407-745)
serif=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-SemiBold.ttf',150)
ital=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-Italic.ttf',62)
sans=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf',30)
def ctext(y,t,f,fill,sp=0):
    if sp:
        widths=[d.textlength(c,font=f) for c in t]; tw=sum(widths)+sp*(len(t)-1); x=(W-tw)/2
        for c,w in zip(t,widths): d.text((x,y),c,font=f,fill=fill); x+=w+sp
    else:
        tw=d.textlength(t,font=f); d.text(((W-tw)/2,y),t,font=f,fill=fill)
ctext(415,'Alloradillo',serif,PAPER)
d.rectangle([W/2-60,587,W/2+60,591],fill=OCHRE)
ctext(600,'Arte e viaggi',ital,PAPER)
ctext(686,'AHOJ, CIAO!  ·  PRAGA E LE CITTÀ D\'ARTE D\'EUROPA',sans,OCHRE,sp=3)
img.save('banner_alloradillo_2048x1152.png')
# preview with safe-area guide
p=img.copy(); pd=ImageDraw.Draw(p); pd.rectangle([406,407,1641,745],outline=(255,0,0),width=3); p.resize((1024,576)).save('anteprima_banner_zone.png')
# avatar 800x800
a=Image.new('RGB',(800,800),INK); ad=ImageDraw.Draw(a)
ad.ellipse([60,60,740,740],outline=OCHRE,width=10)
f=ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/CrimsonText-SemiBold.ttf',460)
tw=ad.textlength('A',font=f); ad.text(((800-tw)/2,95),'A',font=f,fill=PAPER)
ad.rectangle([340,610,460,616],fill=OCHRE)
a.save('avatar_alloradillo_800.png')
