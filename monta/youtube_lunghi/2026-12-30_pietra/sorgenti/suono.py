"""voci + musica a capitoli + effetti nostri + ambienti -> audio.wav (-14 LUFS)"""
import numpy as np,soundfile as sf,subprocess,json,librosa,scipy.signal as sg,os
import scene as S,pezzi
from banco import a,z,FINE,R as RG
R=48000;N=int(FINE*R);v,_=sf.read('voce.wav');v=np.append(v,np.zeros(max(0,N-len(v))))[:N].astype(np.float32)
for k,r in RG.items():
    i,j=int(r['t0']*R),int(r['t1']*R);x=v[i:j].copy()
    if len(x)<100 or np.abs(x).max()<.01: continue
    if r['chi']=='S': x=librosa.effects.pitch_shift(x,sr=R,n_steps=-3,n_fft=2048)
    if r['chi']=='M' :
        y=x*.8
        for d,g in((.09,.35),(.19,.22),(.31,.12)): m=int(d*R);y[m:]+=x[:len(x)-m]*g
        x=y
    m=np.abs(x)>.015*max(1,np.abs(x).max());x*=.125/np.sqrt((x[m]**2).mean());v[i:j]=x[:j-i]
env=sg.sosfiltfilt(sg.butter(2,8,'low',fs=R,output='sos'),np.abs(v)).clip(1e-4);g=np.where(env>.06,(env/.06)**-.35,1);v=v*g;v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.13
B='/home/claude/reel-alloradillo/brani_yt/';mus=np.zeros((N,2))
def brano(n,t0,t1,da=0,liv=1.,fi=.5,fo=1.):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(da),'-t',str(t1-t0),'-i',B+n+'.mp3','-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2).copy();x/=np.sqrt((x**2).mean())+1e-9;x*=.1*liv
    n1,n2=int(fi*R),int(fo*R);x[:n1]*=np.linspace(0,1,n1)[:,None];x[-n2:]*=np.linspace(1,0,n2)[:,None];i=int(t0*R);k=min(len(x),N-i);mus[i:i+k]+=x[:k]
    if (t1-t0)*R-len(x)>R: print('BRANO CORTO',n,t0,t1,len(x)/R)
A=lambda k,d=-.5:a(k,d=d)
L=[('Running Errands',0,A('A1.1'),0,1.,.03,.15),('Evil Bodega',A('A1.1',-.1),A('A2.0'),12,.95),('Mas Cafe',A('A2.0'),A('A3.0'),0,.95),('Last Cappuccino in Rio',A('A3.0'),A('A3.6',-.1),0,.95),('Jane Street',A('A3.6',-.1),A('B1.5',-.1),0,1.,.1),('Evil Bodega',A('B1.5',-.1),A('B2.5',-.1),50,.95),('Candy Apple Town',A('B2.5',-.1),z('B3.1',.05),0,.95,.3,.1),('Twin Lynches',A('B3.2',.9),A('C1.0'),0,.9),('Little Samba',A('C1.0'),A('C1.4',-.2),0,.95,.5,.15),('Bossa Sonsa',A('C1.4',.0),A('C1.6',.0),20,.95),('Evil Bodega',A('C1.6',.0),A('C3.0'),95,.95),('Bossa Sonsa',A('C3.0'),A('D1.0'),55,.95),('Twin Lynches',A('D1.0'),A('D2.1',-.1),45,.95),('Last Cappuccino in Rio',A('D2.1',-.1),A('D3.0'),50,.95),('Evil Bodega',A('D3.0'),A('D3.6',-.1),20,.7),('Running Errands',A('D3.6',-.1),FINE,40,1.,.3,3)]
for q in L: brano(*q)
pr=np.zeros(N)
for r in RG.values():pr[int(max(0,r['t0']-.25)*R):int((r['t1']+.25)*R)]=1
pr=sg.sosfiltfilt(sg.butter(1,1.3,'low',fs=R,output='sos'),pr).clip(0,1);liv=.48*(1-pr)+.165*pr
mus=sg.sosfilt(sg.butter(2,60,'high',fs=R,output='sos'),mus,axis=0)*liv[:,None]
fx=np.zeros(N);rg=np.random.default_rng(1)
def metti(t,x,g=1.):
    i=int(t*R)
    if i<0: x=x[-i:];i=0
    x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*R))/R
