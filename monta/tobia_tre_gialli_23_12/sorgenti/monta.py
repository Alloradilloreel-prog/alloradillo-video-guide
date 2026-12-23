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
if chi=="cruci":
    O=json.load(open("O_scena.json"));S=json.load(open("tempi.json"));FINE=O["fine"];DIR="f_scena";P=S["parole"]
    def scritte(b,t):
        Y=300
        if t<O["c2"]-.1:entra(b,titolo(("C’È UN PROVERBIO","NASCOSTO QUI"),118,C),330,t+.3)
        elif t<O["c3"]-.05:
            k=max([-1]+[i for i,p in enumerate(P) if t>=O["c2"]+p*S["c2"]]);w=["CIOCCOLATA","CAPPUCCINO","BURRO","MARMELLATA"]
            if k>=0:entra(b,titolo((w[k],),150,(240,162,58,255)),1630,t-O["c2"]-P[k]*S["c2"])
        elif t<O["c4"]-.1:dett(b,t,"Trovi le 18 parole, le cancelli… e le lettere che restano cominciano a parlare.",O["c3"],S["c3"],1640,56)
        elif t<O["conto"]:
            if t<O["c4"]+1.9:dett(b,t,"Sei parole. Un proverbio che conosci.",O["c4"],2.2,330)
            else:entra(b,titolo(("QUAL È?",),190,G),330,t-O["c4"]-1.9)
        elif t<O["stop"]:
            q=(t-O["conto"])/1.3333;n=3-int(q);entra(b,titolo(("QUAL È?",),190,G),330,9)
            d=np.zeros((420,420,4),np.uint8);cv2.circle(d,(210,210),180,(12,12,14,215),-1,cv2.LINE_AA);cv2.ellipse(d,(210,210),(180,180),-90,0,360*(1-(t-O["conto"])/4),(255,204,0,255),20,cv2.LINE_AA);metti(b,d,W/2,1480);metti(b,titolo((str(n),),230,G),W/2,1480,1,1+.2*(1-es((q%1)*5)))
        elif t<O["c6"]-.1:
            if t>O["c5"]:dett(b,t,"Eh no, io non te lo dico. Scrivilo nei commenti!",O["c5"],S["c5"],320)
        else:
            q=t-O["c6"];entra(b,titolo(("80 GIOCHI STAMPATI IN GRANDE",),92,G),265,q-.35)
            L={"fb":"Link nel primo commento","yt":"Link in descrizione","tt":"Cercalo su Alloradillo"}[piatt]
            if q>1.8:entra(b,pillola(L),1590,q-1.8)
    def audio():
        m=np.zeros(int((FINE+.3)*SR),np.float32);voce=np.zeros_like(m)
        def a(x,t,v=1.,z=None):
            z=m if z is None else z;i=max(0,int(t*SR));j=min(len(z),i+len(x));z[i:j]+=x[:j-i]*v
        for k in("c1","c2","c3","c4","c5","c6"):a(leggi(k+".wav"),O[k],1.,voce)
        for i in range(70):a(tac(600+rg.random()*900,.09,.16+.12*rg.random()),.1+1.1*rg.random()**.8)
        for i,p in enumerate(P):
            for j in range(8):a(tac(900+j*90,.07,.2),O["c2"]+p*S["c2"]+j*.035)
            a(carillon([523,587,659,784][i],.16),O["c2"]+p*S["c2"])
        for i in range(14):a(pop(420+i*38,.17),O["c3"]+.1+i*.12)
        v=O["c3"]+S["c3"]*.44;a(fru(.7,.35),v-.1)
        for i in range(22):a(pop(300+i*22,.14),v+.25+i*.045)
        a(fru(.9,.45),O["c4"]-.3)
        for i in range(22):a(tac(1100,.07,.14),O["c4"]+.5+i*.05)
        for i in range(3):a(tac(2100,.06,.6),O["conto"]+i*1.3333);a(colpo(.35),O["conto"]+i*1.3333)
        a(colpo(.7),O["stop"]);a(fru(.5,.4),O["c6"]-.2);a(colpo(.9),O["c6"]+.65);a(carillon(784,.2),O["c6"]+.75);a(carillon(1047,.2),O["c6"]+.9)
        b={"yt":"/home/claude/reel-alloradillo/brani_yt/Last Cappuccino in Rio.mp3","fb":"/home/claude/reel-alloradillo/brani/bossa_besos.m4a","tt":None}[piatt]
        out=voce+m*.75
        if b:
            u=leggi(b)[:len(m)];u=np.pad(u,(0,len(m)-len(u)));u/=np.sqrt(np.mean(u**2))+1e-9
            e=np.sqrt(np.convolve(voce**2,np.ones(9600)/9600,"same"));e=np.clip(e/.05,0,1);z=np.linspace(1,0,int(.8*SR));g=.085*(1-.62*e);g[-len(z):]*=z;out=out+u*g
        return out
