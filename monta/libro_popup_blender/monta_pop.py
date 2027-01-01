"""Libro pop-up: scritte e suono sopra i fotogrammi di Blender. python3 monta_pop.py foto CARTELLA t… | CARTELLA USCITA.mp4"""
import sys,json,re,difflib,os
import subprocess
arg=sys.argv[1:];sys.argv=['x','pop','x'];exec(open('/tmp/cv/monta.py').read().split('if chi=="cruci":')[0])
from scipy.signal import butter,sosfilt
Q='/tmp/pop/';T_=json.load(open(Q+'tempi.json'));B0,B1,FINE=T_['buio'],T_['luce'],T_['fine'];VIA=B0+.66*(B1-B0)
C0=json.load(open(Q+'voci/controllo.json'));P={}
for n in('tobia_popup','tobia_popup_b'):
    for p in json.load(open(f'/home/claude/alloradillo-video-guide/monta/voci_gemini/{n}.json'))['pezzi']:P[p['id']]=p['testo']
IN={'p1':.12,'p2':4.4,'p3':11.75,'p4':14.75,'p5b':19.75}
if not os.path.exists(Q+'voci/controllo_a.json'):
    import subprocess as sp
    a=json.loads(sp.check_output(['git','-C','/home/claude/alloradillo-video-guide','show','origin/voci-tobia_popup:controllo.json']));json.dump({**a,**C0},open(Q+'voci/controllo_a.json','w'))
C0=json.load(open(Q+'voci/controllo_a.json'))
nz=lambda s:re.sub(r'\W','',s.lower());RIGHE=[]
for k in IN:
    ct=C0[k]['parole'];w=P[k].split();tm=[None]*len(w)
    for m in difflib.SequenceMatcher(None,[nz(x) for x in w],[nz(x[0]) for x in ct],autojunk=False).get_matching_blocks():
        for q in range(m.size):tm[m.a+q]=ct[m.b+q][1]
    if tm[0] is None:tm[0]=ct[0][1]
    if tm[-1] is None:tm[-1]=ct[-1][1]
    for i in range(len(w)):
        if tm[i] is None:
            j=i
            while tm[j] is None:j+=1
            tm[i]=tm[i-1]+(tm[j]-tm[i-1])/(j-i+1)
    c=[]
    for i,x in enumerate(w):
        c.append(i)
        if x[-1] in '.?!' or i==len(w)-1:RIGHE.append([IN[k]+tm[c[0]]-.05,IN[k]+(tm[i+1] if i<len(w)-1 else ct[-1][2]+.45)-.05,' '.join(w[q] for q in c),[IN[k]+tm[q] for q in c]]);c=[]
par=lambda k,p:next(t for a,z,s,q in RIGHE for x,t in zip(s.split(),q) if nz(x)==p and IN[k]<=t)
QU,TU=par('p4','quattro'),par('p5b','e')
mix_=lambda a,b,k:a+(b-a)*k
@lru_cache(400)
def sotto(t,n,s,wmax):
    # frase intera subito visibile, parola detta in giallo: niente riquadri mezzi vuoti (giudici 24/12)
    f=F(SB,s);R=[];c=[]
    for p in t.split():
        if c and mis.textlength(' '.join(c+[p]),font=f)>wmax:R.append(c);c=[]
        c.append(p)
    R.append(c);lh=int(s*1.24);im=Image.new('RGBA',(W,lh*len(R)+44),(0,0,0,0));d=ImageDraw.Draw(im);w=max(mis.textlength(' '.join(q),font=f) for q in R);d.rounded_rectangle([W/2-w/2-30,0,W/2+w/2+30,lh*len(R)+43],26,fill=(8,8,10,205));k=0
    for i,q in enumerate(R):
        x=W/2-mis.textlength(' '.join(q),font=f)/2
        for p in q:
            k+=1;d.text((x,22+i*lh+lh/2),p,font=f,fill=G if k==n else C if k<n else (190,186,178,255),anchor='lm');x+=mis.textlength(p+' ',font=f)
    return np.asarray(im)
