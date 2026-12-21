"""python3 monta.py a|b s t1 t2..  (provini) oppure r (finale)"""
import sys,os,glob; sys.path.insert(0,'/home/claude/alloradillo-video-guide/monta/motore_short'); from base import *; import cv2
Q=sys.argv[1]; W,H=1080,1920; R=np.random.default_rng(9)
if Q=='a':
    DUR=19.6; NOME='russa'; SAT=.55
    TAG=[(0,'CAM 04  SALA 7')]; ORA0=3*3600+12*60+7; DATA='SAB 19-12-2026'; VERO='ANIMAZIONE'
    CAP=[(0,1.8,'Guarda gli occhi…'),(1.8,5.8,'Il custode russa'),(6.9,10.2,'Ecco perché fa così!'),(11.0,13.5,'«Chi è là?»'),(14.4,16.3,'In realtà non urla'),(16.3,18.6,'Sente l\'urlo della natura')]
    ZOOM=[(0,1.8),(6.0,10.4),(12.4,13.6),(14.4,18.6)]; TG=[]
    PP=list(range(84,103)); PP=PP+PP[::-1]
    def MAP(n): 
        if n<18: return n+26
        if n<44: return n-18
        if 144<=n<186: return PP[(n-144)%len(PP)]
        return min(n+(0 if n<186 else 2),199)
    RONF=[(2.1,.6),(4.3,.75),(5.05,.9)]
else:
    DUR=27.4; NOME='furto1911'; SAT=.45; X=.5
    TAG=[(0,'CAM 01  SALA DELLA GIOCONDA'),(6.4-X,'CAM 02  SCALETTA'),(18.6-X,'CAM 01  SALA DELLA GIOCONDA')]; ORA0=7*3600+21*60; DATA='LUN 21-08-1911'; VERO='RICOSTRUZIONE ANIMATA'
    CAP=[(a-X if a else 0,b-X,c) for a,b,c in [(0,2.4,'1911: il ladro della Gioconda'),(2.4,4.4,'Il museo è chiuso'),(4.4,6.4,'Nessuno lo ferma'),(6.4,8.0,'Lascia lì vetro e cornice'),(8.0,9.5,'Il quadro? Sotto il camice, si dice'),(9.5,11.8,'Ma la porta è chiusa'),(11.8,14.2,'Smonta il pomello. Niente'),(14.2,16.3,'Arriva l\'idraulico del museo…'),(16.3,18.6,'…e gli apre la porta!'),(18.6,20.9,'Martedì: il muro è vuoto'),(20.9,23.3,'Il custode: «Sarà dal fotografo»'),(23.3,25.5,'Se ne accorsero dopo più di 24 ore'),(25.5,27.9,'Ritrovata a Firenze nel 1913')]]
    ZOOM=[]; TG=[6.4-X,8.05-X,8.86-X,18.6-X,25.5-X]; RONF=[]
    def MAP(n):
        if n<12: return 8+n*9//12
        n+=5
        if 80<=n<85: return 85
        if n>=255: return 0
        return min(n,243)
