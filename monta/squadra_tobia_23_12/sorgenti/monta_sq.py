"""La squadra di Tobia. python3 monta_sq.py tempi | foto PIATT t… | PIATT USCITA.mp4"""
import sys,re,json,os,subprocess,difflib
arg=sys.argv[1:];src=open('/tmp/cv/monta.py').read().split('if chi=="cruci":')[0].replace('chi,piatt=sys.argv[1:3];','')
exec(src)
VD='/tmp/squad';C0=json.load(open(VD+'/controllo.json'));P={p['id']:p['testo'] for p in json.load(open('/home/claude/alloradillo-video-guide/monta/voci_gemini/tobia_squadra.json'))['pezzi']}
nz=lambda s:re.sub(r'\W','',s.lower())
def istanti(k):
    ctl=C0[k]['parole'];w=P[k].split();b=[nz(x[0]) for x in ctl];a=[nz(x) for x in w];tm=[None]*len(w)
    for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for q in range(m.size):tm[m.a+q]=ctl[m.b+q][1]
    if tm[0] is None:tm[0]=ctl[0][1]
    if tm[-1] is None:tm[-1]=max(ctl[-1][1],0)
    for i in range(len(w)):
        if tm[i] is None:
            j=i
            while tm[j] is None:j+=1
            tm[i]=tm[i-1]+(tm[j]-tm[i-1])/(j-i+1)
    return w,tm,ctl[-1][2]
I={k:istanti(k) for k in P}
def q_(k,parola,n=1):
    w,tm,_=I[k]
    for x,t in zip(w,tm):
        if nz(x)==nz(parola):
            n-=1
            if n==0:return t
    raise SystemExit((k,parola,w))
if arg[0]=='tempi':
    D={};t=.15;pausa={'q1':.35,'q2':.35,'q3':.35,'q4':.35,'q5':.3,'q6':.35,'q7':.3,'q8':0}
    for k in P:D[k]=t;t+=I[k][2]+pausa[k]
    S=dict(D);S.update(manca=D['q1']+q_('q1','le'),scarpe=D['q2']+q_('q2','Le',1)-.1,guida=D['q3']+q_('q3',"quarant'anni")-.05,svamp=D['q3']+q_('q3','Sembra')-.1,sembra=D['q3']+q_('q3','Sembra',2)-.1,chiavi=D['q4']+q_('q4','chiavi')-.35,porta=D['q4']+q_('q4','Prima')-.1,pista=D['q5']+q_('q5','segue')-.1,pranzo=D['q5']+q_('q5','Soprattutto')+.7,fir=D['q6']+q_('q6','Firenze'),ven=D['q6']+q_('q6','Venezia'),sess=D['q6']+q_('q6','Sessanta'),libro=D['q8']+q_('q8','Il',2)-.15)
    S['pop']=[D['q2']+.05,D['q3']+.05,D['q4']+.05,D['q5']+.05,999];S['fine']=D['q8']+I['q8'][2]+2.2;json.dump(S,open('tempi3.json','w'),indent=1);print(S);sys.exit()
S=json.load(open('tempi3.json'));FINE=S['fine'];DIR='f_squadra'
RIGHE=[]
for k in P:
    w,tm,fi=I[k];c=[]
    for i,x in enumerate(w):
        c.append(i);n=' '.join(w[q] for q in c)
        if x[-1] in '.?!:' or len(n)>52 or i==len(w)-1:RIGHE.append([S[k]+tm[c[0]],S[k]+fi+.25,n,[S[k]+tm[q] for q in c]]);c=[]
for a,b in zip(RIGHE,RIGHE[1:]):a[1]=min(a[1],b[0])
W1=lambda k,p,n=1:S[k]+q_(k,p,n)
def fin(b,t,a,z,o,cx,cy):
    if a<=t<z:metti(b,o,cx,cy,min(1,(t-a)/.1,(z-t)/.1),1+.3*(1-es((t-a)/.2)))
