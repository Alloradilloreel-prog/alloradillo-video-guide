"""voce + musica a capitoli + effetti sintetici nostri -> audio.wav (-14 LUFS)"""
import numpy as np,soundfile as sf,subprocess,json,scipy.signal as sg
from scene import a,z,FINE,R as RG,_ti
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
SIL=z('D1.5',.15)            # qui la musica tace davvero
brano('Candy Apple Town',0,a('B1.0',d=-.2),0,.95,fi=.4)
brano('Running Errands',a('B1.0',d=-.6),a('B1.4','risultato',-.2),0,.85)
brano('Evil Bodega',a('B2.0',d=-1),a('B2.3',d=1),30,.75)
brano('Evil Bodega',a('B3.0',d=-.6),z('B3.3',.2),0,.95)
brano('Running Errands',a('B4.0','compratore',-1),a('B4.2','cantina',0),70,.85)
brano('Candy Apple Town',a('B4.2','cantina',-.5),a('B5.0','copia',-.5),60,.9)
brano('Jane Street',a('B5.4',d=-.2),a('B5.6',d=.2),20,.85)
brano('Twin Lynches',a('C1.0',d=-.8),z('C3.3',.1),100,.9,fo=.6)
brano('Last Cappuccino in Rio',a('C4.0',d=-.2),z('D1.1',.6),40,.95)
brano('Candy Apple Town',z('D1.1',.3),SIL,0,.95,fo=.25)
brano('Mas Cafe',z('D1.6',1.6),FINE,0,.9,fi=2.5,fo=4)
# la musica si abbassa sotto la voce, sale nella rivelazione e in coda
pr=np.zeros(N)
for r in RG.values():pr[int(max(0,r['t0']-.35)*R):int((r['t1']+.35)*R)]=1
pr=sg.sosfiltfilt(sg.butter(1,1.1,'low',fs=R,output='sos'),pr).clip(0,1)
liv=.52*(1-pr)+.17*pr
j=int((z('D1.6')+2)*R);k=np.zeros(N);k[j:]=1;k=sg.sosfiltfilt(sg.butter(1,.6,'low',fs=R,output='sos'),k).clip(0,1);liv=liv*(1-k)+.55*k
mus=sg.sosfilt(sg.butter(2,60,'high',fs=R,output='sos'),mus,axis=0)*liv[:,None]
fx=np.zeros(N);rg=np.random.default_rng(1)
def metti(t,x,g=1.):
    i=int(t*R);x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
def colpo(f=95,d=.22):
    t=np.arange(int(d*R))/R;return (np.sin(2*np.pi*f*t*(1-.5*t))*np.exp(-t*26)+.35*sg.sosfilt(sg.butter(2,[200,1400],'band',fs=R,output='sos'),rg.normal(0,1,len(t)))*np.exp(-t*70))
def raschio(d):
    n=int(d*R);x=sg.sosfilt(sg.butter(2,[1800,6500],'band',fs=R,output='sos'),rg.normal(0,1,n));e=np.sin(np.linspace(0,np.pi,n))**1.4*(1+.5*sg.sosfiltfilt(sg.butter(1,40,'low',fs=R,output='sos'),rg.normal(0,6,n)));return x*e
def matita_s(t0,d,g=.05):
    q=t0
    while q<t0+d:
        L=.07+.09*rg.random();x=sg.sosfilt(sg.butter(2,[2600,7500],'band',fs=R,output='sos'),rg.normal(0,1,int(L*R)))*np.sin(np.linspace(0,np.pi,int(L*R)));metti(q,x,g*(.6+.6*rg.random()));q+=L+.03+.05*rg.random()
def soffio(d,f0=500,f1=2400):
    n=int(d*R);return sg.sosfilt(sg.butter(1,[f0,f1],'band',fs=R,output='sos'),rg.normal(0,1,n))*np.sin(np.linspace(0,np.pi,n))**2
def vetro():
    x=np.zeros(int(1.1*R));t=np.arange(len(x))/R
    for i in range(26):
        q=rg.random()**2*.5;f=2200+rg.random()*5200;u=np.clip(t-q,0,None);x+=np.sin(2*np.pi*f*u)*np.exp(-u*(16+rg.random()*30))*(t>q)*.12
    return x+sg.sosfilt(sg.butter(2,3000,'high',fs=R,output='sos'),rg.normal(0,1,len(x)))*np.exp(-t*22)*.5
def campana(f,d=.8):t=np.arange(int(d*R))/R;return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t))*np.exp(-t*6)
matita_s(a('A1.0','matita',-.05),.8,.06);matita_s(a('A1.1','dice'),1.9,.035)
for i,w in (('A1.0','chi'),('A1.4','misteri'),('B1.5','candela'),('B5.1','macchie'),('B5.3','urlo'),('C3.1','matita')):metti(a(i,w,-.06),colpo(70,.4),.4)
for w in ('frase','macchie','cartolina'):metti(a('A1.4',w,-.12),campana(660,.7),.05)
metti(a('A2.3','urlo',-.5),soffio(3.2,180,900),.10)
metti(a('B1.5',d=-.05),campana(520,1.2),.07)
metti(a('B2.0','soffio',-.1),soffio(.9,700,3800),.09)
for q in range(5):metti(a('B3.0','uomini',-.3)+q*.3,soffio(.16,900,3000),.05)
metti(a('B3.1','cade',.4),colpo(60,.5),.7);metti(a('B3.2','rompe',.12),vetro(),.22);metti(a('B3.2','taglia',.45),campana(1900,.3),.07);metti(a('B3.2','fa',.0),soffio(1.4,300,1500),.07)
q=a('B3.2','cinquanta',-.4)
while q<a('B3.2','allarme',-.3):metti(q,colpo(900,.05),.16);q+=.25
q=a('B3.2','allarme',-.2)
while q<z('B3.2',-.2):metti(q,campana(880,.32),.035);metti(q+.3,campana(700,.32),.035);q+=.6
metti(a('B4.1','poliziotto',-.35),soffio(.45),.08);metti(a('B4.2','toglie',-.1),soffio(1.1,300,2600),.10);metti(a('B4.3','girato',-.05),soffio(.7),.08);metti(a('B5.0','volta',-.2),soffio(.7),.09)
for q in _ti:metti(q+.1,colpo(120,.18),.35)
matita_s(a('C2.0','matita',-.4),2.2,.06);metti(a('C3.0','infrarosso',0),soffio(2.6,200,1200),.06)
metti(a('C3.4','edvard',-.12),colpo(52,1.1),.7);matita_s(a('C4.2','scrivo',-1.1),2.5,.06);metti(a('D1.1','pennellata',-.1),soffio(.8,250,1300),.10)
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f,extra=''):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',extra+'ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
I,_=misura('mix.wav');g=-14-I
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.80:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True)
    I,p=misura('audio.wav');g+=-14-I
print('LUFS',I,'picco',p)