APRE=.8   # primo fotogramma = la stanza con la sfida (giudice cieco 1/1/2027: 8 contro 6 e 3), poi il libro si apre
def fotogramma(D,n):
    if n/30>=APRE:return cv2.cvtColor(cv2.imread(f'{D}/{n:05d}.jpg'),cv2.COLOR_BGR2RGB)
    b=cv2.cvtColor(cv2.imread(f'{D}/{225+n:05d}.jpg'),cv2.COLOR_BGR2RGB);k=1.12+.03*n/24;h,w=b.shape[:2];M=np.float32([[k,0,-w*(k-1)/2],[0,k,-h*(k-1)*.55]]);return cv2.warpAffine(b,M,(w,h),flags=cv2.INTER_CUBIC)
def scritte(b,t):
    for a,z,s,q in RIGHE:
        if a<=t<z and t>=APRE:metti(b,sotto(s,max(1,sum(t>=x-.05 for x in q)),52,760),W/2,mix_(mix_(1640,872,es((t-1.2)/.8)),1420,es((t-12.98)/.01)*(t<14.6)),min(1,(t-a)/.08))
    r=VIA-t;a0=VIA-10
    if 1.75<=t<VIA:
        n=min(10,int(np.ceil(r)));fr=1-(r%1);R=92;d=np.zeros((240,240,4),np.uint8);cv2.circle(d,(120,120),R,(14,12,12,225),-1,cv2.LINE_AA);cv2.ellipse(d,(120,120),(R,R),-90,0,360*max(0,min(1,r/10)),(255,204,0,255),13,cv2.LINE_AA)
        k=min(1,(t-1.75)/.15);metti(b,d,W/2,335,k);metti(b,titolo((str(n),),104,C if n>3 else G),W/2,331,k,1+.22*(1-es(fr/.25)) if t>2 else 1)
    if t<APRE:metti(b,titolo(("HAI 10 SECONDI",),138,G),W/2,872,1)
    elif t<1.7:metti(b,titolo(("HAI 10 SECONDI","MEMORIZZA TUTTO"),118,G),W/2,250,min(1,(1.7-t)/.12))
    if QU<=t<TU-.1:entra(b,titolo(("4 COSE CAMBIATE",),104,G),335,t-QU+.02)
    if TU<=t<T_['chiudi']:entra(b,titolo(("LE TROVI TUTTE?",),104,G),335,t-TU+.02)
    q=t-T_['chiudi']-.75
    if q>0:metti(b,pillola("60 gialli da giocare: cerca Alloradillo",40),W/2,1740,min(1,q/.12)*min(1,(FINE-t)/.1))
rms=lambda x:np.sqrt(np.mean(x**2)+1e-12)
def corda(f,d=1.1,v=.3,sm=.5):
    N=int(SR/f);u=rg.uniform(-1,1,N);u=np.convolve(u,np.ones(9)/9,'same');o=np.empty(int(d*SR));
    for i in range(0,len(o),N):
        m=min(N,len(o)-i);o[i:i+m]=u[:m];u=(sm*u+(1-sm)*np.roll(u,1))*.985
    return (o/np.abs(o).max()*np.minimum(1,np.arange(len(o))/60)*np.exp(-tt(d)[:len(o)]*2.4)*v).astype(np.float32)
def filt(x,lo,hi):return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x).astype(np.float32)
def fruscio(d,lo,hi,v,sc=60):
    n=filt(rg.normal(0,1,int(d*SR)),lo,hi);e=np.interp(np.arange(len(n)),np.linspace(0,len(n),int(d*sc)+2),rg.random(int(d*sc)+2)**2.2);x=n*e*np.sin(np.pi*tt(d)[:len(n)]/d)**.6;return x/np.abs(x).max()*v
def cigolio(d,f0,f1,v):
    x=tt(d);f=np.linspace(f0,f1,len(x))*(1+.05*np.sin(2*np.pi*7*x));ph=np.cumsum(f)/SR;s=np.sign(np.sin(2*np.pi*ph))*(rg.random(len(x))*.3+.7);s=filt(s,350,2600)*np.sin(np.pi*x/d)**.8;return s/np.abs(s).max()*v
