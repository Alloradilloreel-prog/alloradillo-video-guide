"""voci + musica a capitoli + effetti e ambienti nostri -> audio.wav (-14 LUFS)"""
import numpy as np,soundfile as sf,subprocess,scipy.signal as sg
import scene as S
from comp import a,z,FINE,R as RG,SUONI,SH
TF_=S.TF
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
T1=z('C1.1',-.1)
for q in [('Evil Bodega',0,A('A2.0',.1),9,1.,.03,.6),('Candy Apple Town',A('A2.0',.1),A('A3.0'),0,.8),('Running Errands',A('A3.0'),A('B2.0'),0,1.),('Jane Street',A('B2.0'),A('B3.0'),0,1.),('Evil Bodega',A('B3.0'),z('B3.5',.5),64,.8,.4,1.),('Twin Lynches',A('C1.0',.2),T1,0,1.,.8,.5),('Evil Bodega',A('C1.6'),z('C1.8',.3),118,.9,.4,1.2),('Twin Lynches',A('C2.0'),A('C2.1',-.1),70,.6,.5,.6),('Candy Apple Town',A('C2.1',-.1),A('C3.0'),95,.75,.3),('Little Samba',A('C3.0'),A('C3.1'),0,.9),('Running Errands',A('C3.1'),A('D1.2'),110,1.,.5),('Twin Lynches',A('D1.2',.2),A('D2.1',-.05),48,.85,.8,.25),('Evil Bodega',z('D2.1',.5),A('D2.4',-.2),150,.95,.3,.3),('Last Cappuccino in Rio',A('D2.5',-.9),A('E1.1'),8,.95,.3),('Candy Apple Town',A('E1.1'),A('E1.4'),30,.7,.4),('Jane Street',A('E1.4'),A('E2.1'),90,.9),('Last Cappuccino in Rio',A('E2.1'),FINE,48,1.,1.,3)]: brano(*q)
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
def tromba_(t,g=.07,note=((392,.16),(523,.16),(659,.16),(784,.75))):
    for f,d in note:
        x=T(d+.05); v_=f*(1+.004*np.sin(2*np.pi*5.5*x)*np.clip(x*4,0,1)); ph=2*np.pi*np.cumsum(v_)/R; y=sum(np.sin(ph*h)/h**1.05 for h in range(1,9))*np.minimum(1,x*45)*np.minimum(1,(d+.05-x)*18); metti(t,sg.sosfilt(sg.butter(2,[300,4200],'band',fs=R,output='sos'),y),g); t+=d
def campana_(t,g=.16,f=440,n=2):
    for i in range(n): x=T(2.2); metti(t+i*.52,sum(am*np.sin(2*np.pi*f*r_*x+j)*np.exp(-x*de) for j,(r_,am,de) in enumerate(((.5,.5,1.6),(1,1,2.2),(1.19,.6,2.8),(1.5,.4,3.2),(2,.55,3.6),(2.74,.3,5),(3.76,.2,7))))*np.minimum(1,x*900),g*.45)
def cigolio(t,d=.5,g=.05,f=190):
    x=T(d); q=f*(1+.5*x/d+.08*np.sin(2*np.pi*7*x)); y=sg.sawtooth(2*np.pi*np.cumsum(q)/R)*(.5+.5*np.sign(np.sin(2*np.pi*(38+30*x/d)*x))); metti(t,bp(y,350,2600)*np.sin(np.pi*x/d),g)
def rombo(t,d=2.5,g=.35): x=rum(d); metti(t,sg.sosfilt(sg.butter(3,[28,110],'band',fs=R,output='sos'),x)*np.sin(np.pi*np.clip(T(d)/d,0,1))**.6*3,g)
def cannone(t,g=.6): x=T(1.6); metti(t,np.sin(2*np.pi*np.cumsum(70*np.exp(-x*3)+32)/R)*np.exp(-x*4)+.4*sg.sosfilt(sg.butter(2,500,'low',fs=R,output='sos'),rum(1.6))*np.exp(-x*5)*3,g)
def folla_(t0,t1,g=.05,allegra=0):
    d=t1-t0; y=np.zeros(int(d*R))
    for i in range(int(d*(26 if allegra else 9))):
        q=rg.uniform(0,max(.05,d-.5)); dd=rg.uniform(.18,.5); x=T(dd); f=rg.uniform(150,420 if allegra else 260); v_=sg.sawtooth(2*np.pi*np.cumsum(f*(1+.25*np.sin(np.pi*x/dd)))/R)*np.sin(np.pi*x/dd)**2; ff=rg.uniform(500,1100); k_=int(q*R); m=min(len(v_),len(y)-k_); y[k_:k_+m]+=bp(v_,ff*.7,ff*1.6)[:m]
    amb(t0,t1,y,g,.35)
def zoccoli(t0,t1,g=.1):
    q=t0+.05;j=0
    while q<t1: metti(q,colpo(210 if j%2 else 170,.07)+.5*bp(rum(.07),500,1800)*np.exp(-T(.07)*70),g); q+=(.19 if j%2 else .27); j+=1
