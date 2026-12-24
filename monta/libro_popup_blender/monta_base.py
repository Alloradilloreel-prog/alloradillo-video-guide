"""Montaggio finale: fotogrammi 3D + scritte + audio. Uso: python3 monta.py cruci|tobia fb|yt|tt USCITA.mp4   (oppure: ... foto t1 t2 …)"""
import sys,json,subprocess,os,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
chi,piatt=sys.argv[1:3];W,H,SR=1080,1920,48000
AN="/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf";SB="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
from functools import lru_cache
F=lru_cache(None)(lambda p,s:ImageFont.truetype(p,s))
G=(255,204,0,255);C=(250,246,238,255);N=(18,18,18,255)
es=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)))
mis=ImageDraw.Draw(Image.new("RGBA",(8,8)))
@lru_cache(400)
def titolo(righe,s,col,font=AN,bordo=True):
    f=F(font,s)
    while max(mis.textlength(r,font=f) for r in righe)>930: s-=4;f=F(font,s)
    lh=int(s*1.16);im=Image.new("RGBA",(W,lh*len(righe)+60),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,r in enumerate(righe):
        y=30+lh*i+lh//2;d.text((W/2+5,y+8),r,font=f,fill=(0,0,0,190),anchor="mm",stroke_width=8,stroke_fill=(0,0,0,150));d.text((W/2,y),r,font=f,fill=col,anchor="mm",stroke_width=3 if bordo else 0,stroke_fill=(0,0,0,255))
    return np.asarray(im)
@lru_cache(400)
def karaoke(t,n,s,wmax=860):
    f=F(SB,s);R=[];c=[]
    for p in t.split():
        if c and mis.textlength(" ".join(c+[p]),font=f)>wmax:R.append(c);c=[]
        c.append(p)
    R.append(c);lh=int(s*1.24);im=Image.new("RGBA",(W,lh*len(R)+44),(0,0,0,0));d=ImageDraw.Draw(im);w=max(mis.textlength(" ".join(r),font=f) for r in R)
    d.rounded_rectangle([W/2-w/2-34,0,W/2+w/2+34,lh*len(R)+43],26,fill=(8,8,10,188));k=0
    for i,r in enumerate(R):
        x=W/2-mis.textlength(" ".join(r),font=f)/2
        for p in r:
            k+=1
            if k<=n:d.text((x,22+i*lh+lh/2),p,font=f,fill=G if k==n else C,anchor="lm")
            x+=mis.textlength(p+" ",font=f)
    return np.asarray(im)
@lru_cache(50)
def pillola(t,s=52,fondo=G,testo=N):
    f=F(SB,s);w=mis.textlength(t,font=f);im=Image.new("RGBA",(int(w+76),int(s*1.75)),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,im.width-1,im.height-1],24,fill=fondo);d.text((im.width/2,im.height/2),t,font=f,fill=testo,anchor="mm");return np.asarray(im)
def metti(b,o,cx,cy,k=1.,sc=1.):
    if k<=0:return
    if abs(sc-1)>.004:o=cv2.resize(o,None,fx=sc,fy=sc,interpolation=cv2.INTER_LINEAR)
    h,w=o.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h);o=o[y0-y:y1-y,x0-x:x1-x]
    a=o[...,3:].astype(np.float32)*(k/255);z=b[y0:y1,x0:x1];z[:]=(z*(1-a)+o[...,:3]*a).astype(np.uint8)
def entra(b,o,cy,t,cx=W/2): 
    if t>0: metti(b,o,cx,cy,min(1,t/.1),1+.28*(1-es(t/.22)))
def dett(b,t,s,t0,dur,cy,size=62):
    if t<t0:return
    n=len(s.split());o=karaoke(s,max(1,min(n+1 if t>t0+dur+.25 else n,int((t-t0)/dur*n*1.05)+1)),size);metti(b,o,W/2,cy)
def leggi(f,af=None):
    return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f]+(["-af",af] if af else [])+["-f","f32le","-ac","1","-ar",str(SR),"-"]),np.float32).copy()
tt=lambda d:np.arange(int(d*SR))/SR;rg=np.random.default_rng(3)
def tac(f=900,d=.09,v=.5):
    x=tt(d);return ((np.sin(2*np.pi*f*x)*.6+np.sin(2*np.pi*f*2.71*x)*.3+rg.normal(0,.5,len(x))*np.exp(-x*300))*np.exp(-x*70)*v).astype(np.float32)
def pop(f=500,v=.3):
    x=tt(.16);return (np.sin(2*np.pi*(f*x+f*1.6*x*x))*np.exp(-x*26)*v).astype(np.float32)
def colpo(v=.8):
    x=tt(1.1);return ((np.sin(2*np.pi*(46*x+18*(1-np.exp(-x*9))/9*2))*np.exp(-x*4.5)+rg.normal(0,1,len(x))*np.exp(-x*42)*.22)*v).astype(np.float32)
def fru(d=.5,v=.3):
    n=rg.normal(0,1,int(d*SR));X=np.fft.rfft(n);f=np.fft.rfftfreq(len(n),1/SR);X*=np.exp(-((np.log(f+1)-np.log(1300))/.75)**2);n=np.fft.irfft(X,len(n));return (n/np.abs(n).max()*np.sin(np.pi*tt(d)/d)**2*v).astype(np.float32)
def carillon(f,v=.2):
    x=tt(.9);return ((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2*x)+.2*np.sin(2*np.pi*f*3.01*x))*np.exp(-x*6)*v).astype(np.float32)
