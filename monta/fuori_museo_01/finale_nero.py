import numpy as np, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/agenti-gemini/podcast/video3d/f/'; SR=48000; FPS=25
STACCO=141.9; NERO=142.35; FINE=148.4          # la voce finisce a 140,6
CREMA=(226,216,196)
src=Image.open('f_141.5.png').convert('RGB')
# cornice vera del quadro, vuota, in 16:9 (angoli intatti, lati adattati)
x0,y0,x1,y1=117,192,973,867; s=56; c=src.crop((x0,y0,x1,y1)); W,H=c.size
ow,oh=800,450; CX,CY=286,300; fw,fh=ow+2*s,oh+2*s
cor=Image.new('RGB',(fw,fh))
for bx,dx in (((0,0,s,s),(0,0)),((W-s,0,W,s),(fw-s,0)),((0,H-s,s,H),(0,fh-s)),((W-s,H-s,W,H),(fw-s,fh-s))): cor.paste(c.crop(bx),dx)
cor.paste(c.crop((s,0,W-s,s)).resize((ow,s),Image.LANCZOS),(s,0)); cor.paste(c.crop((s,H-s,W-s,H)).resize((ow,s),Image.LANCZOS),(s,fh-s))
cor.paste(c.crop((0,s,s,H-s)).resize((s,oh),Image.LANCZOS),(0,s)); cor.paste(c.crop((W-s,s,W,H-s)).resize((s,oh),Image.LANCZOS),(fw-s,s))
ImageDraw.Draw(cor).rectangle((s,s,fw-s-1,fh-s-1),fill=(0,0,0))
def lastra(finti=False):
    im=Image.new('RGB',(1920,1080),(0,0,0)); im.paste(cor,(CX-s,CY-s)); d=ImageDraw.Draw(im)
    st=lambda n: ImageFont.truetype(F+'allerta-stencil-latin-400-normal.ttf',n)
    d.text((CX+ow/2,CY-s-52),'IL PROSSIMO QUADRO',font=st(54),fill=CREMA,anchor='mm')
    r=156; cx,cy=1526,CY+oh/2
    d.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),outline=CREMA,width=4)
    d.text((cx,CY-s-52),'ISCRIVETEVI',font=st(54),fill=CREMA,anchor='mm')
    if finti:
        t=Image.open('urlo.jpg').convert('RGB').resize((ow,oh),Image.LANCZOS); im.paste(t,(CX,CY))
        a=Image.open('labbra.png').convert('RGB').resize((300,300),Image.LANCZOS); m=Image.new('L',(1200,1200),0); ImageDraw.Draw(m).ellipse((0,0,1199,1199),fill=255)
        im.paste(a,(int(cx-150),int(cy-150)),m.resize((300,300),Image.LANCZOS))
    return np.asarray(im).astype(np.float32)
def fai(out,da,finti,crf):
    L0,L1=lastra(),lastra(finti)
    rd=subprocess.Popen(['ffmpeg','-v','error','-ss',str(da),'-i','v4.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-ss',str(da),'-i','audio5.wav','-c:v','libx264','-preset','medium','-crf',str(crf),'-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    n=round(da*FPS)
    while n/FPS<FINE:
        t=n/FPS
        if t<NERO:
            b=rd.stdout.read(1920*1080*3); f=np.frombuffer(b,np.uint8).reshape(1080,1920,3)
            if t>=STACCO: f=(f*(1-(t-STACCO)/(NERO-STACCO))**1.6).astype(np.uint8)
        else:
            k=min(1,(t-NERO)/.45); k=k*k*(3-2*k); q=min(1,max(0,(t-NERO-.5)/.2)); f=((L0*(1-q)+L1*q)*k).astype(np.uint8)
        wr.stdin.write(f.tobytes()); n+=1
    rd.kill(); wr.stdin.close(); wr.wait()
# audio: identico fino a dopo l'ultima parola; l'accordo finale si spegne piu' a lungo sotto il nero
raw=subprocess.run(['ffmpeg','-v','error','-i','v4.mp4','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
x=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); N=int(FINE*SR); y=np.zeros((N,2),np.float32); m=min(N,len(x)); y[:m]=x[:m]
i0,i1=int(140.72*SR),int(141.9*SR); seg=x[i0:i1].copy(); g=int(.03*SR); seg[:g]*=np.linspace(0,1,g)[:,None]; seg[-g*8:]*=np.linspace(1,0,g*8)[:,None]
r=np.random.default_rng(3); n=int(7*SR); tt=np.arange(n)/SR; nn=n+len(seg)
ir=np.stack([r.normal(0,1,n)*np.exp(-tt/1.5)*np.minimum(1,tt/.05) for _ in (0,1)],1)
co=np.stack([np.fft.irfft(np.fft.rfft(seg[:,c],nn)*np.fft.rfft(ir[:,c],nn),nn) for c in (0,1)],1)
rms=lambda a: float(np.sqrt((a**2).mean())+1e-9)
q=int(142.0*SR); co*=rms(x[int(141.0*SR):int(141.5*SR)])*.9/rms(co[int(.6*SR):int(1.4*SR)])
k=min(len(co),N-i0); y[i0:i0+k]+=co[:k].astype(np.float32); f=int(1.4*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**1.3
y=np.clip(y,-1,1); print('uguale fino a',i0/SR, bool((y[:i0]==np.clip(x[:i0],-1,1)).all()), 'picco',float(abs(y[i0:]).max()))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','audio5.wav'],input=y.astype(np.float32).tobytes())
if __name__=='__main__':
    # finti=True: quadro e labbra disegnati nel video, mai cornici vuote (Andrea 30/12/2026 20:26)
    lastra0=lastra; lastra=lambda finti=False: lastra0(True)
    fai('v6.mp4',0,True,16)
