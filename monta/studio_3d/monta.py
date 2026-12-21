"""python3 monta.py a|b s t1 t2..  (provini) oppure r (finale)"""
import sys,os,glob; sys.path.insert(0,'/home/claude/alloradillo-video-guide/monta/motore_short'); from base import *; import cv2
Q=sys.argv[1]; W,H=1080,1920; R=np.random.default_rng(9)
if Q=='a':
    DUR=19.8; NOME='russa'; SAT=.55
    TAG=[(0,'CAM 04  SALA 7')]; ORA0=3*3600+12*60+7; DATA='SAB 19-12-2026'; VERO='ANIMAZIONE'
    Z='L\'URLO'; U='IL CUSTODE'
    CAP=[(0,1.8,'Non mi fa dormire…',Z),(1.8,3.9,'Tutte le notti. Tutte.',Z),(3.9,5.95,'E lo pagano pure.',Z),(6.0,7.7,'Basta. Non lo reggo più!',Z),(7.7,10.3,'Aaah… silenzio.',Z),(10.9,12.3,'«Chi è là?!»',U),(12.4,14.3,'Fermo immobile. Sono solo un quadro.',Z),(14.4,16.5,'Da 130 anni dite che urlo.',Z),(16.5,18.6,'Io? Mi tappo le orecchie!',Z),(18.6,19.8,'Ecco. Ricomincia.',Z)]
    ZOOM=[(0,1.8),(6.0,10.4),(12.4,13.6),(14.4,18.6)]; TG=[6.38]
    PP=list(range(84,103)); PP=PP+PP[::-1]
    def MAP(n): 
        if n<18: return n+26
        if n<44: return n-18
        if 144<=n<186: return PP[(n-144)%len(PP)]
        return min(n+(0 if n<186 else 2),199)
    RONF=[(1.95,.7),(4.05,.8),(5.15,.95),(18.7,.8)]
