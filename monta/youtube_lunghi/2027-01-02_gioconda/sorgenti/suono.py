"""voci + musica a capitoli + effetti nostri (elenco SUONI scritto dalla pagina) -> audio.wav, -14 LUFS"""
import json,numpy as np,soundfile as sf,subprocess,scipy.signal as sg
J=json.load(open('tempi.json'));RG={r['id']:r for r in J['righe']};FINE=J['fine'];Q=json.load(open('suoni.json'));R=48000;N=int(FINE*R)
v,_=sf.read('voce.wav');v=np.append(v,np.zeros(max(0,N-len(v))))[:N].astype(np.float32)
for r in RG.values():
    i,j=int(r['t0']*R),int(r['t1']*R);x=v[i:j].copy();m=np.abs(x)>.015*max(1,np.abs(x).max());x*=.125/np.sqrt((x[m]**2).mean());v[i:j]=x
env=sg.sosfiltfilt(sg.butter(2,8,'low',fs=R,output='sos'),np.abs(v)).clip(1e-4);v=v*np.where(env>.06,(env/.06)**-.35,1);v/=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.13
B='/home/claude/reel-alloradillo/brani_yt/';mus=np.zeros((N,2))
def brano(n,t0,t1,da=0,liv=1.,fi=.4,fo=.8):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(da),'-t',str(t1-t0),'-i',B+n+'.mp3','-ar',str(R),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2).copy();x/=np.sqrt((x**2).mean())+1e-9;x*=.1*liv
    n1,n2=int(fi*R),int(fo*R);x[:n1]*=np.linspace(0,1,n1)[:,None];x[-n2:]*=np.linspace(1,0,n2)[:,None];i=int(t0*R);k=min(len(x),N-i);mus[i:i+k]+=x[:k]
    if (t1-t0)*R-len(x)>R: print('BRANO CORTO',n,t0,t1,len(x)/R)
A=lambda k,d=-.35:RG[k]['t0']+d
Z=lambda k,d=.2:RG[k]['t1']+d
for q in [('Jane Street',0,A('A2.0',.2),0,1.,.02),('Mas Cafe',A('A2.0',-.3),Z('A2.4'),6,.9),('Running Errands',Z('A2.4',.1),A('B2.0'),0,1.),('Twin Lynches',A('B2.0'),A('B2.3',.1),0,.85),('Running Errands',A('B2.3',.2),Z('B2.4'),70,.8),('Little Samba',Z('B2.4',.1),A('B3.2',-.2),0,1.,.3,.25),('Last Cappuccino in Rio',RG['B3.2']['t1']+.1,A('C1.0'),6,.95,.5),('Bossa Sonsa',A('C1.0'),Z('C1.4'),0,1.),('Jane Street',Z('C1.4',.1),A('C2.1',.3),60,1.),('Candy Apple Town',A('C2.1',.1),Z('C2.2'),0,.75),('Little Samba',Z('C2.2',.1),RG['D1.2']['t1']-.9,50,1.,.3,.3),('Mas Cafe',A('D1.3',0),A('E1.0'),60,1.,.02),('Candy Apple Town',A('E1.0'),A('E1.3'),60,.75),('Running Errands',A('E1.3'),A('E1.4',.1),40,.9),('Twin Lynches',A('E1.4'),RG['E1.4']['t1']-1.6,60,.8,.3,.2),('Bossa Sonsa',RG['E1.4']['t1'],A('E2.1'),60,.95),('Last Cappuccino in Rio',A('E2.1'),FINE,40,1.,.8,3)]: brano(*q)
pr=np.zeros(N)
for r in RG.values():pr[int(max(0,r['t0']-.25)*R):int((r['t1']+.25)*R)]=1
pr=sg.sosfiltfilt(sg.butter(1,1.3,'low',fs=R,output='sos'),pr).clip(0,1);mus=sg.sosfilt(sg.butter(2,60,'high',fs=R,output='sos'),mus,axis=0)*(.46*(1-pr)+.15*pr)[:,None]
fx=np.zeros(N);rg=np.random.default_rng(1);T=lambda d:np.arange(int(d*R))/R
bp=lambda x,a_,b,o=1:sg.sosfilt(sg.butter(o,[a_,b],'band',fs=R,output='sos'),x);rum=lambda d:rg.normal(0,1,int(d*R))
def metti(t,x,g=1.):
    i=int(t*R)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];fx[i:i+len(x)]+=x*g
