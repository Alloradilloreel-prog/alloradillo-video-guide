"""Video lungo 16:9: fotogrammi + scritte + audio. python3 monta_lungo.py foto t1 t2…  |  python3 monta_lungo.py USCITA.mp4"""
import sys,re,json,os,subprocess,difflib
arg=sys.argv[1:];sorg=open('/tmp/cv/monta.py').read().split('if chi=="cruci":')[0].replace('chi,piatt=sys.argv[1:3];W,H,SR=1080,1920,48000','W,H,SR=1920,1080,48000').replace('>930','>1700').replace('wmax=860','wmax=1420')
exec(sorg)
S=json.load(open('tempi2.json'));FINE=S['fine'];DIR='f_lungo2';P=[p[0] for p in S['piano']];T1,T2,T3,T4=P[1:5];T5=T4+40.7
A={k:v+T4 for k,v in dict(merc=3.1,ciro=5.6,barb=8.1,aldo=11.9333,bea=16.5,elio=22.2,dom=26.8667,conto=30.1,stop=34.1,tob=34.4333).items()}
V=dict(S['voci']);cart={'s1':'/tmp/lungob','s2':'/tmp/lungob','f1':'/tmp/lungoc'};file=lambda k:f"{cart.get(k,'/tmp/lungo')}/{k}.flac"
testi={'l0':"Tre gialli da risolvere a mente. Quanti ne indovini, prima che finisca il tempo?"}
for f in('tobia_lungo','tobia_lungo_b'):
    for p in json.load(open(f'/home/claude/alloradillo-video-guide/monta/voci_gemini/{f}.json'))['pezzi']:testi[p['id']]=p['testo']
# frasi con i tempi veri delle parole
nz=lambda s:re.sub(r'\W','',s.lower())
RIGHE=[] # (inizio, fine, testo, [istanti])
for k,t0 in S['voci']:
    ctl=json.load(open(cart.get(k,'/tmp/lungo')+'/controllo.json'))[k]['parole'];w=testi[k].split();b=[nz(x[0]) for x in ctl];a=[nz(x) for x in w];tm=[None]*len(w)
    for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for q in range(m.size):tm[m.a+q]=ctl[m.b+q][1]
    if tm[0] is None:tm[0]=ctl[0][1]
    if tm[-1] is None:tm[-1]=ctl[-1][1]
    i=0
    while i<len(w):
        if tm[i] is None:
            j=i
            while tm[j] is None:j+=1
            for q in range(i,j):tm[q]=tm[i-1]+(tm[j]-tm[i-1])*(q-i+1)/(j-i+1)
        i+=1
    c=[]
    for i,x in enumerate(w):
        c.append(i)
        n=' '.join(w[q] for q in c)
        if x[-1] in '.?!' or (x[-1] in ',:' and len(n)>38) or len(n)>62:RIGHE.append([t0+tm[c[0]],None,n,[t0+tm[q] for q in c]]);c=[]
    if c:RIGHE.append([t0+tm[c[0]],None,' '.join(w[q] for q in c),[t0+tm[q] for q in c]])
    RIGHE[-1][1]=t0+ctl[-1][2]+.5
for i,r in enumerate(RIGHE):
    if r[1] is None:r[1]=RIGHE[i+1][0]
FR=[("aldo","«Ma come si permette? Alle dieci in punto ero al bar! Chieda pure!»",A["aldo"]+.25,A["bea"]-.1),("bea","«Io… io dalle dieci alle dieci e un quarto sono rimasta seduta al bar. Lo giuro.»",A["bea"]+.25,A["elio"]-.1),("elio","«Senta, alle dieci e cinque ero al bar a pagare il caffè. Ho fretta.»",A["elio"]+.25,A["dom"]-.1)]
def fine_(t,a,b,o,cx,cy,k=1):
    if a<=t<b:metti(img,o,cx,cy,min(1,(t-a)/.12,(b-t)/.12)*k,1+.2*(1-es((t-a)/.22)))
