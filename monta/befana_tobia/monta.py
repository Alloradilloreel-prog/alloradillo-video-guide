"""python3 monta.py V|O CARTELLA_FOTOGRAMMI uscita.mp4 – colore, alone delle luci, conto alla rovescia, sottotitoli (solo V), chiusura e cartello."""
import cv2,numpy as np,subprocess,sys,json,math
from PIL import Image,ImageDraw,ImageFont
F,SRC,OUT=sys.argv[1:4];FPS=24;W,H=(1080,1920) if F=='V' else (1920,1080);FINE=79.0;TAGLIO=75.2
LORA=next(l.split(':')[0] for l in subprocess.run(['fc-list'],capture_output=True,text=True).stdout.splitlines() if 'Lora' in l and 'Italic' not in l)
SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def lora(n,peso=700):
    f=ImageFont.truetype(LORA,n)
    try:f.set_variation_by_axes([peso])
    except Exception:pass
    return f
SUB=[(.75,2.85,'Tre Befane, alla stessa porta.'),(3.30,4.55,'Una è quella vera.'),(4.62,6.65,'Le altre due sono ladri.'),(7.0,8.0,'Tre?'),(8.3,10.35,'Io ne aspettavo una.'),(10.75,13.05,'A Portofumo stanno sparendo tutti i dolci.'),(13.45,14.45,'I ladri girano'),(14.45,15.5,'vestiti da Befana:'),(15.65,16.9,'così gli aprono tutti.'),(17.1,18.85,'Allora, chi è quella vera?'),(19.0,19.7,'Io!'),(19.75,20.55,'Io!'),(20.6,21.35,'Io!'),(21.7,23.0,'Stesso vestito,'),(23.0,24.2,'stessa scopa,'),(24.2,25.9,'stesso naso.'),(26.3,29.0,'Te la ricordi, la filastrocca?'),(29.0,32.6,'La Befana vien di notte...'),(35.1,37.3,'E tu, hai capito qual è?'),(37.95,38.8,'Cinque secondi.'),(44.2,46.5,'...con le scarpe tutte rotte.'),(46.9,47.9,'È lei.'),(48.2,49.75,'Le vostre sono nuove.'),(50.6,52.3,'Erano in saldo...'),(56.5,58.6,'E le tue, di scarpe?'),(59.9,60.95,'Ce le ho.'),(61.7,63.0,'Non le metto mai.'),(66.3,68.4,'Ma quelle sono le tue scarpe!'),(69.3,71.5,"E l'anno prossimo, come la riconosciamo?")]
def riga(t,font,larg,bordo):
    d=ImageDraw.Draw(Image.new('L',(8,8)));L=[];r=''
    for p in t.split():
        if d.textlength(r+' '+p,font=font)>larg and r:L.append(r);r=p
        else:r=(r+' '+p).strip()
    L.append(r);h=int(font.size*1.2);im=Image.new('RGBA',(larg+80,h*len(L)+60),(0,0,0,0));d=ImageDraw.Draw(im)
    for i,x in enumerate(L):d.text((im.width/2,30+h*i),x,font=font,anchor='ma',fill=(255,250,238,255),stroke_width=bordo,stroke_fill=(20,24,46,255))
    return np.asarray(im).astype(np.float32)/255
def posa(f,o,cx,cy,al=1.):
    h,w=o.shape[:2];x,y=int(cx-w/2),int(cy-h/2);x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h);q=o[y0-y:y1-y,x0-x:x1-x];a=q[...,3:]*al;f[y0:y1,x0:x1]=f[y0:y1,x0:x1]*(1-a)+q[...,2::-1]*a