colpo=lambda f=95,d=.25:(lambda t:np.sin(2*np.pi*f*t*(1-.5*t))*np.exp(-t*22))(T(d))
def suona(k,t,g):
    if k=='pop': x=T(.12);metti(t,np.sin(2*np.pi*(420+7000*x)*x)*np.exp(-x*32),.055*g)
    elif k=='colpo': metti(t,colpo(85,.3),.42*g);metti(t,bp(rum(.08),300,2500)*np.exp(-T(.08)*60),.1*g)
    elif k=='fruscio': x=T(.42);metti(t-.03,bp(rum(.42),500,5000)*np.sin(np.pi*x/.42)**2,.055*g)
    elif k=='carta': x=T(.3);metti(t,bp(rum(.3),900,6500)*(np.exp(-((x-.05)/.03)**2)+.5*np.exp(-((x-.16)/.05)**2)),.12*g);metti(t,colpo(120,.15),.15*g)
    elif k=='tic': x=T(.05);metti(t,np.sin(2*np.pi*2100*x)*np.exp(-x*130)+.3*rum(.05)*np.exp(-x*400),.10*g)
    elif k=='sale': x=T(.9);f=180+520*(x/.9)**1.5;metti(t,np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*x/.9)*.6+.3*sg.sawtooth(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*x/.9)*.25,.045*g)
    elif k=='matita': x=T(.32);metti(t,bp(rum(.32),2500,7500)*(.6+.4*np.sin(2*np.pi*19*x))*np.sin(np.pi*x/.32),.05*g)
    elif k=='ferro': x=T(.35);metti(t,sum(a*np.sin(2*np.pi*f*x) for f,a in((1870,1),(2630,.6),(3410,.4)))*np.exp(-x*22)+colpo(190,.35)*.8,.07*g)
    elif k=='vetro': x=T(.8);metti(t,sum(a*np.sin(2*np.pi*f*x) for f,a in((2900,1),(4300,.6),(5600,.35)))*np.exp(-x*9),.035*g)
    elif k=='scatto': metti(t,bp(rum(.05),1500,7000)*np.exp(-T(.05)*80),.22*g);metti(t+.11,bp(rum(.05),1000,5000)*np.exp(-T(.05)*90),.15*g)
    elif k=='legno': metti(t,colpo(150,.16)+.6*bp(rum(.16),400,2200)*np.exp(-T(.16)*45),.3*g);x=T(.7);metti(t+.05,bp(rum(.7),250,1200)*np.sin(np.pi*x/.7),.10*g)
    elif k=='cigolio': x=T(.8);q=190*(1+.5*x/.8+.08*np.sin(2*np.pi*7*x));y=sg.sawtooth(2*np.pi*np.cumsum(q)/R)*(.5+.5*np.sign(np.sin(2*np.pi*(38+30*x/.8)*x)));metti(t,bp(y,350,2600)*np.sin(np.pi*x/.8),.05*g)
    elif k=='buio': x=T(.9);metti(t,np.sin(2*np.pi*np.cumsum(120*np.exp(-x*1.6)+38)/R)*np.exp(-x*3.2),.38*g)
    elif k=='folla':
        d=3.2;y=np.zeros(int(d*R))
        for _ in range(60):
            q=rg.uniform(0,d-.5);dd=rg.uniform(.18,.5);x=T(dd);f=rg.uniform(150,330);w=bp(sg.sawtooth(2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*x/dd)))/R)*np.sin(np.pi*x/dd)**2,500,1500);i=int(q*R);y[i:i+len(w)]+=w
        metti(t,y*np.sin(np.pi*T(d)/d),.03*g)
u=-9
for k,t,g in sorted(Q['s'],key=lambda q:q[1]):
    if not 0<=t<FINE or k=='niente': continue
    if k=='pop' and t-u<.14: continue
    suona(k,t,g);u=t
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
J_,_=misura('mix.wav');g=-14-J_
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.74:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True);J_,p=misura('audio.wav');g+=-14-J_
print('LUFS',J_,'picco',p)
