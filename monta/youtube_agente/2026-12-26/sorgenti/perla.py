"""«Il muro davanti al quadro»: palline che rompono 90 mattoni, sotto c'è la Ragazza con l'orecchino. Suono tutto nostro (sintesi). Uso: python3 perla.py s|r"""
import sys,os,json,random
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','motore_short'))
from com import *
import cv2
from perla_sim import *
LAV='/home/claude/lav/'; D=json.load(open(_H+'/perla_sim.json')); FINE=D['fine']; DUR=FINE+11.5
E1,E2,E3,E4=FINE+1.5,FINE+3.3,FINE+5.4,FINE+7.6
def surf(im):
    a=np.dstack([im,np.full(im.shape[:2],255,np.uint8)]).copy(); s=C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_RGB24,im.shape[1],im.shape[0],im.shape[1]*4); return s
IM=cv2.imread(os.environ.get('PERLA',LAV+'perla.jpg')); PX,PY=IM.shape[1]/W,IM.shape[0]/H; QUA=surf(IM)
ROTTO={(i,j):(t,vx,vy) for t,i,j,vx,vy in D['rotti']}; NAT=[0]+sorted(ROTTO[k][0] for k in MOLT if k in ROTTO)
TIN=['#e4572e','#d94a2b','#c93f2c','#ee6a35','#d6532a']
def lg(c,x0,y0,x1,y1,*s):
    g=C.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(p,*rgb(k),a) for p,k,a in s]; c.set_source(g)
def rg(c,x,y,r,*s):
    g=C.RadialGradient(x,y,0,x,y,r); [g.add_color_stop_rgba(p,*rgb(k),a) for p,k,a in s]; c.set_source(g)
def mattone(c,i,j,w,h,t,crepe=0):
    """disegnato centrato sull'origine"""
    x,y=-w/2+2,-h/2+2; w-=4; h-=4
    if (i,j)==ORO:
        lg(c,x,y,x+w,y+h,(0,'#fff3b0',1),(.4,'#f5b820',1),(.55,'#ffe88a',1),(1,'#b9770e',1)); rr(c,x,y,w,h,10); c.fill()
        q=(t*.55)%1.4; c.save(); rr(c,x,y,w,h,10); c.clip(); u=x-40+q*(w+80); c.move_to(u,y); c.line_to(u+22,y); c.line_to(u-14,y+h); c.line_to(u-36,y+h); c.close_path(); col(c,'#ffffff',.75); c.fill(); c.restore()
        rr(c,x+3,y+3,w-6,h-6,8); col(c,'#8a5a08'); c.set_line_width(5); c.stroke(); txt(c,'?',0,26,72,'#7a4a05',f='Fraunces')
        r_=random.Random(4); c.set_line_cap(C.LINE_CAP_ROUND)
        for n in range(min(crepe,6)):
            a=r_.uniform(0,6.28); a=n*2.4+.4; c.move_to(math.cos(a)*50,math.sin(a)*52)
            for k in range(3): a+=r_.uniform(-.5,.5); q=50-(k+1)*8; c.line_to(math.cos(a)*q,math.sin(a)*q)
            col(c,'#3a2204'); c.set_line_width(2.2); c.stroke()
        return
    k=TIN[(i*7+j*13)%5]; kk=rgb(k); lg(c,0,y,0,y+h,(0,k,1),(1,'#8f2a1c',1)); rr(c,x,y,w,h,9); c.fill()
    r_=random.Random(i*31+j); 
    for n in range(9): c.new_sub_path(); c.arc(x+10+r_.random()*(w-20),y+10+r_.random()*(h-20),1.5+r_.random()*3,0,7)
    col(c,'#5e170f',.45); c.fill()
    c.move_to(x+8,y+h-10); c.line_to(x+8,y+8); c.line_to(x+w-8,y+8); col(c,'#ffc49a',.75); c.set_line_width(5); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); c.move_to(x+w-6,y+12); c.line_to(x+w-6,y+h-6); c.line_to(x+12,y+h-6); col(c,'#4f120c',.6); c.stroke()
    if (i,j) in MOLT:
        rg(c,0,0,56,(0,'#fff6c8',.9),(1,'#fff6c8',0)); c.arc(0,0,56,0,7); c.fill()
        for q in range(3): a=-math.pi/2+q*2.094+t*2; c.arc(math.cos(a)*17,math.sin(a)*17,12,0,7); col(c,'#ffffff'); c.fill_preserve(); col(c,INK); c.set_line_width(4); c.stroke()
