"""voci (con timbri diversi per personaggio) + musica a capitoli + effetti nostri -> audio.wav (-14 LUFS)"""
import numpy as np,soundfile as sf,subprocess,json,librosa,scipy.signal as sg
import scene as S
from banco import a,z,FINE,R as RG
R=48000;N=int(FINE*R);v,_=sf.read('voce.wav');v=np.resize(np.append(v,np.zeros(max(0,N-len(v)))),N).astype(np.float32)
TON={'B1.1':-2.5,'C1.3':1.5,'C2.3':3.5,'D2.3':1,'D3.3':-1.2,'D3.6':-1.2,'B1.3':3,'C1.1':-.5,'D2.2':-2,'D3.2':-3.5,'B1.2':1,'C1.2':-1.5,'D2.1':1.5,'D3.1':-3}
def alza(x,n): return librosa.effects.pitch_shift(x,sr=R,n_steps=n,n_fft=2048)
# ogni riga allo stesso volume di voce
for k,r in RG.items():
    i,j=int(r['t0']*R),int(r['t1']*R);x=v[i:j].copy()
    if len(x)<100 or np.abs(x).max()<.01: continue
    if k in TON: x=alza(x,TON[k])
    if k=='A1.1':
        y=x*.8
        for n,d,g in((3.5,.05,.55),(-4,.09,.7)): q=alza(x,n);m=int(d*R);y[m:]+=q[:len(q)-m]*g
        x=y
    m=np.abs(x)>.015*max(1,np.abs(x).max());x*=.125/np.sqrt((x[m]**2).mean());v[i:j]=x[:j-i]
env=sg.sosfiltfilt(sg.butter(2,8,'low',fs=R,output='sos'),np.abs(v)).clip(1e-4);g=np.where(env>.06,(env/.06)**-.35,1);v=v*g;v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.13
B='/home/claude/reel-alloradillo/brani_yt/';mus=np.zeros((N,2))
def brano(n,t0,t1,da=0,liv=1.,fi=.6,fo=1.2):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(da),'-t',str(t1-t0),'-i',B+n+'.mp3','-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2).copy();x/=np.sqrt((x**2).mean())+1e-9;x*=.1*liv
    n1,n2=int(fi*R),int(fo*R);x[:n1]*=np.linspace(0,1,n1)[:,None];x[-n2:]*=np.linspace(1,0,n2)[:,None];i=int(t0*R);k=min(len(x),N-i);mus[i:i+k]+=x[:k]
    if (t1-t0)*R-len(x)>R: print('BRANO CORTO',n,t0,t1,len(x)/R)
I=S._i;g0=a('A1.5',d=-.3)
brano('Jane Street',0,g0,0,.95,fi=.05)
brano('Evil Bodega',g0,I['c2'],20,.9)
brano('Little Samba',I['c2'],I['c4'],0,.95)
brano('Running Errands',I['c4'],I['c6'],0,.95)
brano('Bossa Sonsa',I['c6'],I['c7'],0,.95)
brano('Jane Street',I['c7'],a('B1.7',d=-.1),40,.95,fo=.1)
brano('Jane Street',a('B1.8',d=-.1),I['c8'],60,.95)
brano('Twin Lynches',I['c8'],I['c9'],30,.9)
brano('Little Samba',I['c9'],I['c10'],70,.95)
brano('Evil Bodega',I['c10'],a('C2.8',d=-.2),60,.9)
brano('Running Errands',a('C2.8',d=-.3),I['c11'],60,.95)
brano('Last Cappuccino in Rio',I['c11'],I['c12'],20,.95)
brano('Bossa Sonsa',I['c12'],I['c13'],50,.95)
brano('Mas Cafe',I['c13'],I['c14'],10,.95)
brano('Candy Apple Town',I['c14'],I['c15'],20,.9)
brano('Twin Lynches',I['c15'],a('D3.5',d=-.15),100,.95,fo=.25)
brano('Jane Street',a('D3.5',d=.0),I['fin'],20,.95)
brano('Little Samba',I['fin'],FINE,0,1,fo=3)
pr=np.zeros(N)
for r in RG.values():pr[int(max(0,r['t0']-.25)*R):int((r['t1']+.25)*R)]=1
pr=sg.sosfiltfilt(sg.butter(1,1.3,'low',fs=R,output='sos'),pr).clip(0,1);liv=.50*(1-pr)+.17*pr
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
def no():t=T(.32);return np.sign(np.sin(2*np.pi*150*t))*np.exp(-t*7)*.5
def giusto(t0):
    for q,f in enumerate((784,988,1318)):metti(t0+q*.085,camp(f,.7),.055)
for n in range(1,16):
    i,p0,s,f=S.seg(n)
    for q in range(int(round(s-p0))): r=int(round(s-p0))-q; metti(p0+q,tic(1500 if q%2 else 1200),.075 if r>3 else .13)
    giusto(s+.08)
    if n>1:metti(i-.32,soffio(.66),.14);metti(i+.02,colpo(80,.3),.45)
metti(I['fin']-.32,soffio(.66),.14)
p0,s=z('B1.6',.1),a('B1.7',d=-.1)
for q in range(8):metti(p0+q,tic(1500 if q%2 else 1200),.075)
metti(a('B1.7',d=-.1),colpo(55,.6),.8);metti(a('B1.8',d=-.1),pop(),.12);metti(a('C1.0','senza',-.1),colpo(55,.7),.8)
for q in range(3):metti(a('A1.5','tre',-.1)+q*.28,pop(),.14)
metti(a('A1.4','quindici',-.15),colpo(70,.4),.6);metti(a('A1.5','capo',-.1),colpo(55,.8),.7)
for k,w in(('C2.1',0),('C2.2',0),('C2.3',0)):metti(a(k,d=-.1),pop(),.12)
for t,vv in((a('C2.5','donna',-.15),1),(a('C2.5','vecchio',-.1),1),(a('C2.6','donna',-.15),1),(a('C2.6','ragazzo',-.1),1),(a('C2.7','ragazzo',-.1),1),(a('C2.7','lei',-.15),0),(a('C2.7','vecchio',-.1),0)):metti(t,camp(1175,.4) if vv else no(),.05 if vv else .035)
metti(a('C1.7','sandwich',.1),soffio(.7,300,1500),.12);metti(a('D2.5','davanti',-.35),soffio(1.0,1200,5200),.09);metti(a('B1.9','teiera',.1),soffio(.9),.08)
for w in('sei','otto','undici'):metti(a('D3.5',w,-.2),pop(),.13)
for w in('zero','sei','undici','quindici'):metti(a('D3.7',w,-.15),pop(),.13)
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
J,_=misura('mix.wav');g=-14-J
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True)
    J,p=misura('audio.wav');g+=-14-J
print('LUFS',J,'picco',p)
