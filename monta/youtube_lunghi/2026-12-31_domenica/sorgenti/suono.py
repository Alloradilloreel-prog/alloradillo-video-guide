"""voci + musica a capitoli + effetti e ambienti nostri -> audio.wav (-14 LUFS)"""
import numpy as np,soundfile as sf,subprocess,scipy.signal as sg
import scene as S
from comp import a,z,FINE,R as RG,SUONI,SH
R=48000;N=int(FINE*R);v,_=sf.read('voce.wav');v=np.append(v,np.zeros(max(0,N-len(v))))[:N].astype(np.float32)
for k,r in RG.items():
    i,j=int(r['t0']*R),int(r['t1']*R);x=v[i:j].copy();m=np.abs(x)>.015*max(1,np.abs(x).max());x*=.125/np.sqrt((x[m]**2).mean());v[i:j]=x
env=sg.sosfiltfilt(sg.butter(2,8,'low',fs=R,output='sos'),np.abs(v)).clip(1e-4);g=np.where(env>.06,(env/.06)**-.35,1);v=v*g;v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.13
B='/home/claude/reel-alloradillo/brani_yt/';mus=np.zeros((N,2))
def brano(n,t0,t1,da=0,liv=1.,fi=.5,fo=1.):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(da),'-t',str(t1-t0),'-i',B+n+'.mp3','-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2).copy();x/=np.sqrt((x**2).mean())+1e-9;x*=.1*liv
    n1,n2=int(fi*R),int(fo*R);x[:n1]*=np.linspace(0,1,n1)[:,None];x[-n2:]*=np.linspace(1,0,n2)[:,None];i=int(t0*R);k=min(len(x),N-i);mus[i:i+k]+=x[:k]
    if (t1-t0)*R-len(x)>R: print('BRANO CORTO',n,t0,t1,len(x)/R)
A=lambda k,d=-.4:a(k,d=d)
for q in [('Last Cappuccino in Rio',0,A('A1.3'),2,1.,.03,.4),('Twin Lynches',A('A1.3'),z('A1.4',.6),30,.8,.4,.8),('Mas Cafe',A('A2.0',.4),A('A3.0'),0,1.),('Bossa Sonsa',A('A3.0'),A('B1.0'),0,.95),('Jane Street',A('B1.0'),A('B2.0'),0,.95),('Little Samba',A('B2.0'),A('B3.0'),0,.95),('Last Cappuccino in Rio',A('B3.0'),A('B3.2',0),60,.95,.5,.08),('Last Cappuccino in Rio',A('B3.4',-.1),A('C1.0'),95,.95,.1),('Mas Cafe',A('C1.0'),A('C2.0'),70,.95),('Bossa Sonsa',A('C2.0'),A('C3.0'),75,.9),('Little Samba',A('C3.0'),A('C3.4'),70,.8),('Mas Cafe',A('D2.1',0),FINE,20,1.,1.2,3)]: brano(*q)
pr=np.zeros(N)
for r in RG.values():pr[int(max(0,r['t0']-.25)*R):int((r['t1']+.25)*R)]=1
pr=sg.sosfiltfilt(sg.butter(1,1.3,'low',fs=R,output='sos'),pr).clip(0,1);liv=.46*(1-pr)+.155*pr
mus=sg.sosfilt(sg.butter(2,60,'high',fs=R,output='sos'),mus,axis=0)*liv[:,None]
fx=np.zeros(N);rg=np.random.default_rng(1);T=lambda d:np.arange(int(d*R))/R
def metti(t,x,g=1.):
    i=int(t*R)
    if i<0: x=x[-i:];i=0
    x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
