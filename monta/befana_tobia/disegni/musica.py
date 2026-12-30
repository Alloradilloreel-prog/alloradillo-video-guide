"""Colonna sonora originale (scritta per questo corto, nessun brano altrui) + rumori. -> musica.npy, rumori.npy a 48 kHz stereo"""
import mido,subprocess,numpy as np,random,json
SR=48000;FINE=79.0
from mido import Message,MidiFile,MidiTrack,MetaMessage
# strumenti GM: 45 pizzicato, 70 fagotto, 8 celesta, 48 archi, 9 glockenspiel, 71 clarinetto, 46 arpa, 43 contrabbasso, 60 corno, 47 timpani, 14 campane
CAN={'piz':(0,45),'fag':(1,70),'cel':(2,8),'arc':(3,48),'glo':(4,9),'cla':(5,71),'arp':(6,46),'cb':(7,43),'cor':(8,60),'tim':(10,47),'cam':(11,14),'fla':(12,73)}
EV=[]
def n(st,t,nota,dur,vel):EV.append((t,st,nota,dur,vel))
N={'C':0,'Cs':1,'D':2,'Ds':3,'E':4,'F':5,'Fs':6,'G':7,'Gs':8,'A':9,'As':10,'B':11}
def p(s):
    o=int(s[-1]);return N[s[:-1]]+12*(o+1)