def sala(c,t):
    lg(c,0,0,0,1920,(0,'#10243f',1),(.6,'#1f4a6b',1),(1,'#17364f',1)); c.paint()
    for i in range(-1,8):
        for j in range(0,13): x=i*160+(j%2)*80; y=j*160+20; c.move_to(x,y-36); c.curve_to(x+26,y-10,x+26,y+16,x,y+36); c.curve_to(x-26,y+16,x-26,y-10,x,y-36); col(c,'#ffffff',.035); c.fill()
    rg(c,540,900,1000,(0,'#ffe9b0',.32),(1,'#ffe9b0',0)); c.paint()
    c.rectangle(0,1700,1080,220); lg(c,0,1700,0,1920,(0,'#6b4427',1),(1,'#3b2413',1)); c.fill(); c.rectangle(0,1680,1080,26); col(c,'#e9dcc0'); c.fill()
def cornice(c):
    c.save(); 
    for d,k0,k1 in((56,'#8a5a12','#f3cf6a'),(44,'#f9e08e','#a86f16'),(26,'#7d4f0e','#e8b944'),(12,'#fff0b0','#b57b1c')):
        lg(c,X0-d,Y0-d,X0+W+d,Y0+H+d,(0,k0,1),(.5,k1,1),(1,k0,1)); rr(c,X0-d,Y0-d,W+2*d,H+2*d,10); c.fill()
    c.restore()
def quadro_(c): c.save(); c.translate(X0,Y0); c.scale(1/PX,1/PY); c.set_source_surface(QUA,0,0); c.get_source().set_filter(C.FILTER_BEST); c.rectangle(0,0,IM.shape[1],IM.shape[0]); c.fill(); c.restore()
def scr(c,ls,y,s,p,ks):
    if p>.02: c.save(); c.translate(515-540*.92,y*.08); c.scale(.92,.92); titolo(c,ls,y,s,p,ks); c.restore()