bp=lambda x,a_,b,o=1:sg.sosfilt(sg.butter(o,[a_,b],'band',fs=R,output='sos'),x)
rum=lambda d:rg.normal(0,1,int(d*R))
def colpo(f=95,d=.25):t=T(d);return np.sin(2*np.pi*f*t*(1-.5*t))*np.exp(-t*22)
def pop():t=T(.12);return np.sin(2*np.pi*(420+7500*t)*t)*np.exp(-t*32)
def foglio():x=bp(rum(.42),900,6000);t=T(.42);return x*np.exp(-((t-.13)/.07)**2)+.7*x[::-1]*np.exp(-((t-.29)/.03)**2)
def tic(f=2100):t=T(.05);return np.sin(2*np.pi*f*t)*np.exp(-t*130)+.3*rum(.05)*np.exp(-t*400)
def camp(f,d=.8):t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*6)
def amb(t0,t1,x,g,e=.4):
    n=int((t1-t0)*R);x=np.resize(x,n).copy();q=min(n//2,int(e*R));x[:q]*=np.linspace(0,1,q);x[-q:]*=np.linspace(1,0,q);metti(t0,x,g)
u=-9
for t0,k in sorted(SUONI):
    if k=='zitto' or not 0<t0<FINE: continue
    if k=='foglio': metti(t0,foglio(),.16);metti(t0+.3,colpo(120,.2),.25);u=t0
    elif k=='timbro': metti(t0+.05,colpo(90,.3),.5);metti(t0+.05,bp(rum(.08),300,2500)*np.exp(-T(.08)*60),.12);u=t0
    elif t0-u>.12 and not a('D1.0')<t0<z('D1.5'): metti(t0,pop(),.08);u=t0
for s in SH:
    n,t0,t1=s['n'],s['t'],s['t1']
    if n=='orologio':
        q=np.ceil(t0)
        while q<t1: metti(q,tic(2100 if int(q)%2 else 1700),.12);q+=1
    if n=='an:carrozza' or(n in('corso_c',) and t0<60):
        q=t0+.05;j=0
        while q<t1: metti(q,colpo(210 if j%2 else 170,.07)+.5*bp(rum(.07),500,1800)*np.exp(-T(.07)*70),.13);q+=(.19 if j%2 else .27);j+=1
    if n=='an:traffico': amb(t0,t1,bp(rum(t1-t0+.1),70,420)*(1+.4*np.sin(2*np.pi*.9*T(t1-t0+.1))),.035);metti(t0+.3,(np.sign(np.sin(2*np.pi*392*T(.35)))+np.sign(np.sin(2*np.pi*494*T(.35))))*np.minimum(1,(.35-T(.35))*20),.006) if t1-t0>1.5 else 0
    if n=='an:moto': x=sg.sawtooth(2*np.pi*np.cumsum(62+18*np.linspace(0,1,int((t1-t0)*R)))/R);amb(t0,t1,sg.sosfilt(sg.butter(2,500,'low',fs=R,output='sos'),x),.035,.2)
    if n in('cine_a','cine_b','cine_c'): x=rum(t1-t0);amb(t0,t1,bp(x,700,3000)*(np.sin(2*np.pi*18*np.arange(len(x))/R)>.4),.011,.15)
    if n in('tv_f','tv_a','an:manopola') and t0<z('C3.4'): amb(t0,t1,bp(rum(t1-t0+.1),1500,7000),.004,.1)
# uccellini nel silenzio del mattino
def ucc(f):t=T(.16);return np.sin(2*np.pi*(f*t+500*np.sin(2*np.pi*14*t)/14*.5))*np.sin(np.pi*t/.16)**2
q=z('A1.4',.6)
while q<a('A2.1'): 
    for j in range(rg.integers(2,5)): metti(q+j*.17,ucc(3100+rg.integers(0,900)),.016)
    q+=rg.uniform(.9,2.2)
# telefono: occupato quando Rosa alza la cornetta
f=a('B1.0','niente',d=-1.6)
for j in range(4): metti(f+j*.42,np.sin(2*np.pi*425*T(.2))*np.minimum(1,np.minimum(T(.2),.2-T(.2))*100),.035)
metti(a('B1.0','alza',d=.35),colpo(300,.08),.3)
# frenata, sale, moneta, canale, spegnimento
x=bp(rum(.7),1400,3200)*np.exp(-T(.7)*4);metti(a('A3.2','frenava',d=.0),x,.07)
for w in('cambia',): metti(a('C3.1','canali',d=.3),colpo(700,.05),.4)
metti(z('C3.2',.0),colpo(700,.05),.4);metti(z('C3.4',.55),colpo(65,.6),.7);metti(z('C3.4',.55),np.sin(2*np.pi*np.cumsum(3000*np.exp(-T(.5)*7)+80)/R)*np.exp(-T(.5)*8),.05)
metti(a('D2.1','anticipa',d=.75),camp(660,1.2),.06)
for w in('caramella',):metti(a('B2.1',w,d=.1),camp(1900,.3),.04)
amb(z('C3.5',-.2),a('D1.0',d=1.),bp(rum(6),60,500),.02,.5)
q=z('C3.5',.1)
while q<a('D1.0',d=2.): metti(q,tic(1500),.045);q+=1.
amb(z('D1.5',.6),a('D2.0',d=.5),bp(rum(6),60,600),.022,.8)
for q in(1.9,2.6,3.0): metti(z('D1.5',q),ucc(3300),.012)
# decima: solo un tappeto basso, nostro
t0,t1=a('D1.0',d=-1.2),z('D1.5',3.2);n=int((t1-t0)*R);t=np.arange(n)/R;pad=np.zeros((n,2))
for f0,gg in((110,1.),(164.8,.55),(196,.4),(246.9,.22),(55,.8)):
    for c in(0,1): pad[:,c]+=gg*np.sin(2*np.pi*f0*(1+(.0009 if c else -.0009))*t+c)*(.75+.25*np.sin(2*np.pi*(.07+f0/9000)*t+f0))
e=int(3*R);pad[:e]*=np.linspace(0,1,e)[:,None]**2;pad[-e:]*=np.linspace(1,0,e)[:,None];i=int(t0*R);mus[i:i+n]+=pad*.0095
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
J,_=misura('mix.wav');g=-14-J
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True)
    J,p=misura('audio.wav');g+=-14-J
print('LUFS',J,'picco',p)