F=lambda i:cv2.imread(f'fr_{Q}/{i:04d}.png')
xx,yy=np.meshgrid(np.linspace(-1,1,W,dtype=np.float32),np.linspace(-1,1,H,dtype=np.float32)); r2=xx*xx*.6+yy*yy*.8; k=1+.055*r2-.05
MX=((xx*k+1)/2*431).astype(np.float32); MY=((yy*k+1)/2*767).astype(np.float32)
VIG=cv2.merge([np.clip(255*(1.05-.38*r2),0,255).astype(np.uint8)]*3)
RIGHE=np.full((H,W,3),255,np.uint8); RIGHE[::4]=228; RIGHE[1::4]=242
GR=[np.clip(R.normal(0,8,(H//3,W//3)),-60,60).astype(np.int16) for _ in range(12)]; GR=[cv2.resize((g+128).astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST) for g in GR]
_c={}
def quadro(n):
    if n in _c: return _c[n]
    _c.clear(); a=F(MAP(n)); g=cv2.cvtColor(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); a=cv2.addWeighted(a,SAT,g,1-SAT,0)
    j=cv2.imdecode(cv2.imencode('.jpg',a,[1,42])[1],1); a=cv2.addWeighted(a,.45,j,.55,0)
    lut=np.arange(256)/255.; S_=lut**.70; S_=S_+.16*(S_-.5)*4*S_*(1-S_)*1.6; b=np.clip(S_*np.array([[.97],[1.05],[.96]])*255,0,255).astype(np.uint8)
    a=cv2.LUT(a,b.T.reshape(1,256,3) if 0 else np.dstack([b[0],b[1],b[2]]).reshape(1,256,3))
    a=cv2.remap(a,MX,MY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.multiply(a,VIG,scale=1/255.); a=cv2.multiply(a,RIGHE,scale=1/255.); _c[n]=a; return a
def draw(c,t,W_,H_):
    n=int(t*10+1e-6); a=quadro(n); i=int(t*30)
    g=GR[(i*7)%12]; a=cv2.addWeighted(a,1,cv2.merge([g,g,g]),1,-128)
    gl=min([abs(t-x) for x in TG if t>=x-.001]+[9])
    if gl<.22:
        a=a.copy(); r=np.random.default_rng(i); 
        for _ in range(14):
            y=int(r.integers(0,H-90)); h=int(r.integers(8,80)); a[y:y+h]=np.roll(a[y:y+h],int(r.integers(-260,260)),1)
        a=cv2.addWeighted(a,.6,cv2.cvtColor(cv2.resize(r.integers(0,255,(H//6,W//6),dtype=np.uint8),(W,H),interpolation=cv2.INTER_NEAREST),cv2.COLOR_GRAY2BGR),.4,0)
    b=np.dstack([a,np.full((H,W),255,np.uint8)]); sf=C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_RGB24,W,H); c.set_source_surface(sf,0,0); c.paint()
    M='DejaVu Sans Mono'; tg=[x for x in TAG if x[0]<=t][-1][1]; o=int(ORA0+t*(1 if Q=='a' else 1)); da=DATA
    if Q=='b':
        if t>=25.0: da='GENNAIO 1914'; o=None
        elif t>=18.1: da='MAR 22-08-1911'; o=int(9*3600+4*60+t-18.1)
        elif t>=5.9: o=int(7*3600+29*60+t)
    f=lambda s,x,y,z,al='l',h='#ffffff':txt(c,s,x,y,z,h,f=M,al=al,st='#101010',sw=5)
    f(tg,60,196,34); f(da+('' if o is None else '  %02d:%02d:%02d'%(o//3600,o//60%60,o%60)),60,244,34)
    if t%1<.6: c.arc(905,184,12,0,7); col(c,'#ff3b30'); c.fill()
    f('REC',928,196,34)
    if any(x<=t<y for x,y in ZOOM): f('ZOOM x4',60,292,34)
    f(VERO,60,1490,28); firma(c,W,60,86)
    if Q=='a' and 14.4<=t<18.6: f('British Museum, 2019',540,560,34,'c')
    for x,g_ in RONF:
        if x<=t<x+1.15:
            u=(t-x)/1.15; c.save(); c.translate(330+70*u,900-120*u); c.rotate(-.12+.06*math.sin(t*9)); txt(c,'RONF',0,0,62+34*g_*min(1,u*3),'#ffffff',st='#14161f',sw=16,a=min(1,(1-u)*4)); c.restore()
    for x,y,s in CAP:
        if x<=t<y:
            z=76; L=wrap(c,s,z,900); p=.9+.1*back((t-x)/.14); c.save(); c.translate(540,400); c.scale(p,p)
            for j,l in enumerate(L):
                font(c,'Inter ExtraBold',z); w=wid(c,l); yb=(j-(len(L)-1)/2)*98; rr(c,-w/2-26,yb-50,w+52,99,16); col(c,'#ffffff'); c.fill()
            for j,l in enumerate(L): txt(c,l,0,(j-(len(L)-1)/2)*98+27,z,'#14161f')
            c.restore()
# ---- suoni
N=int(DUR*SR); A=np.zeros(N,np.float32); rn=R
def lp(x,f): 
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X/(1+(q/f)**4),len(x)).astype(np.float32)
def bp(x,a,b): return lp(x,b)-lp(x,a)
def metti(t,x,g=1.): 
    i=int(t*SR); m=min(len(x),N-i); 
    if m>0: A[i:i+m]+=x[:m]*g
def rum(d): return rn.normal(size=int(d*SR)).astype(np.float32)
def russata(f):
    d=1.05; t=np.arange(int(d*SR))/SR; fr=30+9*np.sin(t*3); ph=np.cumsum(fr)/SR; tr=np.maximum(0,np.sin(2*np.pi*ph))**3; x=bp(rum(d),110,900); x/=np.abs(x).max(); x=x*tr+.35*np.sin(2*np.pi*np.cumsum(fr*3)/SR)*tr; e=np.sin(np.pi*np.clip(t/d,0,1))**1.2; return (x*e*f).astype(np.float32)
def fischio(f): d=.75; t=np.arange(int(d*SR))/SR; x=bp(rum(d),900,2600); x/=np.abs(x).max(); return (x*np.sin(np.pi*t/d)**2*.25*f+.05*f*np.sin(2*np.pi*(1500-500*t/d)*t)*np.sin(np.pi*t/d)**2).astype(np.float32)
def passo(): x=lp(rum(.12),420); x/=np.abs(x).max(); return x*np.exp(-np.arange(len(x))/SR*45)
def legno(f=170): t=np.arange(int(.18*SR))/SR; return ((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*34)+.25*rum(.18)*np.exp(-t*90)).astype(np.float32)
def metal(f=1900): t=np.arange(int(.5*SR))/SR; return (sum(np.sin(2*np.pi*f*q*t)/(i+1) for i,q in enumerate((1,1.51,2.33,3.1)))*np.exp(-t*13)*.4).astype(np.float32)
def cigolio(d): t=np.arange(int(d*SR))/SR; f=310+120*np.sin(t*5)+25*np.sin(t*47); p=np.cumsum(f)/SR; return (np.sign(np.sin(2*np.pi*p))*.25*np.sin(np.pi*t/d)**.7*(.6+.4*np.sin(2*np.pi*23*t))).astype(np.float32)
def bip(): t=np.arange(int(.09*SR))/SR; return (.25*np.sin(2*np.pi*1250*t)).astype(np.float32)
def fruscio(d): x=bp(rum(d),700,5000); return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,len(x)))**1.5
A+=lp(rum(DUR),180)*.05+rum(DUR)*.0025+.006*np.sin(2*np.pi*50*np.arange(N)/SR).astype(np.float32); metti(.0,bip(),.6)
if Q=='a':
    for t0,f in ((.25,.7),(2.1,.6),(4.3,.75),(6.9,1.),(9.0,1.),(14.0,.7),(16.2,.7),(18.3,.6)): metti(t0,russata(f),.95); metti(t0+1.15 if t0!=4.3 else 5.6,fischio(f),.6)
    metti(5.05,russata(.95),.95)
    for t0 in(1.8,6.0,10.4,12.4,13.6,14.4,18.6): metti(t0,bip(),.7)
    metti(6.5,sfx('whoosh'),1.4); metti(6.85,legno(240),.35); metti(10.75,legno(130),.6); metti(11.15,metal(2600)[:4000],.5); metti(18.9,sfx('whoosh'),.8)
else:
    _m=metti
    def metti(t,x,g=1.): _m(max(0,t-.5),x,g)
    def passi(a,b,p=.42,g=.5):
        while a<b: metti(a,passo(),g*(.85+.3*rn.random())); a+=p
    passi(.05,1.7); metti(2.5,legno(210),.35); metti(2.95,metal(900),.12); metti(3.1,legno(150),.5); passi(4.1,6.3,.38); metti(6.4,bip(),.7)
    metti(7.35,legno(120),.6); metti(7.4,metal(3100),.10); metti(8.5,fruscio(.7),.22)
    for x in(9.8,9.95,10.1,10.3,10.45,10.6,10.8): metti(x,legno(140),.5); metti(x,metal(1500),.08)
    for x in(11.1,11.35,11.6,11.85): metti(x,metal(2300)[:5000],.10)
    metti(12.0,sfx('pop'),.9); metti(12.1,metal(1700),.28)
    passi(14.0,15.5,.44,.6)
    for x in(16.0,16.2,16.35,16.5): metti(x,metal(2100)[:6000],.12)
    metti(16.6,legno(190),.5); metti(16.65,cigolio(.75),.32); metti(17.6,sfx('ding'),1.0); passi(17.35,18.5,.3,.55); metti(18.6,bip(),.7); passi(18.7,20.4,.42); metti(21.0,sfx('pop'),.7); metti(22.0,fruscio(.35),.12); metti(23.3,sfx('thud'),.7); metti(25.5,sfx('ding'),1.1); metti(8.05,bip(),.6); metti(8.86,bip(),.6)
if sys.argv[2]=='s': stills(draw,[float(x) for x in sys.argv[3:]],W,H,'p.jpg',.3)
else:
    A.tofile(NOME+'.raw'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i',NOME+'.raw','-af','acompressor=threshold=-22dB:ratio=3:attack=5:release=120,loudnorm=I=-13:TP=-1.5:LRA=7,volume=2.5dB,alimiter=limit=.84:level=false','-ar','48000','-ac','2',NOME+'.wav'],check=True)
    _P=subprocess.Popen
    def P(a,**k): return _P([('27' if x=='19' else x) for x in a[:-1]]+(['-maxrate','9M','-bufsize','14M'] if 'rawvideo' in a else [])+a[-1:],**k)
    subprocess.Popen=P; render(draw,DUR,W,H,NOME+'_v.mp4',NOME+'.wav')