muti=[(z('C1.1',-.1),a('C1.6')),(a('D2.0'),z('D2.1',.6))]
for t0,k in sorted(SUONI):
    if k=='zitto' or not 0<t0<FINE: continue
    if k=='legno': metti(t0,colpo(150,.16)+.6*bp(rum(.16),400,2200)*np.exp(-T(.16)*45),.34); u=t0
    elif k=='timbro': metti(t0+.05,colpo(90,.3),.45);metti(t0+.05,bp(rum(.08),300,2500)*np.exp(-T(.08)*60),.1);u=t0
    elif t0-u>.12 and not any(p<t0<q for p,q in muti): metti(t0,pop(),.07);u=t0
for s in SH:
    n,t0,t1=s['n'],s['t'],s['t1']; d=t1-t0
    if n in('an:cgira','an:girav','an:gira'):
        zoccoli(t0,t1,.055); q=t0+.2
        while q<t1-.4: cigolio(q,.45,.022,rg.uniform(150,240)); q+=rg.uniform(.6,1.0)
    if n in('an:sdraia','an:alza','an:alzas','an:leva') and s['vel']>1 or n=='an:leva':
        q=t0+.15
        while q<t1-.5: cigolio(q,.55,.03,rg.uniform(110,190)); q+=rg.uniform(.7,1.1)
    if n in('an:nave','nave_b'): amb(t0,t1,bp(rum(d+.1),180,1200)*(.6+.4*np.sin(2*np.pi*.35*T(d+.1))),.022,.5)
    if n in('cant_g','gara','gara_b'): folla_(t0,t1,.016)
    if n in('an:trionfo','piedi_c','trionfo_b'): folla_(t0,t1,.05 if t0<TF_ else .03,1)
    if n=='lentic': [metti(t0+rg.uniform(0,min(d,1.6)),tic(rg.uniform(1800,4200)),.018) for _ in range(90)]
    if n=='case_giu': [metti(t0+.25+i*.62,colpo(80,.3)+.8*bp(rum(.3),250,2600)*np.exp(-T(.3)*16),.22) for i in range(int(d/.62))]
    if n=='secchi': metti(t0+.1,bp(rum(1.1),700,6000)*np.exp(-((T(1.1)-.25)/.22)**2),.10)
    if n=='messa' : campana_(t0+.3,.05,330,1)
# tromba e campana quando la voce le nomina (B3) e nel grande giorno (C1)
tromba_(z('A1.2',-.9),.03); tromba_(a('B3.2','tira',d=.45),.055); campana_(z('B3.2',.05),.13)
tromba_(z('C1.1',.12),.085); rombo(z('C1.1',1.05),3.6,.5); [cigolio(z('C1.1',1.1+.35*i),.6,.05,rg.uniform(70,150)) for i in range(6)]
rombo(a('C1.3',d=-.2),2.6,.35); rombo(a('C1.4',d=-.1),2.8,.4); [cigolio(a('C1.4',d=.25*i),.5,.055,rg.uniform(90,260)) for i in range(9)]
campana_(a('C1.4','campana',d=.35),.15); x=T(.7); metti(a('C1.5','rotto',d=.1),(np.sin(2*np.pi*1870*x)+.7*np.sin(2*np.pi*2630*x)+.5*np.sin(2*np.pi*3410*x))*np.exp(-x*9)+colpo(120,.7)*.8,.13)
tromba_(a('C1.6',d=.45),.035,((523,.12),(784,.3))); campana_(a('C1.6','campana',d=.35),.07,440,1); tromba_(a('C1.6','tromba',n=1,d=.45),.035,((523,.12),(784,.3))); campana_(a('C1.6','campana',n=1,d=.35),.07,440,1)
for q in(-.05,.2,.55,1.0): cannone(a('C1.8','cannoni',d=q+.1),.34)
tromba_(z('D1.2',.02),.05); rombo(a('D2.0','stanno',d=-.1),1.6,.25)
metti(z('D2.4',-.1),colpo(60,.7),.8); campana_(z('D2.4',.1),.13,392,2); tromba_(a('D2.5','trombe',d=-.1),.04,((392,.14),(523,.14),(659,.14),(784,.28),(659,.14),(784,.5)))
for i in range(10): metti(a('D2.5','tamburi',d=-.1+.19*i),colpo(105 if i%4 else 75,.2),.22)
mix=v[:,None]+mus+fx[:,None];sf.write('mix.wav',mix.astype(np.float32),R,subtype='FLOAT')
def misura(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[1];return float(o.split('I:')[1].split('LUFS')[0]),float(o.split('Peak:')[1].split('dBFS')[0])
J,_=misura('mix.wav');g=-14-J
for _ in range(3):
    subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.74:attack=4:release=80:level=false,aresample=48000','audio.wav'],check=True)
    J,p=misura('audio.wav');g+=-14-J
print('LUFS',J,'picco',p)