def scritte(b,t):
    for a,z,s,q in RIGHE:
        if a<=t<z and t<S['libro']:
            n=sum(t>=x-.05 for x in q);n=n+1 if t>q[-1]+.4 else max(1,n);metti(b,karaoke(s,n,56,860),W/2,1560)
    T=lambda r,s=120,c=G:titolo(r if isinstance(r,tuple) else (r,),s,c)
    fin(b,t,-.3,S['manca']-.1,T(('CERCASI','DETECTIVE'),170),W/2,360)
    for k,z,s in(('q2',W1('q2','Nota'),'TOBIA'),('q3',S['guida'],'MAMMA ADA'),('q4',S['chiavi']+.15,'BLANKA'),('q5',S['pista'],'SPACCO')):fin(b,t,S[k]+.05,z,T(s,200,C),W/2,205)
    fin(b,t,S['manca'],S['q2']-.15,T(("MANCA","QUALCUNO"),170),W/2,360)
    fin(b,t,W1('q2','Nota'),W1('q2','conta'),T('NOTA TUTTO',135),W/2,190);fin(b,t,W1('q2','conta'),W1('q2','e'),T('CONTA TUTTO',135),W/2,190);fin(b,t,W1('q2','e'),S['scarpe'],T('NON SA MENTIRE',135),W/2,190)
    fin(b,t,S['scarpe']+.1,S['scarpe']+1.9,T('SCALZO',210),W/2,230)
    fin(b,t,S['guida']+.1,S['svamp'],T(('40 ANNI','DA GUIDA'),150),W/2,270);fin(b,t,S['svamp']+.1,S['sembra'],T('SVAMPITA?',160),W/2,200)
    fin(b,t,S['chiavi']+.2,S['porta'],T('CACCIATRICE DI CHIAVI',125),W/2,190)
    fin(b,t,W1('q4','porta')-.3,S['q5']-.15,T('CLIC.',170),W/2,230)
    fin(b,t,S['pista']+.1,S['pranzo'],T('SEGUE OGNI PISTA',135),W/2,190);fin(b,t,S['pranzo']+.1,S['q6']-.12,T('ANCHE IL PRANZO',135),W/2,190)
    for a,z,s in((S['q6'],S['fir'],'ROMA'),(S['fir'],S['ven'],'FIRENZE'),(S['ven'],S['sess'],'VENEZIA')):fin(b,t,a-.05,z-.03,T(s,250,C),W/2,300)
    fin(b,t,S['sess']+.15,S['q7']-.12,T('60 CASI',300),W/2,900)
    fin(b,t,S['q7']+.1,S['q8']-.12,T('UN POSTO VUOTO',140),W/2,190)
    a=W1('q8','sei')-.05;fin(b,t,a,S['libro']+.02,T(('SEI','TU'),420),W/2,860)
    q=t-S['libro']
    if q>.3:
        entra(b,T(('IL POSTO VUOTO','È IL TUO'),130),215,q-.3)
        L={"fb":"Primo caso gratis: link nel primo commento","yt":"Primo caso gratis: link in descrizione","tt":"Primo caso gratis: cerca Alloradillo"}[piatt]
        if q>1:entra(b,pillola(L,40),1690,q-1)
def rms(x):return np.sqrt(np.mean(x**2)+1e-12)
def audio():
    m=np.zeros(int((FINE+.3)*SR),np.float32);v=np.zeros_like(m)
    def a(x,t,g=1.,z=None):
        z=m if z is None else z;i=max(0,int(t*SR));j=min(len(z),i+len(x));z[i:j]+=x[:max(0,j-i)]*g
    for k in P:a(leggi(f'{VD}/{k}.flac'),S[k],1.,v)
    for t in(S['q2'],S['q3'],S['q4'],S['q5']):a(fru(.5,.4),t-.35);a(colpo(.6),t+.05);a(pop(420,.3),t+.12);a(carillon(784,.1),t+.2)
    for t in(S['scarpe'],S['guida'],S['porta'],S['pista'],S['q6']-.1,S['fir'],S['ven']):a(fru(.35,.32),t-.17);a(tac(700,.08,.35),t)
    a(colpo(.5),S['manca']);a(carillon(622,.16),S['manca']+.05);a(colpo(.55),S['sembra']+.05)
    for i in range(16):a(tac(2600+rg.random()*2200,.12,.13),S['chiavi']+.1+i*.075+rg.random()*.05)
    c=W1('q4','porta')-.3;a(tac(1500,.05,.8),c);a(tac(500,.12,.7),c+.09)
    for i in range(9):a(tac(420+rg.random()*200,.05,.22),S['pista']+.2+i*.17)
    for i in range(30):a(tac(600+i*30,.07,.2),S['sess']-.05+i*.035)
    a(colpo(.8),S['sess']+.15);a(fru(1.3,.5),S['libro']-1.2);a(colpo(1.),W1('q8','sei')-.05);a(colpo(.9),S['libro']+.5)
    for i,f in enumerate((523,659,784,1047)):a(carillon(f,.2),S['libro']+.55+i*.11)
    b={"yt":"/home/claude/reel-alloradillo/brani_yt/Running Errands.mp3","fb":"/home/claude/reel-alloradillo/brani/cup_of_fun.m4a","tt":None}[piatt];out=v+m*.7
    if b:
        u=np.resize(leggi(b),len(m)).copy();u/=rms(u);e=np.sqrt(np.convolve(v**2,np.ones(9600)/9600,"same"));e=np.clip(e/.05,0,1);z=np.linspace(1,0,int(.8*SR));g=.1*(1-.6*e);g[-len(z):]*=z
        i,j=int((S['q7']-.1)*SR),int((W1('q8','sei')-.05)*SR);g[i:j]*=.25;out=out+u*g
    return out
if arg[0]=='foto':
    piatt=arg[1]
    for t in map(float,arg[2:]):
        b=np.asarray(Image.open(f"{DIR}/{int(t*30):05d}.jpg").convert("RGB")).copy();scritte(b,t);Image.fromarray(b).save(f"p_sq_{t:05.2f}.jpg",quality=88)
    sys.exit()
piatt,OUT=arg;x=audio();NF=int(FINE*30);x=x[:int(NF/30*SR)]
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ac","2","-ar","44100",OUT+".wav"],input=x.astype(np.float32).tobytes(),check=True)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",OUT+".wav","-c:v","libx264","-preset","medium","-crf","20","-maxrate","7M","-bufsize","14M","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
for n in range(NF):
    b=cv2.cvtColor(cv2.imread(f"{DIR}/{n:05d}.jpg"),cv2.COLOR_BGR2RGB);scritte(b,n/30);p.stdin.write(b.tobytes())
p.stdin.close();p.wait();os.remove(OUT+".wav");print("fatto",OUT,round(NF/30,2))