b=60/104.
AC={'Am':('A2','E3',('A3','C4','E4')),'Dm':('D3','A2',('A3','D4','F4')),'E':('E2','B2',('Gs3','B3','E4')),'F':('F2','C3',('A3','C4','F4')),'Bb':('As2','F2',('As3','D4','F4')),'C':('C3','G2',('G3','C4','E4')),'G':('G2','D3',('G3','B3','D4'))}
def passo(t0,t1,giro,vel=58,misura=4):
    """pizzicato furtivo: basso e contrattempo"""
    k=0;t=t0
    while t<t1-.05:
        a,q,tri=AC[giro[(k//misura)%len(giro)]];j=k%misura
        if j==0:n('piz',t,p(a),.3,vel+14);n('cb',t,p(a)-0,.35,vel-6)
        elif j==2 and misura==4:n('piz',t,p(q),.3,vel+6)
        else:
            for x in tri:n('piz',t,p(x),.2,vel-10)
        k+=1;t+=b
def mel(st,t0,seq,vel=70,u=None):
    u=u or b;t=t0
    for x,d in seq:
        if x!='-':n(st,t,p(x),d*u*.86,vel+random.randint(-4,4))
        t+=d*u
    return t
random.seed(1)
# 0-6.8 apertura: celesta + passo furtivo
passo(.75,6.7,['Am','E','Am'],54)
mel('fag',.75,[('A2',1),('-',.5),('C3',.5),('E3',1),('Ds3',.5),('E3',.5),('-',1),('B2',.5),('D3',.5),('Gs3',1),('-',1),('A3',.5),('E3',.5),('C3',1)],62)
for t,x in((.05,'E6'),(.3,'C6'),(.55,'A5')):n('cel',t,p(x),.8,58)
# 6.8 porta: apertura calda, poi stop ironico
for x in('F4','A4','C5'):n('arp',6.85,p(x),1.4,54)
n('fag',9.9,p('C3'),.18,72);n('fag',10.12,p('B2'),.18,70);n('fag',10.32,p('A2'),.3,74)
# 10.5-17 paese: tema al clarinetto
passo(10.6,16.9,['Am','Dm','E'],56)
mel('cla',10.6,[('E4',1),('A4',.5),('B4',.5),('C5',1),('B4',.5),('A4',.5),('F4',1),('A4',.5),('D5',.5),('C5',1),('A4',1),('Gs4',.5),('B4',.5),('E4',1.5)],60)
mel('cel',10.6,[('-',2),('E6',.5),('C6',.5),('-',3),('F6',.5),('D6',.5),('-',3),('E6',.5),('B5',.5)],50)
# 17-26 interrogatorio: note secche, tre «Io!» = tre colpi in salita
for t in(17.0,17.58,18.16):n('piz',t,p('A2'),.2,60);n('piz',t+.29,p('E3'),.2,46)
for t,x in((19.0,'C4'),(19.75,'E4'),(20.6,'Gs4')):
    n('piz',t,p(x),.3,92);n('glo',t,p(x)+24,.5,60);n('tim',t,p('A2'),.4,60)
passo(21.6,25.9,['Am','E'],50);mel('fag',21.6,[('A2',.5),('C3',.5),('E3',1),('-',.5),('Gs2',.5),('B2',.5),('E3',.5),('-',.5),('A2',.5),('C3',.5),('Ds3',.5),('E3',1)],58)
# 26-32.7 filastrocca: carillon tenero in 3
u=.52
mel('cel',26.2,[('A5',1),('C6',1),('E6',1),('D6',1),('C6',1),('B5',1),('C6',1),('A5',1),('E5',1),('F5',1),('A5',1),('B5',1)],56,u)
for i,c in enumerate(('A3','G3','F3','E3')):n('arc',26.2+i*3*u,p(c),3*u,40);n('arc',26.2+i*3*u,p(c)+7,3*u,36)
# 32.75-34.9 silenzio: solo una nota che sale (l'idea)
n('arc',33.3,p('E5'),1.6,34);n('arc',33.3,p('B4'),1.6,30);n('cel',34.35,p('B6'),1.2,62);n('cel',34.5,p('E7'),1.2,56)
# 35-39 si scoprono i piedi
passo(35.0,38.7,['Am','Dm'],52);mel('fag',35.0,[('A2',.5),('B2',.5),('C3',.5),('D3',.5),('E3',.5),('F3',.5),('Gs3',.5),('A3',.5)],54)
# 38.9-43.9 conto di cinque secondi
for i in range(5):
    t=38.9+i;n('cb',t,p('E2'),.5,70);n('piz',t,p('E3'),.2,74);n('piz',t+.5,p('B3'),.2,52)
    for j,x in enumerate(('E4','F4','Gs4')[:1+i//2]):n('arc',t,p(x)+(12 if i>2 else 0),1.0,30+i*7)
# 44 soluzione
for x in('A2','E3','A3','C4','E4'):n('arp',44.05,p(x),1.5,60)
for t,x in((46.9,('A3','Cs4','E4','A4')),):
    for q in x:n('arc',t,p(q),1.3,70);n('piz',t,p(q),.4,88)
    n('glo',t,p('A6'),1,70);n('cam',t,p('A4'),1.5,46);n('tim',t,p('A2'),.5,76)
for t,x in((48.2,'A3'),(48.55,'Gs3'),(48.9,'G3'),(49.25,'Fs3')):n('fag',t,p(x),.25,68)
n('fag',52.1,p('E2'),.35,80)
# 52.4-56.2 fuga
bb=60/168.;t=52.45;k=0;sc=['A3','B3','C4','D4','E4','F4','Gs4','A4','B4','C5','D5','E5']
while t<55.2:
    n('piz',t,p(('A2','E3')[k%2]),.15,84);n('piz',t+bb/2,p('C4'),.1,60);n('piz',t+bb/2,p('E4'),.1,60)
    n('cla',t,p(sc[k%12]),bb*.45,66);n('cla',t+bb/2,p(sc[(k+2)%12]),bb*.45,60);k+=1;t+=bb
for i,x in enumerate(('E5','C5','A4','E4')):n('piz',55.25+i*.12,p(x),.2,70)
n('piz',55.85,p('A2'),.4,86);n('tim',55.85,p('A2'),.4,70)
# 56.2-63.7 tenerezza
u=.62
for i,(c1,c2,c3) in enumerate((('F3','A3','C4'),('C3','G3','E4'),('D3','A3','F4'),('E3','Gs3','D4'))):
    for x in(c1,c2,c3):n('arc',56.3+i*3*u,p(x),3*u*1.02,44)
mel('cel',56.3,[('C6',1.5),('A5',.5),('F5',1),('G5',1.5),('E5',.5),('C5',1),('F5',1),('A5',1),('D6',1),('B5',2),('E6',1)],52,u)
# 63.7-72.6 volo: valzer
u=.44;giro=['F','C','Dm','Am','Bb','F','G'];t=63.75
for i,g in enumerate(giro):
    a,q,tri=AC[g];tt=t+i*3*u
    if tt>72.4:break
    n('cb',tt,p(a),u,60);n('arc',tt,p(a),3*u,50)
    for j in(1,2):
        for x in tri:n('piz',tt+j*u,p(x),.2,50)
    for x in tri:n('arc',tt,p(x)+12,3*u*1.02,44)
    for j,x in enumerate(tri+tri[::-1]):n('arp',tt+j*u/2,p(x)+12,.6,44)
mel('fla',63.75,[('C6',2),('A5',1),('G5',2),('E5',1),('F5',1),('A5',1),('D6',1),('C6',2),('A5',1),('As5',1),('D6',1),('F6',1),('E6',.0),('C6',2),('A5',1),('G5',2)],64,u)
mel('cor',63.75,[('F3',3),('E3',3),('D3',3),('E3',3),('F3',3),('A3',3),('G3',2)],46,u)
# 72.7-73.7 sospeso, crac a 73.7, chiusa sul cartello a 75.2
n('arc',72.75,p('E5'),.9,40);n('arc',72.75,p('F5'),.9,34)
for i,x in enumerate(('E5','F5','E5','F5','E5','F5')):n('piz',72.9+i*.13,p(x),.08,44+i*5)
n('fag',74.1,p('A2'),.2,84);n('fag',74.4,p('E2'),.45,80)
for t,xs in((75.25,('A3','C4','E4')),(75.65,('E3','Gs3','D4')),(76.05,('A2','E3','A3','C4','E4','A4'))):
    for x in xs:n('piz',t,p(x),.4,84)
n('glo',76.05,p('A6'),1.5,62);n('cel',76.05,p('E6'),1.5,56);n('cb',76.05,p('A1')+12,.8,70)
mf=MidiFile(ticks_per_beat=480);tr=MidiTrack();mf.tracks.append(tr);tr.append(MetaMessage('set_tempo',tempo=500000))
L=[]
for t,st,no,d,v in EV:
    c=CAN[st][0];t+=random.uniform(-.006,.006);t=max(0,t);L+= [(t,1,Message('note_on',channel=c,note=no,velocity=max(1,min(127,v)))),(t+d,0,Message('note_off',channel=c,note=no))]
VOL={'piz':104,'fag':96,'cel':100,'arc':78,'glo':64,'cla':86,'arp':92,'cb':92,'cor':70,'tim':84,'cam':70,'fla':84};PAN={'piz':50,'fag':78,'cel':40,'arc':64,'glo':88,'cla':44,'arp':30,'cb':84,'cor':36,'tim':64,'cam':92,'fla':58}
for k,(c,pr) in CAN.items():tr.append(Message('program_change',channel=c,program=pr));tr.append(Message('control_change',channel=c,control=7,value=VOL[k]));tr.append(Message('control_change',channel=c,control=10,value=PAN[k]));tr.append(Message('control_change',channel=c,control=91,value=62))
q=0
for t,_,m in sorted(L,key=lambda x:(x[0],x[1])):
    k=round(t*960);m.time=k-q;q=k;tr.append(m)
mf.save('musica.mid')
subprocess.run(['fluidsynth','-ni','-g','.7','-r',str(SR),'-R','1','-C','1','-o','synth.reverb.room-size=.7','-o','synth.reverb.level=.8','-F','musica.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','musica.mid'],capture_output=True)
def leggi(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
m=leggi('musica.wav');Z=int(FINE*SR);M=np.zeros((Z,2),np.float32);M[:min(Z,len(m))]=m[:Z];np.save('musica.npy',M);print('musica',np.abs(M).max(),len(EV))
# ---------- rumori, tutti generati qui
R=np.zeros((Z,2),np.float32);rg=np.random.default_rng(3)
def filt(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);g=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**6));return np.fft.irfft(X*g,len(x))
def metti(x,t,g=1,pan=0):
    i=int(t*SR);k=min(len(x),Z-i);x=np.asarray(x[:k],np.float32)
    if k<=0:return
    x=x/max(1e-6,np.abs(x).max())*g;R[i:i+k,0]+=x*min(1,1-pan);R[i:i+k,1]+=x*min(1,1+pan)
def T_(d):return np.arange(int(d*SR))/SR
def rum(d):return rg.normal(size=int(d*SR))
def bussa():
    t=T_(.3);return (np.sin(2*np.pi*118*t)*np.exp(-26*t)+.6*np.sin(2*np.pi*236*t)*np.exp(-40*t)+.5*filt(rum(.3),300,1800)*np.exp(-70*t))
def soffio(d,lo,hi,picco=.5):
    t=T_(d)/d;return filt(rum(d),lo,hi)*np.exp(-((t-picco)/.22)**2)
def carta(d=.12):return filt(rum(d),1800,9000)*np.exp(-T_(d)*34)*(.5+.5*np.sign(np.sin(2*np.pi*63*T_(d))))
def neve(d=.16):return filt(rum(d),500,3800)*np.exp(-T_(d)*22)
def tonfo():t=T_(.5);return np.sin(2*np.pi*(74-30*t)*t)*np.exp(-9*t)+.5*filt(rum(.5),200,1500)*np.exp(-16*t)
def ding(f,d=.7):t=T_(d);return np.sin(2*np.pi*f*t)*np.exp(-6*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-11*t)
def tic(f=1900):t=T_(.05);return np.sin(2*np.pi*f*t)*np.exp(-120*t)+.3*rum(.05)*np.exp(-260*t)
vento=filt(rum(FINE),120,620);inv=.5+.5*np.sin(2*np.pi*.07*T_(FINE)+1)*np.sin(2*np.pi*.031*T_(FINE));vento*=inv;metti(vento,0,.030)
for t in(.06,.28,.50):metti(bussa(),t,.55)
# porta che cigola
t=T_(.75);f=420+260*np.sin(2*np.pi*1.1*t)+60*np.sin(2*np.pi*7*t);metti(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-((t-.35)/.24)**2)*.5+0*t,6.62,.035)
for i in range(14):metti(neve(),12.9+i*.17,.10,-.5+i*.07)
for t0 in(19.0,19.75,20.6):metti(carta(),t0,.12);metti(neve(),t0+.36,.16)
for t0 in(21.5,23.0,24.3):metti(soffio(.35,400,2500,.4),t0-.12,.05)
metti(soffio(.8,250,1400),33.4,.045)
for t0 in(35.3,36.0,36.8,37.5,38.3):metti(neve(),t0,.09)
for i in range(5):metti(tic(2100),38.9+i,.26);metti(tic(1500),39.4+i,.13)
metti(soffio(.5,300,3000,.35),50.2,.06)
for i in range(18):metti(neve(.12),52.55+i*.105,.17,(-1)**i*.6);
metti(soffio(1.0,300,2600,.3),52.5,.12);metti(tonfo(),53.5,.42,.2)
for i in range(16):metti(ding(rg.uniform(1500,3400),.16),53.58+i*.055+rg.uniform(0,.03),.05,rg.uniform(-.6,.8))
for i in range(7):metti(neve(.1),54.4+i*.12,.12,-.4+i*.1)
metti(neve(.22),59.3,.12);metti(neve(.22),59.75,.10)
metti(soffio(3.2,260,1900,.45),64.0,.09);metti(soffio(2.0,300,2400,.5),70.4,.06)
for i in range(16):
    for f in(4186,5274,6272):metti(ding(f*rg.uniform(.99,1.01),.25),64.2+i*.44,.010,.3*np.sin(i))
# crac: tomaia che cede
for i in range(4):metti(filt(rum(.05),900,6000)*np.exp(-T_(.05)*60),73.05+i*.17,.06+.03*i)
t=T_(.4);metti(filt(rum(.4),700,8000)*np.exp(-20*t)+.8*np.sin(2*np.pi*(210-160*t)*t)*np.exp(-14*t),73.70,.62)
t=T_(.28);metti(np.sin(2*np.pi*(260+900*t)*t)*np.exp(-9*t),73.80,.16)
np.save('rumori.npy',R);print('rumori',np.abs(R).max())