SI=[(a,b,riga(t,lora(80 if F=='V' else 58),940 if F=='V' else 1500,8 if F=='V' else 6)) for a,b,t in SUB]
TIT=riga('Qual è quella vera?',lora(96 if F=='V' else 84),900 if F=='V' else 1400,9 if F=='V' else 8)
CIF=[riga(str(k),lora(210 if F=='V' else 170),400,12) for k in range(6)]
def cartello():
    im=Image.new('RGB',(W,H),(17,24,52));d=ImageDraw.Draw(im);rg=np.random.default_rng(4)
    for _ in range(190):
        x,y,r=rg.uniform(0,W),rg.uniform(0,H),rg.uniform(1.5,5)
        if (F=='V' and H*.12<y<H*.88 and W*.08<x<W*.92) or (F=='O' and H*.24<y<H*.80 and W*.06<x<W*.92):continue
        d.ellipse([x-r,y-r,x+r,y+r],fill=(150,164,205))
    c=Image.open('copertina_libro.png').convert('RGB');h=int(H*(.40 if F=='V' else .62));c=c.resize((int(c.width*h/c.height),h),Image.LANCZOS)
    if F=='V':
        im.paste(c,((W-c.width)//2,int(H*.33)));d.text((W/2,H*.17),'Buona Befana',font=lora(128),anchor='mm',fill=(255,226,150));d.text((W/2,H*.245),'da Tobia, Ada, Blanka e Spacco',font=lora(50,500),anchor='mm',fill=(240,236,224));d.text((W/2,H*.79),'Il quadro della situazione',font=lora(72),anchor='mm',fill=(255,250,238));d.text((W/2,H*.835),'il libro dei Casi di Tobia',font=lora(50,500),anchor='mm',fill=(240,236,224))
    else:
        im.paste(c,(int(W*.62),int(H*.19)));x=W*.33;d.text((x,H*.36),'Buona Befana',font=lora(132),anchor='mm',fill=(255,226,150));d.text((x,H*.48),'da Tobia, Ada, Blanka e Spacco',font=lora(50,500),anchor='mm',fill=(240,236,224));d.text((x,H*.66),'Il quadro della situazione',font=lora(66),anchor='mm',fill=(255,250,238));d.text((x,H*.74),'il libro dei Casi di Tobia',font=lora(48,500),anchor='mm',fill=(240,236,224))
    return np.asarray(im)[...,::-1].astype(np.float32)/255
CAR=cartello()
# ordine del montaggio (giudice separato, 30/12): (inizio, fine) nel film -> (inizio, fine) nella resa
EDL=[(0,3.35,80,83.35),(3.35,5.1,26.0,24.35),(5.1,32.75,5.1,32.75),(32.75,34.9,84,86.15),(34.9,38.9,39.9,43.85),(38.9,43.9,34.9,39.85),(43.9,46.7,43.9,46.7),(46.7,47.3,36.88,37.2),(47.3,48.0,47.35,48.0),(48.0,49.3,34.92,35.6),(49.3,58.8,49.3,58.8),(58.8,61.2,59.6,61.2),(61.2,63.7,61.2,63.7),(63.7,72.7,64.9,72.7),(72.7,75.2,72.7,75.2)]
import os
CI=np.array(sorted(int(x[:5]) for x in os.listdir(SRC) if x.endswith('.jpg')))
def quadro(t):
    a,b,c,d=next(e for e in EDL if e[0]<=t+1e-6<e[1]);q=(c+(d-c)*(t-a)/(b-a))*FPS
    # mai un fotogramma di un'altra inquadratura
    lo,hi=sorted((c,d));L=CI[(CI>=lo*FPS-.01)&(CI<=hi*FPS+.01)];return cv2.imread(f'{SRC}/{L[np.argmin(np.abs(L-q))]:05d}.jpg')
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','audio.wav','-t',str(FINE),'-c:v','libx264','-preset','slow','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);vig=1-.20*np.clip((((xx-W/2)/(W*.72))**2+((yy-H/2)/(H*.72))**2)-.35,0,1)[...,None]
ult=None;rg=np.random.default_rng(2)
import os
PROVA=[float(x) for x in os.environ.get('PROVA','').split()]
for n in ([round(x*FPS) for x in PROVA] or range(int(FINE*FPS))):
    t=n/FPS
    if t<TAGLIO:
        f=quadro(t);f=(f if (f.shape[1],f.shape[0])==(W,H) else cv2.resize(f,(W,H))).astype(np.float32)/255
        # alone morbido delle luci, contrasto, colore
        p=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(np.clip(p-.80,0,1),(0,0),14);f=f+cv2.resize(b,(W,H))*.30
        f=np.clip(f*1.06-.012,0,1);f=f+.10*(f*f*(3-2*f)-f)*2;g=f.mean(2,keepdims=True);f=g+(f-g)*1.14;f=f*vig*np.array([1.0,1.0,1.015],np.float32)
        for a,z,o in SI:
            if a<=t<z:posa(f,o,W/2,H*(.795 if F=='V' else .88),min(1,(t-a)/.10+.25))
        if TIT is not None and t<3.2:posa(f,TIT,W/2,H*(.115 if F=='V' else .10),min(1,(3.2-t)/.3))
        if 38.9<=t<43.9:
            k=int(t-38.9);u=(t-38.9)%1;o=CIF[5-k];s=1+.22*math.exp(-9*u);q=cv2.resize(o,None,fx=s,fy=s);posa(f,q,W/2 if F=='V' else W*.5,H*(.13 if F=='V' else .15),1 if u<.8 else 1-(u-.8)/.2*.7)
        if t>74.62:  # iride da cinema muto, sul ditone
            r=max(0,1-(t-74.62)/.5);R=r*r*W*(1.1 if F=='V' else .9);cx,cy=(W*.70,H*.47) if F=='V' else (W*.66,H*.44);m=np.clip((R-np.sqrt((xx-cx)**2+(yy-cy)**2))/3,0,1)[...,None];f=f*m
    else:
        u=min(1,(t-TAGLIO)/.35);v=min(1,max(0,(FINE-t)/.5));f=CAR*u*v
    f=f+rg.normal(0,.0025,(H,W,1)).astype(np.float32);X=(np.clip(f,0,1)*255+.5).astype(np.uint8)
    if PROVA:cv2.imwrite(f'/tmp/m_{F}_{t:05.2f}.jpg',X)
    else:ff.stdin.write(X.tobytes())
ff.stdin.close();ff.wait()
if PROVA:sys.exit()
def ts(x):return f'{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{int(x%1*1000):03d}'
open('befana.srt','w').write('\n'.join(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(SUB,1)))