def colpo(f=95,d=.25):t=T(d);return np.sin(2*np.pi*f*t*(1-.5*t))*np.exp(-t*22)
def tic(f=1500):t=T(.06);return np.sin(2*np.pi*f*t)*np.exp(-t*85)
def camp(f,d=.8):t=T(d);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*6)
def soffio(d,f0=500,f1=2600):n=int(d*R);return sg.sosfilt(sg.butter(1,[f0,f1],'band',fs=R,output='sos'),rg.normal(0,1,n))*np.sin(np.linspace(0,np.pi,n))**2
def pop():t=T(.12);return np.sin(2*np.pi*(420+900*t/.12)*t)*np.exp(-t*32)
def pietra_():return sg.sosfilt(sg.butter(2,[60,420],'band',fs=R,output='sos'),rg.normal(0,1,int(.5*R)))*np.exp(-T(.5)*9)*2
def striscio(d):n=int(d*R);return sg.sosfilt(sg.butter(2,[90,600],'band',fs=R,output='sos'),rg.normal(0,1,n))*(.6+.4*np.sin(2*np.pi*7*np.arange(n)/R))*np.minimum(1,np.minimum(np.arange(n),n-np.arange(n))/(.08*R))
def dong():t=T(.9);return .3*(np.sin(2*np.pi*233*t)+.6*np.sin(2*np.pi*587*t)+.35*np.sin(2*np.pi*932*t))*np.exp(-t*5.5)
# istanti delle scritte e dei timbri: si raccolgono disegnando il video a passo largo
if not os.path.exists('reg.json') or os.path.getmtime('reg.json')<os.path.getmtime('tempi.json') or os.path.getmtime('reg.json')<os.path.getmtime('scene2.py'):
    for i in range(0,int(FINE*25),12):S.fotogramma(i)
    json.dump(pezzi.REG,open('reg.json','w'))
REG={float(k):q for k,q in json.load(open('reg.json')).items()};u=-9
for t0 in sorted(REG):
    if not 0<t0<FINE: continue
    if REG[t0]=='timbro': metti(t0+.12,colpo(70,.35),.9);u=t0
    elif t0-u>.12: metti(t0,pop(),.11);u=t0
for k in('A2.0','A3.0','B1.0','B2.0','B3.0','C1.0','C2.0','C3.0','D1.0','D2.0','D3.0'):metti(a(k,d=-.8),soffio(.7),.13)
metti(.05,striscio(a('A1.0','pietra',.35)),.34);metti(a('A1.0','diventa',-.1),camp(520,.7),.05)
metti(a('A1.1',d=-.12),colpo(55,.7),.8);metti(a('A1.3','contadino',.55),colpo(120,.2),.5)
for j in range(3):metti(a('A2.4','sposti',-.1)+j*.05,camp(180+60*j,.3),.05)
f=a('A3.0','data',-.4);metti(f,soffio(.4),.08);[metti(a('A3.4','misura',-.5)+.25+j*.55+.2,pietra_(),.55) for j in range(3)]
p=a('B1.0','pietra',-.2);m=a('B1.0','spostata',-.75);q=p
while q+.32<m:metti(q+.32,dong(),.38);q+=1.
metti(m,striscio(.85),.4);metti(a('B2.0','tronco',-.3),striscio(.6),.35)
k=a('B2.5',d=0)
for j in range(9):metti(k+.3+j*.77,tic(3200),.05)
metti(a('B3.2','no',-.25),colpo(50,.8),1.);metti(a('B3.0','rimettiamo',.65),pietra_(),.5)
metti(a('C1.2','rimette',.2),pietra_(),.6)
for j in range(10):metti(a('C1.4','dieci',-.2)+.3+j*.09,camp(1500+60*j,.25),.022)
for w in('cocci','pezzi','carbone','gusci'):metti(a('C2.0',w,.25),tic(900),.16);metti(a('C2.0',w,.25),pietra_(),.18)
metti(a('C3.2','maledetto',-.1),colpo(45,1.),.9)
t=T(1.0);metti(a('C3.4','poveretti',-.05),sg.sosfilt(sg.butter(2,[90,900],'band',fs=R,output='sos'),np.sign(np.sin(2*np.pi*np.cumsum(118+18*np.sin(np.pi*t))/R)))*np.sin(np.pi*t)**.6,.07)
for j in range(5):metti(a('D1.2','arrivarci',.2)+j*.7,camp(660 if j%2 else 880,.35),.014)
metti(a('D3.5','posa',.3),pietra_(),.6);metti(a('D3.6','essere',.35),colpo(120,.2),.5);metti(a('D3.6','pietra',0),striscio(1.),.3)
# ambienti: acqua, vento di notte
def amb(t0,t1,f0,f1,g,lfo):
    n=int((t1-t0)*R);x=sg.sosfilt(sg.butter(1,[f0,f1],'band',fs=R,output='sos'),rg.normal(0,1,n))*(.6+.4*np.sin(2*np.pi*lfo*np.arange(n)/R));e=int(.5*R);x[:e]*=np.linspace(0,1,e);x[-e:]*=np.linspace(1,0,e);metti(t0,x,g)
amb(a('A1.6','fiume',-.5),a('A1.6','davanti',.2),300,1400,.03,.8);amb(a('D1.4','arrivano',-.9),a('D1.4','chi',0),300,1400,.03,.7);amb(a('D3.0',d=-.5),a('D3.6',d=0),150,500,.05,.17);amb(a('A1.6','davanti',-.1),a('A2.0',d=-.3),150,500,.05,.3)
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
J,_=misura('mix.wav');g=-14-J
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True)
    J,p=misura('audio.wav');g+=-14-J
print('LUFS',J,'picco',p)