else:
    DUR=30.2; NOME='furto1911'; SAT=.45; X=.5; W_=lambda t:t+.6 if t>8.3 else t
    TAG=[(0,'CAM 01  SALA DELLA GIOCONDA'),(6.4-X,'CAM 02  SCALETTA'),(18.6-X,'CAM 01  SALA DELLA GIOCONDA')]; ORA0=7*3600+21*60; DATA='LUN 21-08-1911'; VERO='RICOSTRUZIONE ANIMATA'
    Z='LA GIOCONDA'; U='IL CUSTODE'
    CAP=[(0,1.8,'Lunedì. Finalmente sola.',Z),(1.8,3.7,'Ehi! Giù le mani!',Z),(3.7,5.9,'Mi porta via… e nessuno dice niente?',Z),(5.9,7.5,'Addio, cornice mia.',Z),(7.5,9.0,'Sotto il camice?! Almeno è pulito?',Z),(9.0,11.3,'Ah! La porta è chiusa. Ben ti sta.',Z),(11.3,13.6,'Ha smontato il pomello. Un genio.',Z),(13.6,15.8,'Arriva qualcuno! Sono salva!',Z),(15.9,18.1,'…Gli ha aperto. Grazie tante, eh.',Z),(18.1,20.1,'Martedì. Se ne saranno accorti?',Z),(20.2,22.5,'«Tranquillo, sarà dal fotografo.»',U),(22.6,24.9,'DAL FOTOGRAFO?!',Z),(25.0,27.2,'Mi hanno ritrovata dopo due anni.',Z),(27.2,29.6,'E ancora mi chiedete perché sorrido.',Z)]
    CAP=[(W_(a),W_(b),c,d) for a,b,c,d in CAP]; TAG=[(W_(a),b) for a,b in TAG]
    ZOOM=[]; TG=[5.9,7.38,W_(8.36),W_(18.1),W_(25.0)]; RONF=[]
    def MAP(n):
        if n<12: return 8+n*9//12
        if n>=83: n=83 if n<89 else n-6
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
def bil(c,s,z,mw,ff):
    L=wrap(c,s,z,mw,ff); n=len(L)
    while n>1 and mw>300:
        mw-=20; M=wrap(c,s,z,mw,ff)
        if len(M)>n: break
        L=M
    return L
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
        if t>=25.6: da='GENNAIO 1914'; o=None
        elif t>=18.7: da='MAR 22-08-1911'; o=int(9*3600+4*60+t-18.7)
        elif t>=5.9: o=int(7*3600+29*60+t)
    f=lambda s,x,y,z,al='l',h='#ffffff':txt(c,s,x,y,z,h,f=M,al=al,st='#101010',sw=5)
    f(tg,60,196,34); f(da+('' if o is None else '  %02d:%02d:%02d'%(o//3600,o//60%60,o%60)),60,244,34)
    if t%1<.6: c.arc(905,184,12,0,7); col(c,'#ff3b30'); c.fill()
    f('REC',928,196,34)
    if any(x<=t<y for x,y in ZOOM): f('ZOOM x4',60,292,34)
    f(VERO,60,1490,28); firma(c,W,60,86)
    for x,g_ in RONF:
        if x<=t<x+1.15 and not 5.98<=t<18:
            u=(t-x)/1.15; c.save(); c.translate(330+70*u,900-120*u); c.rotate(-.12+.06*math.sin(t*9)); txt(c,'RONF',0,0,62+34*g_*min(1,u*3),'#ffffff',st='#14161f',sw=16,a=min(1,(1-u)*4)); c.restore()
    for x,y,s,chi in CAP:
        if x<=t<y:
            z=78; urlo=s.isupper(); z=104 if urlo else z; ff='Fraunces'; L=bil(c,s,z,880,ff); lh=z*1.2; h=len(L)*lh+52; w=max(wid(c,l) for l in L)+84 if font(c,ff,z) is None else 0
            p=.86+.14*back((t-x)/.16); sh=9*math.sin(t*70)*max(0,1-(t-x)/.7) if urlo else 0
            scuro=chi==U; bg,fg='#1f2430' if scuro else '#fff3d9','#ffffff' if scuro else '#2a1a12'
            c.save(); c.translate(540+sh,345); c.scale(p,p); rr(c,-w/2,0,w,h,34); col(c,bg); c.fill()
            k=-1 if scuro and Q=='a' else 1; c.move_to(70*k,h-4); c.line_to(130*k,h+42); c.line_to(140*k,h-4); c.close_path(); col(c,bg); c.fill()
            font(c,'Inter ExtraBold',32); tw=wid(c,chi)+40; rr(c,-w/2+26,-34,tw,56,28); col(c,'#c8402f' if not scuro else '#6b7488'); c.fill(); txt(c,chi,-w/2+46,6,32,'#ffffff',al='l')
            for j,l in enumerate(L): txt(c,l,0,26+lh*(j+.76),z,fg,f=ff)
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
def ronfa(f):
    d=1.0; t=np.arange(int(d*SR))/SR; fr=62+14*np.sin(np.pi*t/d); ph=np.cumsum(fr)/SR; x=sum(np.sin(2*np.pi*ph*k)/k**.8 for k in range(1,9)); am=.55+.45*np.sin(2*np.pi*np.cumsum(21+4*np.sin(t*4))/SR); x=lp((x*am).astype(np.float32),650); x/=np.abs(x).max(); return (x*np.sin(np.pi*t/d)**1.3*f).astype(np.float32)
def nota(f0,d=.5,g=.3): t=np.arange(int(d*SR))/SR; return (g*(np.sin(2*np.pi*f0*t)+.4*np.sin(4*np.pi*f0*t))*np.exp(-t*7)).astype(np.float32)
PAUSE=[]
if Q=='a':
    for t0,g in ((.35,.6),(1.95,.75),(4.15,.85),(5.2,.95),(6.25,1.),(18.65,.85)): metti(t0,ronfa(g),.8)
    metti(6.85,sfx('pop'),1.); metti(10.75,sfx('pop'),.8); PAUSE=[(10.45,12.35)]; metti(12.45,nota(880,.6),.5)
else:
    metti(2.4,sfx('pop'),.8); metti(12.05,sfx('pop'),1.); metti(16.7,sfx('thud'),.6); metti(17.7,sfx('ding'),1.2); PAUSE=[(16.35,17.6),(22.95,23.9)]; metti(23.2,sfx('thud'),1.1); metti(25.6,sfx('ding'),1.)
def musica(path,ss,out):
    r=subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-t',str(DUR),'-i',path,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True)
    m=np.frombuffer(r.stdout,np.float32).reshape(-1,2)[:N].copy(); m=np.pad(m,((0,N-len(m)),(0,0))); m*=.11/np.sqrt(np.mean(m**2)); g=np.ones(N,np.float32); f=int(.12*SR)
    for a_,b_ in PAUSE: i,j=int(a_*SR),int(b_*SR); g[i:j]=0; g[i-f:i]=np.linspace(1,0,f); g[j:j+f//3]=np.linspace(0,1,f//3)
    env=np.abs(A); k=int(.12*SR); cs=np.cumsum(np.pad(env,(k,0))); env=(cs[k:]-cs[:-k])/k; g*=1-.45*np.clip(env/.06,0,1)
    f=int(.35*SR); g[-f:]*=np.linspace(1,.2,f); y=m*g[:,None]+A[:,None]*.75; y.astype(np.float32).tofile('t.raw')
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','t.raw','-af','loudnorm=I=-14:TP=-2:LRA=7,alimiter=limit=.75:level=false','-ar','48000',out],check=True)
RY='/home/claude/reel-alloradillo/brani_yt/'; RM='/home/claude/reel-alloradillo/brani/'
YT,ME=((RY+'Candy Apple Town.mp3',0),(RM+'sitcom.m4a',16.5)) if Q=='a' else ((RY+'Evil Bodega.mp3',7.5),(RM+'quirky_bossa_vocals.m4a',0))
if sys.argv[2]=='s': stills(draw,[float(x) for x in sys.argv[3:]],W,H,'p.jpg',.3)
else:
    A.astype(np.float32).tofile('t.raw'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','t.raw','-ac','2',NOME+'_effetti.wav'],check=True)
    musica(*YT,NOME+'.wav'); musica(*ME,NOME+'_meta.wav')
    _P=subprocess.Popen
    def P(a,**k): return _P([('27' if x=='19' else x) for x in a[:-1]]+(['-maxrate','9M','-bufsize','14M'] if 'rawvideo' in a else [])+a[-1:],**k)
    subprocess.Popen=P; render(draw,DUR,W,H,NOME+'_v.mp4',NOME+'.wav')

    for k in('_meta','_effetti'): subprocess.run(['ffmpeg','-v','error','-y','-i',NOME+'_v.mp4','-i',NOME+k+'.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-ar','44100' if k=='_meta' else '48000','-b:a','192k','-shortest','-movflags','+faststart',NOME+k+'.mp4'],check=True)