def scritte(b,t):
    global img;img=b;Y=1012
    for a,z,s,q in RIGHE:
        if a-.05<=t<z:
            n=sum(t>=x-.05 for x in q)
            if t>q[-1]+.45:n=len(q)+1
            metti(b,karaoke(s,max(1,n),46,1500),W/2,Y)
    # aperture
    fine_(t,2.55,T1,titolo(("QUANTI NE RISOLVI?",),130,G),W/2,130)
    for T,n,tit,sot in((T1,1,"IL FANALE SPARITO","ROMA · CICLOFFICINA DI REMO"),(T2,2,"IL DITALE D’ARGENTO","FIRENZE · SARTORIA DI COSTUMI")):
        fine_(t,T+.3,T+5.2,titolo((f"CASO {n}  ·  {tit}",),104,G),W/2,110);fine_(t,T+1.2,T+5.2,titolo((sot if n==1 else "",),54,C),W/2,215)
    fine_(t,T1+7.9,T1+13.2,titolo(("SPARITO!",),120,G),W/2,130);fine_(t,T1+13.9,T1+15.1,titolo(("E ANCHE LA CHIAVE",),104,G),W/2,130)
    fine_(t,T1+15.9,T1+21.7,titolo(("IN CORTILE DALLE 9:00 ALLE 9:40",),92,C),W/2,78)
    for a,z,s in((22.4,25.2,"POLSO DESTRO INGESSATO"),(25.9,30.6,"DUE MANI SANE, UNA BORSA GRANDE")):fine_(t,T1+a,T1+z,titolo((s,),92,C),W/2,78)
    fine_(t,T1+31,T1+32.6,titolo(("CHI HA PRESO IL FANALE?",),120,G),W/2,130)
    fine_(t,T2+6.2,T2+7.9,titolo(("SPARITO!",),120,G),1290,120)
    for i,(o,q) in enumerate((("10:00",9.5),("10:15",10.7),("10:30",12.3))):
        if T2+q<=t<T2+19:metti(b,titolo((o,),104,G),W/2+(i-1)*330,120,min(1,(t-T2-q)/.1),1+.25*(1-es((t-T2-q)/.22)))
    fine_(t,T2+14,T2+19,titolo(("TRE ORARI, TRE STANZE: UNA A TESTA",),62,C),W/2,225)
    # indizi che restano sullo schermo
    I=((21,"1. UGO È ARRIVATO PRIMA DI FOSCA"),(23.1,"2. CASSA = ORE 10:30"),(26,"3. FOSCA NON È ANDATA ALLA CASSA"),(28.4,"4. ORE 10:00 = VETRINA"))
    for i,(a,s) in enumerate(I):
        q=t-T2-a
        if q>0 and t<T2+42.7:metti(b,lista(s),W*(.27 if i%2==0 else .73),75+88*(i//2),min(1,q/.12))
    fine_(t,T2+31.4,T2+34.7,titolo(("CHI È ANDATO NEL RETRO?",),104,G),W/2,275)
    for a,d in S['conti']:
        q=t-a
        if 0<=q<d:
            n=d-int(q);k=q%1;y=170 if d==5 else 335;R=105
            o=np.zeros((260,260,4),np.uint8);cv2.circle(o,(130,130),R,(12,12,14,225),-1,cv2.LINE_AA);cv2.ellipse(o,(130,130),(R,R),-90,0,360*(1-q/d),(255,204,0,255),14,cv2.LINE_AA);cx=W/2 if d==5 else 1790;y=170 if d==5 else 320;metti(b,o,cx,y);metti(b,titolo((str(n),),140,G),cx,y,1,1+.2*(1-es(k*5)))
            metti(b,titolo(("METTI IN PAUSA SE TI SERVE TEMPO",),54,C),W/2,1035)
    fine_(t,T1+43,T1+45.9,pillola("Gioca il caso gratis: link in descrizione",50),W/2,120);fine_(t,T2+44.6,T2+48.5,pillola("Soluzione gratis sul sito: link in descrizione",50),W/2,120)
    fine_(t,T3+.4,T4,titolo(("CASO 3  ·  IL QUADRETTO",),110,G),W/2,110)
    # caso 3
    if T4<=t<T5:
        fine_(t,T4+.05,T4+1.45,titolo(("UN QUADRETTO SPARITO.",),130,C),W/2,130);fine_(t,T4+2.1,A["merc"],titolo(("NESSUNO MENTE.",),140,G),W/2,140)
        fine_(t,A["merc"],A["ciro"],titolo(("ROMA · CAMPO DE’ FIORI",),104,C),W/2,955)
        fine_(t,A["ciro"],A["barb"],titolo(("ORE 10:05 · BANCO DI CIRO",),104,G),W/2,955)
        if A["barb"]<=t<A["aldo"]:
            q=t-A["barb"];n=max(0,min(10,int((q-.15)/.125)+1)) if q>.15 else 0
            if n:metti(b,titolo((f"{n} PASS{'O' if n==1 else 'I'}",),130,G),W/2,140)
            dett(b,t,"Il ladro, alle 10:05, era al banco.",A["barb"]+.5,2.2,Y,56)
        for k,s,a,z in FR:
            if a-.25<=t<z+.1:dett(b,t,s,a,z-a-.2,Y-22,44)
        fine_(t,A["dom"],A["conto"],titolo(("CHI È IL LADRO?",),140,G),W/2,140)
        if A["conto"]<=t<A["stop"]:
            q=(t-A["conto"])/1.3333;n=3-int(q);o=np.zeros((260,260,4),np.uint8);cv2.circle(o,(130,130),105,(12,12,14,235),-1,cv2.LINE_AA);cv2.ellipse(o,(130,130),(105,105),-90,0,360*(1-(t-A["conto"])/4),(255,204,0,255),14,cv2.LINE_AA);metti(b,o,W/2,170);metti(b,titolo((str(n),),140,G),W/2,170,1,1+.2*(1-es((q%1)*5)));metti(b,titolo(("PENSACI…",),80,C),W/2,1035)
        if A["stop"]<=t<A["tob"]:b[:]=(226,38,28);entra(b,titolo(("STOP!",),330,C),H/2,t-A["stop"]+.05)
        if t>=A["tob"]:dett(b,t,"La soluzione? Eh no, non te la dico io! È nel libro…",A["tob"]+.2,5.2,Y,50)
    fine_(t,T5+.7,T5+2.6,titolo(("60 GIALLI DA GIOCARE",),118,G),W/2,95);fine_(t,T5+2.7,T5+6.9,titolo(("ROMA · FIRENZE · VENEZIA",),118,C),W/2,95)
    fine_(t,T5+7,FINE,titolo(("2 CASI GRATIS SUL SITO",),118,G),W/2,95)
    if t>T5+9.8:entra(b,pillola("Link in descrizione",50),205,t-T5-9.8)
@lru_cache(20)
def lista(s):return pillola(s,44,(12,12,14,225),C)
def rms(x):return np.sqrt(np.mean(x**2)+1e-12)
def audio():
    m=np.zeros(int((FINE+.3)*SR),np.float32);voce=np.zeros_like(m);t1=np.zeros_like(m)
    def a(x,t,v=1.,z=None):
        z=m if z is None else z;i=max(0,int(t*SR));j=min(len(z),i+len(x));z[i:j]+=x[:j-i]*v
    x=leggi("/tmp/t1.wav");y=leggi("/tmp/t1.wav","highshelf=f=2600:g=6,equalizer=f=300:t=q:w=1:g=-2.5");i=int((A["tob"]-T4)*SR);e=int(40.7*SR);x[i:e]=y[i:e];x=x[:e];x[-2400:]*=np.linspace(1,0,2400);a(x,T4,1.,t1)
    for k,t0 in S['voci']:a(leggi(file(k)),t0,1.,voce)
    par=voce[np.abs(voce)>.02];rif=x[int(12*SR):int(26*SR)];rif=rif[np.abs(rif)>.02];voce*=rms(rif)/rms(par)
    for i in range(3):a(colpo(.5),.32+i*.28)
    for T in(T1,T2,T3,T4,T5):a(fru(.6,.3),T-.3)
    for t in(T1+7.8,T1+13.9,T2+6.1):a(fru(.5,.35),t);a(pop(700,.3),t+.05);a(carillon(988,.1),t+.1)
    for t in(T1+15.5,T1+22.1,T1+25.4,T2+8.45,T2+8.8,T2+9.15):a(tac(320,.14,.8),t);a(pop(180,.3),t)
    for t in(9.5,10.7,12.3):a(carillon(784,.12),T2+t)
    for t in(21,23.1,26,28.4):a(tac(1200,.08,.4),T2+t);a(carillon(660,.1),T2+t)
    for s,d in S['conti']:
        for i in range(d):a(tac(2100,.06,.55),s+i);a(tac(1500,.06,.3),s+i+.5);a(colpo(.25+.04*i),s+i)
        a(colpo(.7),s+d);a(carillon(523,.2),s+d)
    a(colpo(.9),T5+.65);a(carillon(784,.2),T5+.8);a(carillon(1047,.2),T5+.95)
    u=leggi("/home/claude/reel-alloradillo/brani_yt/"+MUS)
    def tratto(t0,t1_,da):
        z=np.resize(u,int((t1_-t0)*SR)).copy();z/=rms(z);n=int(.6*SR);z[:n]*=np.linspace(0,1,n);z[-n:]*=np.linspace(1,0,n);i=int(t0*SR);q=(voce+t1)[i:i+len(z)];e=np.sqrt(np.convolve(q**2,np.ones(9600)/9600,"same"));m[i:i+len(z)]+=z[:len(q)]*.06*(1-.55*np.clip(e/.05,0,1))
    tratto(0,FINE,0)
    return voce+m*.8+t1
MUS="Evil Bodega.mp3"
if arg[0]=='foto':
    for t in map(float,arg[1:]):
        b=np.asarray(Image.open(f"{DIR}/{int(t*30):05d}.jpg").convert("RGB")).copy();scritte(b,t);Image.fromarray(b).resize((640,360)).save(f"q_{t:06.2f}.jpg",quality=88)
    sys.exit()
OUT=arg[0];x=audio();NF=int(FINE*30);x=x[:int(NF/30*SR)]
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ac","2","-ar","48000",OUT+".wav"],input=x.astype(np.float32).tobytes(),check=True)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","30","-i","-","-i",OUT+".wav","-c:v","libx264","-preset","medium","-crf","21","-maxrate","5M","-bufsize","10M","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
for n in range(NF):
    b=cv2.cvtColor(cv2.imread(f"{DIR}/{n:05d}.jpg"),cv2.COLOR_BGR2RGB);scritte(b,n/30);p.stdin.write(b.tobytes())
p.stdin.close();p.wait();os.remove(OUT+".wav");print("fatto",OUT,NF/30)
