import cv2,numpy as np,os
from PIL import Image,ImageOps,ImageFilter
P='/home/claude/agenti-gemini/podcast/gioconda_';O='web/im/'
Image.MAX_IMAGE_PIXELS=None
def s(src,out,w=None,crop=None,g=False,q=90):
    i=Image.open(P+src).convert('RGB')
    if crop: i=i.crop([int(c) for c in crop])
    if g: i=ImageOps.grayscale(i).convert('RGB')
    if w: i=i.resize((w,int(i.height*w/i.width)),Image.LANCZOS)
    i.save(O+out,quality=q);return i
m=Image.open(P+'m/1_1.jpg');print(m.size)
W,H=m.size
s('m/1_1.jpg','mona.jpg',1500)                     # intera
s('m/1_1.jpg','mona_v.jpg',2400,(W*.14,H*.04,W*.86,H*.04+W*.72*9/16*1.25))   # volto largo
s('m/1_1.jpg','mona_o.jpg',2000,(W*.30,H*.155,W*.64,H*.155+W*.34*9/16))  # occhi
s('m/1_1.jpg','mona_b.jpg',2000,(W*.33,H*.245,W*.61,H*.245+W*.28*9/16))   # bocca
s('a/2_2.jpg','raf.jpg',1500)
s('a/3_1.jpg','mur.jpg',1100); s('a/3_2.jpg','mur2.jpg',1100)
s('f/1_1.jpg','r14.jpg',2048); s('f/1_2.jpg','uff.jpg',1252); s('f/1_3.jpg','per.jpg',798); s('f/2_7.jpg','foto_seg.jpg',1788); s('f/2_2.jpg','exc.jpg',1886)
s('f/2_6.jpg','muro.jpg',1280); s('g/1_1.jpg','pp13.jpg',1700)
s('h/1_1.jpg','exc14.jpg',1700); s('h/1_2.jpg','jfk.jpg',2400); s('h/1_3.jpg','ber.jpg',1600); s('h/2_6.jpg','nizza.jpg',1000); s('h/1_7.jpg','pipa.jpg',853)
s('g/4_1.jpg','gau.jpg',1500); s('g/5_4.jpg','kaf.jpg',900); s('k/1_1.jpg','apo.jpg',716); s('j/1_2.jpg','pic.jpg',1306); s('k/3_1.jpg','nap.jpg',1500)
s('j/3_1.jpg','sal.jpg',2400); s('j/4_2.jpg','sal2.jpg',1388); s('j/5_3.jpg','sal3.jpg',1500); s('j/2_3.jpg','gir.jpg',1000); s('j/6_2.jpg','nave.jpg',1600)
s('c/6_1.jpg','fo1.jpg',2400); s('c/6_2.jpg','fo2.jpg',2400); s('c/6_3.jpg','fo3.jpg',2400)
s('i/1_5.jpg','pA.jpg',2200); s('i/1_3.jpg','pB.jpg',2200)
for k,n in enumerate((13,2,16,25,19,11,9)): s(f'i/1_{n}.jpg',f'imp{k}.jpg',1100)
# riquadri di Excelsior (coordinate su larghezza 1000)
f=Image.open(P+'f/2_2.jpg').convert('RGB');k=f.width/1000
for n,b in dict(e1=(46,290,270,604),e2=(291,290,512,604),e3=(533,290,756,604),e4=(780,290,958,604),e5=(46,640,276,936),e6=(734,640,958,936),e7=(46,972,262,1342),e8=(254,1034,735,1342),e9=(754,972,958,1342),evolto=(372,650,628,1010)).items():
    c=f.crop([int(v*k) for v in b]);z=max(2,1000/c.width) if n!='e8' else 2;c=c.resize((int(c.width*z),int(c.height*z)),Image.LANCZOS);c.save(O+f'{n}.jpg',quality=90)
# sagome ritagliate
from rembg import remove,new_session
ses=new_session('isnet-general-use')
for n in ('per','kaf','gau','pic','apo'):
    i=remove(Image.open(O+n+'.jpg'),session=ses,post_process_mask=True);i.crop(i.getbbox()).save(O+n+'_c.png');print(n,i.getbbox())
i=Image.open(O+'mona.jpg');r=remove(i,session=ses,post_process_mask=True);r.save(O+'mona_c.png')
# grana
g=np.random.default_rng(3).normal(0,1,(1080,1920));g=cv2.GaussianBlur(g,(0,0),.7);g=(g/g.std());A=np.clip(np.abs(g)*13,0,60).astype(np.uint8);c=np.where(g>0,255,0).astype(np.uint8);cv2.imwrite(O+'grana.png',np.dstack([c,c,c,A]))