def lente(e): return ease(e/1.15)
PCX,PCY=X0+800/PX,Y0+832/PY
def draw(c,t,W_,H_):
    n=min(int(t*30),len(D['tr'])-1); ult=t>=FINE-.001
    # tremolio
    sh=0
    for b in D['botte']:
        if 0<=t-b[0]<.18: sh=max(sh,6*(1-(t-b[0])/.18))
    if 0<=t-FINE<.4: sh=22*(1-(t-FINE)/.4)
    vic=ease((t-(FINE-.95))/.8)*(1 if t<FINE else 1-ease((t-FINE)/.35)) # suspense sull'ultimo mattone
    zl=lente(t-E1) if t<E4+.2 else 1-ease((t-E4-.2)/.8)
    z=1+.30*vic+3.0*zl; f=cl((z-1)/3.0) if zl>0 else cl(vic*.45); cx=lerp(540,PCX,min(1,f*1.0 if zl==0 else ease(zl*1.6))); cy=lerp(940,PCY,min(1,f if zl==0 else ease(zl*1.6)))
    ty=lerp(940,860,zl); c.save(); c.translate(lerp(540,540,1)+sh*math.sin(t*90),ty+sh*math.cos(t*77)); c.scale(z,z); c.translate(-cx,-cy)
    sala(c,t); cornice(c); quadro_(c)
    # mattoni
    nb=sum(1 for b in D['botte'] if b[0]<=t); 
    for j in range(NY):
        for i in range(NX):
            k=(i,j); 
            if ROTTO[k][0]<=t: continue
            c.save(); c.rectangle(X0+i*BW,Y0+j*BH,BW,BH); col(c,'#3a1712'); c.fill(); c.translate(X0+(i+.5)*BW,Y0+(j+.5)*BH)
            if k==ORO:
                g=[b[0] for b in D['botte'] if 0<=t-b[0]<.2]; 
                if g: q=1+.16*(1-(t-g[-1])/.2); c.scale(q,q)
            mattone(c,i,j,BW,BH,t,nb if k==ORO else 0); c.restore()
    # calcinacci
    for (i,j),(t0,vx,vy) in ROTTO.items():
        u=t-t0
        if not 0<=u<1.1: continue
        r_=random.Random(i*100+j); oro=(i,j)==ORO; N=26 if oro else 7; x0,y0=X0+(i+.5)*BW,Y0+(j+.5)*BH
        if u<.16: rg(c,x0,y0,95+(260 if oro else 0),(0,'#fff8d8',.85*(1-u/.16)),(1,'#fff8d8',0)); c.arc(x0,y0,360,0,7); c.fill()
        for n_ in range(N):
            ax,ay=r_.uniform(-32,32),r_.uniform(-34,34); vx_=ax*9+vx*.22+r_.uniform(-120,120); vy_=ay*7+vy*.2-220+r_.uniform(-120,60)
            if oro: vx_*=2.4; vy_*=2.0
            x=x0+ax+vx_*u; y=y0+ay+vy_*u+1500*u*u; s=r_.uniform(9,24)*(1-.35*u); c.save(); c.translate(x,y); c.rotate(r_.uniform(-9,9)*u+n_); c.move_to(-s,-s*.7); c.line_to(s*.8,-s); c.line_to(s,s*.6); c.line_to(-s*.5,s); c.close_path(); col(c,(('#f5b820','#ffe88a','#c98512') if oro else TIN)[n_%3],1-cl((u-.75)/.35)); c.fill_preserve(); col(c,'#4f120c' if not oro else '#7a4a05',.8*(1-cl((u-.75)/.35))); c.set_line_width(2.5); c.stroke(); c.restore()
    # palline
    if t<FINE+.9:
        for b in range(len(D['tr'][n])):
            if b and t<NAT[min(b,len(NAT)-1)]: continue
            fuga=max(0,t-FINE)
            for q in range(12,-1,-1):
                m_=n-q
                if m_<0 or len(D['tr'][m_])<=b: continue
                x,y=D['tr'][m_][b]
                if fuga: x+=(x-540)*fuga*3; y-=fuga*900
                a=(1-q/13); 
                if q: c.arc(x,y,R*(.35+.6*a),0,7); col(c,('#ffe27a','#8fe3ff','#ffb0d0','#b8ffb0','#ffffff')[b%5],.30*a); c.fill()
                else:
                    rg(c,x,y,R*2.6,(0,'#ffffff',.55),(1,'#ffffff',0)); c.arc(x,y,R*2.6,0,7); c.fill(); c.arc(x,y,R,0,7); rg(c,x-7,y-8,R*1.7,(0,'#ffffff',1),(.5,('#ffd23f','#59cdf5','#ff7fb0','#7de071','#e8e8ff')[b%5],1),(1,'#4a3320',1)); c.fill_preserve(); col(c,INK); c.set_line_width(4); c.stroke()
    # il cerchio dove dovrebbe esserci il gancio
    if E2-.05<t<E4+.2:
        p=back((t-E2+.05)/.3); c.save(); m_=ease((t-E3)/.35); c.translate(X0+800/PX,Y0+lerp(778,834,m_)/PY); c.scale(p,p); c.arc(0,0,lerp(19,30,m_),0,7); col(c,INK); c.set_line_width(6.5); c.stroke_preserve(); col(c,'#ffd23f'); c.set_line_width(3.6); c.stroke(); c.restore()
    c.restore()
    if 0<=t-FINE<.35: col(c,'#ffffff',.9*(1-(t-FINE)/.35)); c.paint()
    # testi
    if t<FINE:
        a=1-cl((t-(FINE-.9))/.25)
        if a>0:
            if t<5.2: scr(c,['CHE QUADRO C’È','DIETRO IL MURO?'],205,96,1,['#ffffff','#ffd23f'])
            else: scr(c,['E COSA NASCONDE','IL MATTONE D’ORO?'],205,90,back((t-5.2)/.25)*a,['#ffffff','#ffd23f'])
            rest=sum(1 for v in ROTTO.values() if v[0]>t); 
            if a>.5: rr(c,370,322,340,84,22); col(c,INK); c.fill_preserve(); col(c,'#ffd23f'); c.set_line_width(6); c.stroke(); txt(c,str(rest)+(' mattoni' if rest!=1 else ' mattone'),540,382,54,'#ffffff')
    elif t<E1+.1: scr(c,['LA RAGAZZA CON','L’ORECCHINO DI PERLA'],205,80,back((t-FINE-.25)/.3),['#ffffff','#ffd23f'])
    elif t<E2-.1: scr(c,['MA GUARDA','L’ORECCHINO.'],215,100,back((t-E1-.35)/.3),['#ffffff','#ffd23f'])
    elif t<E3-.05: scr(c,['NON HA IL GANCIO.','NON È APPESO A NIENTE!'],215,84,back((t-E2-.05)/.3),['#ffffff','#ffd23f'])
    elif t<E4+.2: scr(c,['E NON È UNA PERLA:','SOLO TOCCHI DI BIANCO'],215,84,back((t-E3)/.3),['#ffffff','#ffd23f'])
    else: scr(c,['LA PERLA?','È UN’ILLUSIONE.'],205,84,back((t-E4-.45)/.3),['#ffffff','#ffd23f'])
    if t>E4+1.4: p=back((t-E4-1.4)/.25); c.save(); c.translate(500,1476); c.scale(p,p); rr(c,-420,-54,840,108,54); col(c,'#ffd23f'); c.fill_preserve(); col(c,INK); c.set_line_width(9); c.stroke(); txt(c,'A che numero l’hai riconosciuta?',0,18,48,INK); c.restore()
    if t>FINE+.4: firma(c,1080,60,62)
