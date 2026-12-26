"""voce + musica a capitoli + effetti sintetici nostri -> audio.wav (-14 LUFS)"""
import numpy as np,soundfile as sf,subprocess,json,scipy.signal as sg
from scene import a,z,FINE,T0,T1,R as RG
R=48000;N=int(FINE*R);v,_=sf.read('voce.wav');v=np.resize(np.append(v,np.zeros(max(0,N-len(v)))),N)
# compressione dolce voce
env=sg.sosfiltfilt(sg.butter(2,8,'low',fs=R,output='sos'),np.abs(v)).clip(1e-4);g=np.where(env>.06,(env/.06)**-.35,1);v=v*g;v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.13
B='/home/claude/reel-alloradillo/brani_yt/'
def brano(n,t0,t1,da=0,liv=1.,fi=2.,fo=3.):
    d=t1-t0;b=subprocess.run(['ffmpeg','-v','error','-ss',str(da),'-t',str(d),'-i',B+n+'.mp3','-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2).copy();x/=np.sqrt((x**2).mean())+1e-9;x*=.1*liv
    n1,n2=int(fi*R),int(fo*R);x[:n1]*=np.linspace(0,1,n1)[:,None];x[-n2:]*=np.linspace(1,0,n2)[:,None]
    i=int(t0*R);k=min(len(x),N-i);mus[i:i+k]+=x[:k]
mus=np.zeros((N,2))
S1=a('C1.2')
brano('Mas Cafe',z('A1.3',-2),a('B1.0',d=1),0)
brano('Jane Street',a('B1.0',d=-1),a('B2.0',d=1),0)
brano('Twin Lynches',a('B2.0',d=-1),a('B3.0',d=.5),0,.9)
brano('Bossa Sonsa',a('B3.0',d=-.3),a('B3.3',d=0),0,.9)
brano('Evil Bodega',a('B3.3',d=-.5),S1-.15,0,.8,fo=.25)
brano('Twin Lynches',a('C1.3','cosi',-1),T0+1.5,60,.9)
brano('Last Cappuccino in Rio',T0+.3,min(FINE,a('C3.4')),0,1.,fi=1.2)
brano('Mas Cafe',a('C3.4',d=-1.5),a('D1.0',d=1),60)
brano('Little Samba',a('D1.0',d=-.8),FINE,0,.95,fo=5)
# la musica si abbassa sotto la voce, sale nella rivelazione e in coda
pr=np.zeros(N)
for r in RG.values():pr[int(max(0,r['t0']-.35)*R):int((r['t1']+.35)*R)]=1
pr=sg.sosfiltfilt(sg.butter(1,1.1,'low',fs=R,output='sos'),pr).clip(0,1)
liv=.52*(1-pr)+.17*pr
i0,i1=int((T0+.8)*R),int((T1-.8)*R);k=np.zeros(N);k[i0:i1]=1;k=sg.sosfiltfilt(sg.butter(1,.5,'low',fs=R,output='sos'),k).clip(0,1);liv=liv*(1-k)+.95*k
j=int((z('D1.7')+.8)*R);k=np.zeros(N);k[j:]=1;k=sg.sosfiltfilt(sg.butter(1,.6,'low',fs=R,output='sos'),k).clip(0,1);liv=liv*(1-k)+.8*k
mus=sg.sosfilt(sg.butter(2,60,'high',fs=R,output='sos'),mus,axis=0)*liv[:,None]
fx=np.zeros(N);rg=np.random.default_rng(1)
def metti(t,x,g=1.):
    i=int(t*R);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
def colpo(f=95,d=.22):
    t=np.arange(int(d*R))/R;return (np.sin(2*np.pi*f*t*(1-.5*t))*np.exp(-t*26)+.35*sg.sosfilt(sg.butter(2,[200,1400],'band',fs=R,output='sos'),rg.normal(0,1,len(t)))*np.exp(-t*70))
def raschio(d):
    n=int(d*R);x=sg.sosfilt(sg.butter(2,[1800,6500],'band',fs=R,output='sos'),rg.normal(0,1,n));e=np.sin(np.linspace(0,np.pi,n))**1.4*(1+.5*sg.sosfiltfilt(sg.butter(1,40,'low',fs=R,output='sos'),rg.normal(0,6,n)));return x*e
b0=a('A1.1',d=-.75)
for q in (0,.22,.5):metti(b0+q,colpo(),.42)
t=np.arange(int(1.6*R))/R;metti(S1-.12,np.sin(2*np.pi*(52-6*t)*t)*np.exp(-t*3.2),.42)
q=a('C2.2','bisturi',-.45);e=z('C2.3',.35);i=0
while q<e-.6:metti(q+.05,raschio(.42),.05 if a('C2.2')<q<z('C2.2') else .06);q+=1/1.5;i+=1
q=T0+.4
while q<T1-4.5:metti(q,raschio(.5),.05*(1-(q-T0)/(T1-T0)));q+=.66+.1*rg.random()
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f,extra=''):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',extra+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
I,_=misura('mix.wav');g=-14-I
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True)
    I,p=misura('audio.wav');g+=-14-I
print('LUFS',I,'picco',p)