def audio():
    N=int((FINE+.2)*SR);m=np.zeros(N,np.float32);v=np.zeros_like(m);mu=np.zeros_like(m)
    def a(x,t,g=1.,z=None):
        z=m if z is None else z;i=max(0,int(t*SR));j=min(N,i+len(x));z[i:j]+=x[:max(0,j-i)]*g
    for k in IN:a(leggi(f'{Q}voci/{k}.flac'),IN[k],1.,v)
    a(fruscio(1.7,500,6500,.34),.3);a(cigolio(.9,150,230,.05),.45)
    for i,t in enumerate((1.75,1.82,1.88,1.95,2.0,2.06)):a(tac(420+60*i,.08,.3),t)
    a(colpo(.35),2.02)
    for n in range(10,0,-1):
        t=VIA-n
        if t>2.2:a(tac(2300 if n%2 else 1800,.05,.16 if n>3 else .34),t)
    clic=lambda t:(a(tac(1500,.05,.7),t),a(tac(480,.1,.6),t+.05))
    clic(B0);clic(B1)
    for i in range(4):a(filt(colpo(.5),50,420),B0+.22+i*.2,.75)       # passi
    a(tac(2600,.04,.3),B0+.36);a(cigolio(.45,260,420,.13),VIA-.05)      # torcia, finestra
    for i in range(9):a(carillon(2300+rg.random()*1900,.045),VIA-.15+i*.035) # chiave
    for i in range(3):a(fruscio(.13,900,5200,.33,90),VIA+.12+i*.18)           # il cane mangia
    a(fru(.7,.22),B1+.25);a(colpo(.45),IN['p3']+C0['p3']['parole'][0][1]);a(fru(.8,.2),T_['z2'])
    for i,f in enumerate((523,622,784,1047)):a(carillon(f,.11),QU+i*.08)
    a(carillon(784,.12),TU);a(carillon(1047,.12),TU+.12)
    a(fruscio(1.3,500,6000,.3),T_['chiudi']+.1);a(colpo(.7),FINE-.32);a(tac(300,.12,.5),FINE-.32)
    # musica nostra: pizzicato da mistero, si ferma al buio
    bt=60/104/2;nota=lambda s:110*2**(s/12);B=[0,None,7,None,3,None,7,8,7,None,3,None,2,None,-1,None];A=[None,None,24,None,None,27,None,None,None,26,None,None,23,None,None,None]
    for t0,t1 in((.3,B0-.1),(14.75,T_['chiudi']+.4)):
        i=0
        while t0+i*bt<t1:
            t=t0+i*bt
            if B[i%16] is not None:a(corda(nota(B[i%16]),1.2,.34),t,1,mu)
            if A[i%16] is not None and i>=16*(t0<1):a(corda(nota(A[i%16]),.8,.17),t,1,mu)
            i+=1
    e=np.sqrt(np.convolve(v**2,np.ones(9600)/9600,'same'));e=np.clip(e/.05,0,1)
    r=int(.031*SR);wet=np.zeros_like(m)
    for d,g in((.031,.22),(.047,.17),(.071,.12),(.113,.08)):q=int(d*SR);wet[q:]+=(m+mu*.6)[:-q]*g
    ar=filt(rg.normal(0,1,N),80,500);ar=ar/rms(ar)*.0025
    return v+(m*.75+wet)*(1-.25*e)+mu*.55*(1-.5*e)+ar
if __name__=='__main__':
    if arg[0]=='foto':
        for t in map(float,arg[2:]):
            b=np.asarray(Image.open(f'{arg[1]}/{int(t*30):05d}.jpg').convert('RGB')).copy();scritte(b,t);Image.fromarray(b).save(f'{Q}p_{t:05.2f}.jpg',quality=88)
        sys.exit()
    D,OUT=arg;NF=int(FINE*30);x=audio()[:int(NF/30*SR)]
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ac","2","-ar","44100",OUT+".wav"],input=x.astype(np.float32).tobytes(),check=True)
    if D=='solo':sys.exit()
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",OUT+".wav","-c:v","libx264","-preset","slow","-crf","18","-maxrate","12M","-bufsize","24M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-shortest",OUT],stdin=subprocess.PIPE)
    for n in range(NF):
        b=fotogramma(D,n).copy();scritte(b,n/30);p.stdin.write(b.tobytes())
    p.stdin.close();p.wait();os.remove(OUT+".wav");print("fatto",OUT,round(NF/30,2))