else:
    A=json.load(open("O_tobia.json"));DIR="f_tobia2";FINE=43.35 if piatt in("fb","tt") else 44.35
    FR={"aldo":("«Ma come si permette? Alle dieci in punto ero al bar! Chieda pure!»",A["aldo"]+.25,A["bea"]-.1),"bea":("«Io… io dalle dieci alle dieci e un quarto sono rimasta seduta al bar. Lo giuro.»",A["bea"]+.25,A["elio"]-.1),"elio":("«Senta, alle dieci e cinque ero al bar a pagare il caffè. Ho fretta.»",A["elio"]+.25,A["dom"]-.1)}
    def scritte(b,t):
        if t<1.45:entra(b,titolo(("UN QUADRETTO","SPARITO."),150,C),1590 if False else 330,t+.3)
        elif t<A["merc"]:
            if t>2.1:entra(b,titolo(("NESSUNO MENTE.",),150,G),205,t-2.1)
        elif t<A["ciro"]:entra(b,titolo(("ROMA","CAMPO DE’ FIORI"),120,C),380,t-A["merc"])
        elif t<A["barb"]:entra(b,titolo(("10:05",),230,G),1370,t-A["ciro"]);entra(b,titolo(("BANCO DI CIRO",),110,C),1580,t-A["ciro"]-.35)
        elif t<A["aldo"]:
            q=t-A["barb"];n=max(0,min(10,int((q-.15)/.125)+1)) if q>.15 else 0
            if n:metti(b,titolo((f"{n} PASS{'O' if n==1 else 'I'}",),130,G),W/2,1500)
            if q>.5:dett(b,t,"Il ladro, alle 10:05, era al banco.",A["barb"]+.5,2.2,230)
        elif t<A["dom"]:
            k="aldo" if t<A["bea"] else "bea" if t<A["elio"] else "elio";s,a0,a1=FR[k];dett(b,t,s,a0,a1-a0-.2,1600,60)
        elif t<A["conto"]:entra(b,titolo(("CHI È IL LADRO?",),150,G),205,t-A["dom"])
        elif t<A["stop"]:
            q=(t-A["conto"])/1.3333;n=3-int(q);d=np.zeros((420,420,4),np.uint8);cv2.circle(d,(210,210),160,(12,12,14,235),-1,cv2.LINE_AA);cv2.ellipse(d,(210,210),(160,160),-90,0,360*(1-(t-A["conto"])/4),(255,204,0,255),20,cv2.LINE_AA);metti(b,d,W/2,215);metti(b,titolo((str(n),),210,G),W/2,215,1,1+.2*(1-es((q%1)*5)));metti(b,titolo(("PENSACI…",),96,C),W/2,1700)
        elif t<A["tob"]:b[:]=(226,38,28);entra(b,titolo(("STOP!",),330,C),900,t-A["stop"]+.05)
        elif t<A["fin"]:
            dett(b,t,"La soluzione? Eh no, non te la dico io! È nel libro…",A["tob"]+.2,5.2,265,60)
        else:
            q=t-A["fin"];entra(b,titolo(("60 GIALLI DA GIOCARE",),112,G),210,q-.3)
            L={"fb":"Link nel primo commento","yt":"Link in descrizione","tt":"Cercalo su Alloradillo"}[piatt]
            if q>1.1:entra(b,pillola(L),1740,q-1.1)
    def audio():
        x=leggi("/tmp/t1.wav");i,j=int(A["tob"]*SR),int(A["fin"]*SR);y=leggi("/tmp/t1.wav","highshelf=f=2600:g=6,equalizer=f=300:t=q:w=1:g=-2.5")
        f=np.zeros(len(x),np.float32);f[i:j]=1;r=int(.02*SR);f=np.convolve(f,np.ones(r)/r,"same");x=x*(1-f)+y*f
        if piatt=="yt":
            n7=leggi("/tmp/n7/n7_yt.flac","silenceremove=start_periods=1:start_threshold=-45dB,atempo=1.12");k=int((A["fin"]+.1)*SR);x=x[:int((FINE+.3)*SR)].copy();x=np.pad(x,(0,max(0,int((FINE+.3)*SR)-len(x))));x[k-2000:]*=0;n7=n7[:len(x)-k];x[k:k+len(n7)]+=n7*VOL
        else:
            k=int(42.42*SR);x=x[:int((FINE+.1)*SR)].copy();z=np.linspace(1,0,1500);x[k:k+1500]*=z;x[k+1500:]=0
        def a(s,t,v=1.):
            i=int(t*SR);n=min(len(s),len(x)-i);x[i:i+n]+=s[:n]*v
        for n in range(26):a(tac(700+rg.random()*900,.08,.12),.65+rg.random()*.6)
        a(fru(.6,.28),.5)
        for n in range(10):a(pop(420+n*45,.16),A["barb"]+.15+n*.125)
        a(fru(.6,.35),A["tob"]+.05);a(colpo(.7),A["fin"]+.6)
        return x
    VOL=1.0
if len(sys.argv)>3 and sys.argv[3]=="foto":
    for t in map(float,sys.argv[4:]):
        b=np.asarray(Image.open(f"{DIR}/{int(t*30):05d}.jpg").convert("RGB")).copy();scritte(b,t);Image.fromarray(b).save(f"p_{chi}_{t:05.2f}.jpg",quality=88)
    sys.exit()
OUT=sys.argv[3];x=audio();NF=int(FINE*30);x=x[:int(NF/30*SR)]
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ac","2","-ar","44100",OUT+".wav"],input=x.astype(np.float32).tobytes(),check=True)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",OUT+".wav","-c:v","libx264","-preset","medium","-crf","20","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
for n in range(NF):
    b=cv2.cvtColor(cv2.imread(f"{DIR}/{n:05d}.jpg"),cv2.COLOR_BGR2RGB);scritte(b,n/30);p.stdin.write(b.tobytes())
p.stdin.close();p.wait();os.remove(OUT+".wav");print("fatto",OUT,round(NF/30,2))