# ---------------- suono: marimba a ogni mattone, accordi e battito nostri
def audio(out):
    N=int(DUR*SR); y=np.zeros((N+2*SR,2),np.float32); r=np.random.default_rng(1)
    def add(t,x,g=1.,pan=0.):
        i=int(t*SR); m=min(len(x),len(y)-i); y[i:i+m,0]+=x[:m]*g*(1-max(0,pan)); y[i:i+m,1]+=x[:m]*g*(1+min(0,pan))
    hz=lambda m:440*2**((m-69)/12); tt=lambda d:np.arange(int(d*SR))/SR
    def mar(m,d=.7): t=tt(d); f=hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.10*r.normal(size=len(t))*np.exp(-t*160)).astype(np.float32)
    AC=[(57,60,64,67,71),(53,57,60,64,67),(48,55,60,64,67),(55,59,62,67,69)]; B=2.0; bat=.5
    for k in range(int(DUR/B)+1):
        a=AC[k%4] if k*B<FINE else (AC[2] if k%2 else AC[1]); t=tt(B+.5); env=np.minimum(1,t/.25)*np.minimum(1,(B+.5-t)/.5); lev=.035+.02*min(1,k*B/FINE)
        for m in a:
            for dt,p in((.997,-.5),(1.003,.5)): add(k*B,(np.sin(2*np.pi*hz(m)*dt*t)+.25*np.sin(4*np.pi*hz(m)*dt*t))*env,lev,p)
        add(k*B,np.tanh(1.6*np.sin(2*np.pi*hz(a[0]-12)*t))*env,.07)
    kick=np.sin(2*np.pi*(48*tt(.28)+9*(1-np.exp(-tt(.28)*28))))*np.exp(-tt(.28)*11); hat=np.diff(r.normal(size=int(.05*SR)),prepend=0)*np.exp(-tt(.05)*90)
    for k in range(int(FINE/bat)):
        T_=k*bat
        if T_<FINE-1.0: add(T_,kick,.42); add(T_+.25,hat,.03 if T_<4 else .06); 
        if 8<T_<FINE-1.0: add(T_+.125,hat,.03); add(T_+.375,hat,.03)
    for n,(t,i,j,_,_) in enumerate(D['rotti'][:-1]):
        a=AC[int(t/B)%4]; m=a[(n*2)%5]+12*(1+(n//5)%2); add(round(t/.0625)*.0625,mar(m),.24,(i-4)/6)
    for q,b in enumerate(D['botte']): t=tt(.6); add(b[0],(np.sin(2*np.pi*1318*t)+.6*np.sin(2*np.pi*2093*t)+.4*np.sin(2*np.pi*3170*t))*np.exp(-t*9),.13)
    t=tt(.95); add(FINE-.95,r.normal(size=len(t))*(t/.95)**3,.10)
    t=tt(1.2); add(FINE,r.normal(size=len(t))*np.exp(-t*6),.25); add(FINE,np.sin(2*np.pi*(40*t+14*(1-np.exp(-t*18))))*np.exp(-t*4),.7)
    for n,m in enumerate((72,76,79,84,88,91)): add(FINE+.06*n,mar(m,1.6),.25)
    add(E1,sfx('whoosh'),1.3); add(E2,mar(81,1),.3); add(E2+.12,mar(76,1),.3); add(E3,mar(74,1),.3); add(E3+.12,mar(69,1),.3); add(E4+.2,sfx('whoosh'),1.2); [add(E4+.5+.1*n,mar(m,1.4),.25) for n,m in enumerate((72,79,84))]
    y=y[:N]; f=int(.4*SR); y[-f:]*=np.linspace(1,0,f)[:,None]; (y/np.abs(y).max()*.9).astype(np.float32).tofile(out+'.raw')
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',out+'.raw','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',out],check=True)
if __name__=='__main__':
    TM=[0,1.5,4.6,7,10,12.6,FINE-.15,FINE+.1,FINE+1.1,E2-.3,E2+.8,E3+.9,DUR-.3]
    if sys.argv[1]=='s':
        TM=[float(x) for x in sys.argv[2:]] or TM
        for n in range(0,len(TM),7): stills(draw,TM[n:n+7],1080,1920,LAV+f'perla_{n//7}.jpg',.28)
    else: audio(LAV+'perla.wav'); render(draw,DUR,1080,1920,LAV+'perla_v.mp4',LAV+'perla.wav')
