from disegni import *
import bisect,soundfile as sf
TJ=json.load(open('tempi.json'));R={x['id']:x for x in TJ['righe']};FINE=TJ['fine']
def a(i,w=None,d=0.,n=1):
    r=R[i]
    if w is None:return r['t0']+d
    q=[t for p,t in r['parole'] if p==w]
    if len(q)<n:raise SystemExit(f'parola {w} assente in {i}: '+' '.join(p for p,_ in r['parole']))
    return q[n-1]+d
def z(i,d=0.):return R[i]['t1']+d
def su(t,s=.35):return ss(t/s)
S=[];SC=[]
def sh(t,f,dis=0.):S.append([t,f,dis])
def cam(k,c0,c1,over=None,ease=.5):
    def f(t,D,T):
        c=inter(c0,c1,min(1,t/D),ease);fr=vista(k,c).copy()
        if over:q=over(fr,t,D,T,c);fr=fr if q is None else q
        return fr
    return f
def assoluto(g):return lambda t,D,T:g(t,D,T)
# voce del personaggio -> apertura della bocca
_v,_r=sf.read('voce.wav');_n=_r//25;_e=np.sqrt(np.convolve(_v[:len(_v)//_n*_n].reshape(-1,_n).__pow__(2).mean(1),[.25,.5,.25],'same'));_q=np.zeros_like(_e)
for x in TJ['righe']:
    if x['chi']=='U':i,j=int(x['t0']*25)-1,int(x['t1']*25)+2;_q[max(0,i):j]=_e[max(0,i):j]
_q=np.clip(_q/(np.percentile(_q[_q>0],92) if (_q>0).any() else 1),0,1.15)
def bocca(fr,T,c,testa=0.):
    """muove davvero la bocca dipinta seguendo la voce; testa = piccolo no"""
    k=_q[min(len(_q)-1,int(T*25))];cc=lim(c);s=W/cc[2];x0,y0=pw((2020,2890),c)
    if k<.02 and abs(testa)<.01:return fr
    X0,X1,Y0,Y1=[int(v) for v in (max(0,x0-620*s),min(W,x0+620*s),max(0,y0-900*s),min(H,y0+560*s))]
    if X1-X0<8 or Y1-Y0<8:return fr
    X=xx[Y0:Y1,X0:X1];Y=yy[Y0:Y1,X0:X1];dx,dy=(X-x0)/s,(Y-y0)/s
    g=np.exp(-((dx/120)**2+(dy/165)**2)**1.5);sy=1/(1+.62*k*g);sx=1/(1-.16*k*g)
    g2=np.exp(-((dx/420)**2+((dy+130)/520)**2)**2);mx=X0*0+x0+dx*s*sx-testa*s*g2;my=y0+dy*s*sy-6*s*k*g2
    fr[Y0:Y1,X0:X1]=cv2.remap(fr,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return fr
def parla(no=0.):
    return lambda fr,t,D,T,c:bocca(fr,T,c,no*math.sin(t*9)*math.exp(-t*1.1))
def onde(fr,t,A,cx=960,cy=330):
    """il paesaggio vibra: cerchi che si allargano"""
    d=np.sqrt((xx-cx)**2+((yy-cy)*1.25)**2);w=A*np.sin(d/64-t*7)*np.clip(d/300,0,1);return cv2.remap(fr,(xx+w*(xx-cx)/(d+1)).astype(np.float32),(yy+w*(yy-cy)/(d+1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
# maschera degli schizzi di cera
_L=cv2.cvtColor(cv2.imread('urlo.jpg')[3150:4600,1450:3560],cv2.COLOR_BGR2LAB).astype(np.float32)
_g=cv2.imread('urlo.jpg')[3150:4600,1450:3560].min(2).astype(np.float32);_d=cv2.morphologyEx(cv2.GaussianBlur(_g,(0,0),1),cv2.MORPH_TOPHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35)));_cr=np.hypot(_L[...,1]-128,_L[...,2]-132);CERA=(np.clip((_d-34)/16,0,1)*np.clip((20-_cr)/6,0,1)).astype(np.float32);CERA*=(cv2.GaussianBlur(_L[...,2],(0,0),3)>124);_nn,_lb,_st,_=cv2.connectedComponentsWithStats((CERA>.3).astype(np.uint8));_ok=np.array([False]+[14<q[4]<9000 and not(q[2]>1.7*q[3] and q[2]>40) for q in _st[1:]]);CERA*=cv2.dilate(_ok[_lb].astype(np.uint8),np.ones((3,3)))
_m=np.zeros_like(CERA);cv2.fillPoly(_m,[np.array([[1080,330],[1250,120],[1950,120],[1950,1150],[1000,1150],[1000,700]])],1);cv2.rectangle(_m,(40,30),(190,280),1,-1);cv2.line(_m,(1040,425),(1745,918),0,64);cv2.line(_m,(975,838),(1262,1068),0,64);CERA*=cv2.GaussianBlur(_m,(0,0),12);CERAG=np.clip(cv2.GaussianBlur(cv2.dilate(CERA,np.ones((5,5))),(0,0),9)*2.4,0,1)
def cera(fr,c,u,T,buio=.45):
    if u<=0:return fr
    cx,cy,w=lim(c);s=W/w;A=np.float32([[s,0,W/2+s*(1450-cx)],[0,s,H/2+s*(3150-cy)]]);m=cv2.warpAffine(CERA,A,(W,H))[...,None];g=cv2.warpAffine(CERAG,A,(W,H))[...,None]
    p=u*(.85+.15*math.sin(T*5));f=fr*(1-buio*u*(1-g))+np.array(ORO[::-1])*g*.55*p;f=f*(1-m*p)+np.array([236,250,255])*m*p;return np.clip(f,0,255).astype(np.uint8)
def zoomma(f,x,y,z0,z1):
    def g(t,D,T):
        fr=f(t,D,T);k=z0+(z1-z0)*ss(t/D);X=min(max(x,960/k),W-960/k);Y=min(max(y,540/k),H-540/k);return cv2.warpAffine(fr,np.float32([[k,0,960-k*X],[0,k,540-k*Y]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return g
# ---- scritte
def riga(t,sz,al='l'):
    """*parola* = gialla"""
    pz=[];g=False
    for q in t.split('*'):
        if q:pz.append((q,ORO if g else PAN))
        g=not g
    f=font(FR,sz,800);return pz,sum(f.getlength(q) for q,_ in pz)
def scritta(t0,t1,txt,sz=120,x=110,y=None,al='l',vel=True):
    L=txt.split('\n');lh=int(sz*1.12);y=(1000-lh*len(L)) if y is None else y
    def g(fr,o,T):
        if vel:sfuma_basso(fr,o*.9) if y>560 else None
        k=1+.08*(1-ss((T-t0)/.25))
        for i,l in enumerate(L):
            pz,w=riga(l,sz);X=x if al=='l' else x-w/2 if al=='c' else x-w
            for q,c in pz:
                F=font(FR,sz,800);X+=F.getlength(q)-F.getlength(q.lstrip()) if q.lstrip()!=q else 0;posa(fr,testo(q.strip(),sz,wg=800,col=c,lar=4000),X,y+i*lh+(1-o)*22,o);X+=F.getlength(q.lstrip())
    SC.append((t0,t1,g))
def nota(t0,t1,txt,sz=50,y=994):
    w=font(CS,sz).getlength(txt)
    def g(fr,o,T):
        tela(fr,lambda c:ret(c,40,y-12,w+48,sz+30,(12,14,24),.72,14),o);posa(fr,testo(txt,sz,f=CS,col=(244,238,226),ombra=.3,lar=1840),64,y-2,o)
    SC.append((t0,t1,g))
def battuta(r):
    t0,t1=r['t0']-.1,r['t1']+.4;s=testo('«'+r['testo']+'»',74,f=CI,lar=1560);h=s[1].shape[0]-80;y=1000-h;n=testo('L’URLO',48,wg=750,col=ORO)
    def g(fr,o,T):sfuma_basso(fr,o);posa(fr,n,110,y-66,o);posa(fr,s,110,y,o)
    SC.append((t0,t1,g))
for r in TJ['righe']:
    if r['chi']=='U':battuta(r)
TUT=(1920,2383,9232);SCR=(1055,712,900);VOLTO=(2030,2760,1560);FAC=(2030,2780,1120);DUE=(560,2050,1500);MAC=(2900,3850,1500);CIELO=(1800,760,3200)
def M_(fr,t,D,T,c):return matita(fr,c,1.)
# ---------------- A1: nei primi 10 secondi un cambio al secondo
t=a('A1.0')
sh(0,cam('P',TUT,(1920,2300,8400)))
sh(a('A1.0','frase',-.12),cam('P',(1500,900,3000),(1250,800,2200)))
sh(a('A1.0','matita',-.12),cam('P',(1055,712,1100),SCR,lambda fr,t,D,T,c:matita(fr,c,su(t,.5))))
sh(a('A1.0','chi',-.1),cam('P',FAC,(2030,2780,1020)))
sh(a('A1.0','scritta',-.15,2),cam('P',(1260,700,760),(1290,697,600),M_,ease=0))
sh(a('A1.1',d=-.15),cam('P',(1920,1900,6400),(1700,1200,4200),ease=0))
sh(a('A1.1','rosso',-.1),cam('P',(1200,740,1700),(1060,712,1000),lambda fr,t,D,T,c:matita(fr,c,su(t,.4)),ease=0))
FL=('può','averlo','dipinto','solo','un','pazzo')
def frase_it(i,t1,y=790):
    p=[(w,t) for w,t in R[i]['parole']];q=[k for k in range(len(p)-5) if [w for w,_ in p[k:k+6]]==['puo','averlo','dipinto','solo','un','pazzo']][0];tt=[t for _,t in p[q:q+6]]
    def g(fr,o,T):
        sfuma_basso(fr,o);f=font(FR,102,800);X=960-f.getlength('«Può averlo dipinto solo un pazzo»')/2
        for k,w in enumerate(('«Può ','averlo ','dipinto ','solo ','un ','pazzo»')):
            u=ss((T-tt[k]+.08)/.2);posa(fr,testo(w.strip(),102,wg=800,col=ORO if k==5 else PAN,lar=4000),X,y+(1-u)*24,o*u);X+=f.getlength(w)
    SC.append((tt[0]-.1,t1,g));return tt
tp=frase_it('A1.1',a('A1.2',d=-.1))
sh(a('A1.1','dice',-.15),cam('P',(900,712,820),(1010,712,820),M_,ease=0))
sh(tp[3]-.1,cam('P',(1290,700,620),(1300,700,560),M_))
sh(a('A1.2',d=-.15),cam('P',(1200,900,2700),(1150,860,2300),lambda *k:lente(*k)))
sh(a('A1.2','visitatore',-.4),assoluto(lambda t,D,T:bacheca(t,T,(99999,99999,a('A1.2','visitatore',-.35)))))
sh(a('A1.2','poi',-.1),cam('I',(1055,712,1300),SCR))
nota(a('A1.2','poi',0),a('A1.3',d=-.25),'Effetto nostro sulla foto del quadro, non è la ripresa del museo')
sh(a('A1.3',d=-.2),cam('P',VOLTO,(2030,2770,1380),parla()))
scritta(a('A1.0','chi',-.05),a('A1.1',d=-.1),'*Chi* l’ha scritta?',150)
sh(a('A1.4',d=-.2),cam('P',TUT,(1920,2383,8600)))
sh(a('A1.4','frase',-.15),cam('P',(1055,712,1000),SCR,M_))
sh(a('A1.4','macchie',-.35),cam('P',(2850,3850,1700),MAC,lambda fr,t,D,T,c:cera(fr,c,su(t-.2,.4),T)))
sh(a('A1.4','cartolina',-.3),lambda t,D,T:cartolina(t+.25,D,.5))
nota(a('A1.4','cartolina',.1),a('A1.5',d=-.25),'Disegno nostro')
nota(a('B5.2','schizzi',.2),a('B5.3',d=-.25),'Così lo ha raccontato lui, Charles Hill')
scritta(a('C3.3','trovano',-.15),z('C3.3',.3),'Calligrafia *identica*',130)
sh(a('A1.5',d=-.2),cam('P',(1920,2383,7600),(1980,2600,4200)))
for k,(w,n) in enumerate((('frase','1'),('macchie','2'),('cartolina','3'))):
    t1=(a('A1.4','macchie',-.4),a('A1.4','cartolina',-.35),a('A1.5',d=-.25))[k];SC.append((a('A1.4',w,-.1),t1,lambda fr,o,T,n=n:posa(fr,testo(n,300,wg=850,col=ORO),90,30,o)))
nota(a('A1.2',d=.05),a('A1.2','visitatore',-.45),'«Kan kun være malet af en gal Mand!»',68,960)
scritta(a('A1.4','misteri',-.1),a('A1.4','frase',-.2),'*3* misteri',190)
scritta(a('A1.5','uno',0),z('A1.5',.4),'*Uno* l’ha salvato',150)
nota(a('B5.6','frase',-.2),z('B5.6',.2),'«Kan kun være malet af en gal Mand!»',68,960)
nota(a('A1.1',d=0),a('A1.1','dice',-.1),'Tratti a matita rinforzati da noi, per renderli leggibili')
# ---------------- A2
sh(a('A2.0',d=-.5),cam('P',(2030,2900,3000),(2030,2800,1900)),.35)
sh(a('A2.0','urlando',-.3),cam('P',FAC,(2020,2860,860)))
sh(a('A2.1',d=-.25),cam('P',(2030,2760,1500),(2030,2760,1460),parla(26)))
sh(a('A2.2','guardate',-.25),cam('P',(2030,2850,1800),(2030,2860,1560)))
sh(a('A2.2','tappando',-.3),cam('P',(2260,2880,1250),(2290,2860,1080)))
sh(a('A2.2','orecchie',.45),cam('P',(2030,2760,1700),(2030,2760,1500)))
scritta(a('A2.2','tappando',-.1),a('A2.3',d=-.2),'Si tappa le *orecchie*',130)
sh(a('A2.3',d=-.2),cam('P',(1200,2600,3600),(1000,2400,2600)),.3)
scritta(a('A2.3','milleottocentonovantadue',-.1) if any(p=='milleottocentonovantadue' for p,_ in R['A2.3']['parole']) else a('A2.3',d=1.),a('A2.3','passeggiata',.7),'*1892*',190)
sh(a('A2.3','amici',-.5),cam('P',(480,2100,1900),DUE))
def sangue(fr,t,D,T,c):
    u=ss((t-.2)/1.6);h=(yy<pw((0,1500),c)[1]).astype(np.float32);k=(cv2.GaussianBlur(h,(0,0),40)*u*.42)[...,None];return np.clip(fr*(1-k)+np.array([10,18,205])*k*(.6+fr.mean(2,keepdims=True)/255),0,255).astype(np.uint8)
sh(a('A2.3','diventa',-.6),cam('P',(1700,900,2900),(1800,760,3600),sangue))
sh(a('A2.3','amici',-.5,2),cam('P',(700,2150,2000),(330,1980,1150)))
sh(a('A2.3','lui',-.15),cam('P',(2030,3300,2500),(2030,3000,1900)))
sh(a('A2.3','staccionata',-.5),cam('P',(1000,2700,1800),(2100,3500,2000),ease=.8))
sh(a('A2.3','trema',-.25),cam('P',FAC,FAC,lambda fr,t,D,T,c:cv2.warpAffine(fr,np.float32([[1.02,0,-19+5*math.sin(t*41)],[0,1.02,-11+4*math.sin(t*53)]]),(W,H))))
sh(a('A2.3','urlo',-.5),cam('P',(1900,1500,4600),(1900,1900,6600),lambda fr,t,D,T,c:onde(fr,t,17*ss(t/1.),960,250)))
sh(z('A2.3',.25),cam('P',(900,2100,2600),DUE))
sh(a('A2.4','tirano',-.2),cam('P',(400,1980,1250),(330,1960,1000)))
sh(a('A2.4','bocca',-.9),cam('P',(2020,2900,900),(2020,2900,700)))
sh(a('A2.4','entra',-.3),cam('P',(2030,2700,2700),(2030,2740,1900),lambda fr,t,D,T,c:onde(fr,-t,9*ss(t/.6),960,560)))
sh(a('A2.5',d=-.2),cam('P',VOLTO,(2030,2770,1400),parla()))
sh(a('A2.6',d=-.25),cam('P',(1200,700,2700),(2300,800,2700),ease=.2),.3)
sh(a('A2.6','polvere',-.5),lambda t,D,T:vulcano(t+.6,D))
sh(a('A2.6','tramonti',-.5),cam('P',(1900,800,3400),(1900,800,2600)))
sh(a('A2.6','nuvole',-.6),lambda t,D,T:madreperla(t,D),.3)
sh(a('A2.6','onde',-.6),cam('P',(1500,700,2000),(2300,820,2000),ease=.2))
scritta(a('A2.6','polvere',0),a('A2.6','tramonti',-.55),'*1883*: il vulcano?',130);scritta(a('A2.6','nuvole',.1),a('A2.6','onde',-.65),'Le *nuvole* madreperla?',130)
# ---------------- B1
sh(a('B1.0',d=-.6),cam('P',(2600,3500,3400),MAC),.35)
sh(a('B1.0','schizzi',-.25),cam('P',(2950,3850,1100),(3000,3900,900),lambda fr,t,D,T,c:cera(fr,c,su(t,.6),T)))
sh(a('B1.0','addosso',-.4),cam('P',(1600,3350,900),(1565,3290,700),lambda fr,t,D,T,c:(cera(fr,c,su(t-.2,.4),T,.3))))
sh(a('B1.1',d=-.2),cam('P',(2030,2900,1900),(2030,2850,1750),parla()))
sh(a('B1.2',d=-.25),cam('P',(2700,3500,2600),(2800,3600,2300),lambda fr,t,D,T,c:tela(fr,lambda q:gabbiano(q,-200+t*560,380-90*math.sin(t*1.7),1.9,t))))
sh(a('B1.2','munch',-.35),lambda t,D,T:quadri_neve(t,D),.25)
sh(a('B1.3',d=-.3),cam('P',(2850,3900,2000),(2850,3850,1300)),.3)
scritta(a('B1.3',d=.1),a('B1.3','per',-.3),'*2016*',190)
sh(a('B1.3','ma',-.2),lambda t,D,T:bilancia(t,D,T))
_t=a('B1.3','cosi',-.4)
sh(_t,lambda t,D,T:scienziato(t,D,a('B1.3','teatro',-1.2)-_t,a('B1.3','vicino',-.4)-_t),.25)
scritta(a('B1.3','teatro',-.1),a('B1.3','vicino',-.55),'Campione *1*',110,y=60);scritta(a('B1.3','vicino',.2),a('B1.4',d=-.3),'Campione *2*',110,y=60)
sh(a('B1.4',d=-.25),cam('P',(3000,3560,800),(2990,3560,560),lambda fr,t,D,T,c:ellisse(fr,*pw((2990,3560),c),150,150,(t-.3)/.6)))
sh(a('B1.4','germania',-.3),lambda t,D,T:raggio(t,D,2))
_t2=a('B1.4','risultato',-.3);sh(_t2,lambda t,D,T:confronto(T-_t2,D,a('B1.4','c',-.3) -_t2 if any(p=='c' for p,_ in R['B1.4']['parole']) else 1.,a('B1.5',d=-.05)-_t2))
sh(a('B1.5','candela',-.5),cam('P',(2950,3850,1300),(2950,3850,1000),lambda fr,t,D,T,c:cera(fr,c,1,T,.6)),.2)
scritta(a('B1.5','candela',-.3),a('B2.0',d=-.4),'Cera di *candela*',160)
nota(a('B1.4','germania'),a('B1.5','candela',-.5),'Schema semplificato, disegno nostro')
def bilancia(t,D,T):
    fr=sfum((40,52,84),(22,28,48));tela(fr,lambda c:[fascia(c,100+i*150,30,40,BLU,t,i,a=.25) for i in range(7)]);pitt(fr)
    c=(3000,3700,900);im=vista('P',c)[90:990,420:1500];attacca(fr,im,560,520,700,-2,su(t),bordo=((250,243,228),14))
    im2=np.full((900,1080,3),(120,96,70),np.uint8);u=su(t-.5)
    if u>0:
        attacca(fr,im2,1360,520,700,2,u,bordo=((250,243,228),14));tela(fr,lambda q:gabbiano(q,1360,450,1.7,t),u)
        posa(fr,testo('=',220,wg=800,col=ORO),960,520,u,True);posa(fr,testo('?',200,wg=800,col=ORO),1360,690,u,True)
    return fr
# ---------------- B2
_t3=a('B2.0',d=-.5);sh(_t3,lambda t,D,T:candela(t,D,a('B2.0','soffio',-.1)-_t3),.4)
sh(a('B2.0','movimento',-.3),zoomma(lambda t,D,T:candela(T-_t3,D,a('B2.0','soffio',-.1)-_t3),1020,560,1.12,1.3))
sh(a('B2.0','che',-.2),cam('P',(3560,3300,1500),(3600,4100,1100)))
scritta(a('B2.0','pezzo',-.2),a('B2.1',d=-.2),'Un pezzo di *cartone*',130)
sh(a('B2.1',d=-.25),cam('P',(1920,2700,5200),(2100,2900,3800)))
sh(a('B2.1','cera',-.2),cam('P',(2990,3600,800),(2990,3700,700),lambda fr,t,D,T,c:cera(fr,c,su(t,.4)*.8,T)))
sh(a('B2.2',d=-.25),cam('P',(2700,3900,1500),(2800,4000,1300)))
sh(a('B2.2','giorno',-.3),cam('P',(2950,3850,1500),(2950,3850,1100),lambda fr,t,D,T,c:cera(fr,c,1,T,.62*ss(t/1.5))))
sh(a('B2.2','cantina',-.4),lambda t,D,T:cantina(t,99,999),.3)
sh(a('B2.3',d=-.2),cam('P',(2030,2820,1700),(2030,2780,1500),lambda fr,t,D,T,c:bocca((fr*(.45+.2*VIG3)).astype(np.uint8),T,c)))
# ---------------- B3
_t4=a('B3.0',d=-.6)
def K():return dict(arriva=a('B3.1',d=.1)-_t4,cade=a('B3.1','cade',-.1)-_t4,sale=a('B3.2',d=.1)-_t4,rompe=a('B3.2','rompe',.1)-_t4,scivola=a('B3.2','scivolare',-.1)-_t4)
KK=K();_ar=2.3
def fur(t,D,T):
    q=T-_t4;k=dict(KK);k['arriva']=KK['arriva'];d=KK['arriva']-_ar
    if q<KK['arriva']:q=max(0,q-(a('B3.0','uomini',-.6)-_t4));k['arriva']=max(1.5,KK['arriva']-(a('B3.0','uomini',-.6)-_t4));return furto(min(q,k['arriva']-.01),k)
    return furto(q,k)
def alba(t,D,T):
    return furto(-1.5,dict(arriva=99,cade=100,sale=101,rompe=102,scivola=103)) if False else _facciata(t)
def _facciata(t):
    fr=furto(0.001,dict(arriva=9,cade=100,sale=101,rompe=102,scivola=103));return fr
sh(_t4,zoomma(alba,900,500,1.02,1.12),.4)
scritta(a('B3.0',d=.1),a('B3.0','quel',-.2),'Febbraio *1994*',160)
sh(a('B3.0','quel',-.2),lambda t,D,T:olimpia(t,D),.25)
def olimpia(t,D):
    fr=sfum((70,110,168),(214,226,240),0,760)
    def f(c):
        po(c,[(0,820),(380,420),(700,700),(1060,300),(1500,720),(1920,470),(1920,1080),(0,1080)],(236,242,250));po(c,[(1060,300),(1500,720),(1290,740),(1120,560)],(190,206,228));po(c,[(380,420),(700,700),(520,700)],(190,206,228));po(c,[(0,930),(1920,860),(1920,1080),(0,1080)],(248,250,253))
        u=t/3.6;x=1500-1300*u;y=520+430*u+40*math.sin(u*7);persona(c,x,y+60,.8,(190,56,40),None,.8,(.9,1.2),'berretto',-1);li(c,[(x-120,y+76),(x+110,y+42)],(30,34,54),12);neve(c,t,120)
    return pitt(tela(fr,f))
sh(a('B3.0','oslo',-.3),zoomma(fur,1500,820,1.45,1.25),.2)
sh(a('B3.1',d=-.05),zoomma(fur,1020,700,1.3,1.35))
sh(a('B3.2',d=-.1),zoomma(fur,1060,640,1.3,1.5))
sh(a('B3.2','rompe',-.25),zoomma(fur,960,480,1.9,2.1))
def filo(fr,t,D,T,c):
    fr=cv2.warpAffine(fr,np.float32([[1,0,0],[0,1,330]]),(W,H),borderMode=cv2.BORDER_REPLICATE);x,_=pw((1920,0),c);y=pw((0,60),c)[1]+330;u=ss((t-.55)/.15)
    def f(q):
        for d in (-260,260):
            li(q,[(960,-20),(960+d*.35,y*.35),(x+d,y)],(210,214,224),8) if u<=0 else (li(q,[(960,-20),(960+d*.2,y*.28)],(210,214,224),8),li(q,[(x+d,y),(x+d*1.1,y-60)],(210,214,224),8))
        o=.35*(1-u);
        for s in (-1,1):li(q,[(960+s*10,y*.35),(1120,y*.35-90-s*70*(o+.1)*2)],(200,60,44),20)
    return tela(fr,f)
sh(a('B3.2','taglia',-.15),cam('P',(1920,700,5400),(1920,640,5000),filo))
sh(a('B3.2','fa',-.1),zoomma(fur,1080,660,1.35,1.3))
def cron(t,D,T):
    fr=fur(t,D,T);t0=a('B3.2','cinquanta',-.6);return orologio((fr*.5).astype(np.uint8),ss((T-t0)/1.5),su(T-t0+.2),960,520,300)
sh(a('B3.2','cinquanta',-.5),cron,.2);scritta(a('B3.2','cinquanta',0),a('B3.2','allarme',-.4),'*50* secondi',170)
def allarme(t,D,T):
    fr=_furto_fine(T);k=.5+.5*math.sin(t*6);m=np.exp(-(((xx-300)/900)**2+((yy-400)/700)**2))[...,None];return np.clip(fr+np.array([20,10,120])*k*m*.8+np.array([130,30,10])*(1-k)*m[:,::-1]*.8,0,255).astype(np.uint8)
def _furto_fine(T):return furto(200,dict(arriva=1,cade=2,sale=3,rompe=4,scivola=99999,via=1)) 
sh(a('B3.2','allarme',-.3),zoomma(allarme,960,540,1.02,1.1),.2)
sh(a('B3.3',d=-.3),lambda t,D,T:cartolina(t,D,a('B3.3','grazie',-.1)-a('B3.3',d=-.3)),.25)
nota(a('B3.3',d=.3),z('B3.3',.1),'Disegno nostro, testo tradotto')
sh(a('B3.4',d=-.2),cam('P',(2030,2850,1900),(2030,2820,1700),parla()))
# ---------------- B4
sh(a('B4.0',d=-.5),cam('P',TUT,(1920,2383,8200)),.3)
def sparito(fr,t,D,T,c):
    u=ss((T-a('B4.0','sparito',-.1))/.6);x0,y0=pw((0,0),c);x1,y1=pw((QW,QH),c);k=np.zeros((H,W),np.float32);k[max(0,int(y0)):int(y1),int(x0):int(x1)]=u;return np.clip(fr*(1-k[...,None])+np.array([70,54,44])*k[...,None]*(.8+.2*TEX),0,255).astype(np.uint8) if u<=0 else _vuoto(fr,k,u,x0,y0,x1,y1)
def _vuoto(fr,k,u,x0,y0,x1,y1):
    f=np.clip(fr*(1-k[...,None])+np.array([70,54,44])*k[...,None]*(.8+.2*TEX),0,255).astype(np.uint8)
    def g(c):c.rectangle(x0+6,max(12,y0+6),x1-x0-12,min(H-24,y1-y0-12));c.set_dash([18,16]);c.set_line_width(6);col(c,(190,198,214),.8*u);c.stroke()
    tela(f,g);posa(f,testo('?',330,wg=850,col=ORO,ombra=.3),(x0+x1)/2,520,u,True);return f
S[-1][1]=cam('P',TUT,(1920,2383,8200),sparito)
sh(a('B4.0','passano',-.2),lambda t,D,T:calendario(t,D),.2)
def calendario(t,D):
    fr=sfum((40,48,76),(20,26,44));tela(fr,lambda c:[fascia(c,100+i*150,30,40,BLU,t,i,a=.25) for i in range(7)]);pitt(fr,False)
    for i,m in enumerate(('febbraio','marzo','aprile','maggio')):
        o=su(t-i*.32,.25)
        if o>0:
            im=np.full((420,380,3),(214,234,244),np.uint8);im[:96]=(44,66,206);A=Image.fromarray(im[:,:,::-1].copy());d=ImageDraw.Draw(A);f=font(FR,62,750);d.text(((380-f.getlength(m))/2,8),m,font=f,fill=(250,243,228))
            for g in range(28):x,y=34+g%7*46,130+g//7*66;(d.line((x,y,x+30,y+30),fill=(206,66,38),width=6),d.line((x+30,y,x,y+30),fill=(206,66,38),width=6)) if i<3 else d.ellipse((x+4,y+4,x+24,y+24),outline=(120,110,110),width=4) if g!=6 else d.ellipse((x-4,y-4,x+34,y+34),fill=(244,197,66))
            attacca(fr,np.asarray(A)[:,:,::-1].copy(),320+i*425,540,370,(-3,2,-1,3)[i],o)
    return fr
_t5=a('B4.0','compratore',-.6);sh(_t5,lambda t,D,T:tessera(T-_t5,D,a('B4.1','perche',.4)-_t5 if any(p=='poliziotto' for p,_ in R['B4.1']['parole']) is False else a('B4.1','poliziotto',-.35)-_t5),.2)
sh(a('B4.0','pagare',-.6),lambda t,D,T:soldi(t,D),.2)
def soldi(t,D):
    fr=sfum((58,44,40),(26,22,28));
    def f(c):
        ret(c,0,820,W,260,(74,50,40));persona(c,560,840,1.35,(34,40,62),None,0,(1.2,.2),'bombetta',1,(120,130,160));persona(c,1430,840,1.35,(48,32,36),None,0,(1.2,.2),'cappuccio',-1,(170,110,90))
        x=960;ret(c,x-190,600,380,250,(96,62,42),1,18);ret(c,x-60,570,120,40,(60,40,32),1,10)
        for i in range(4):ret(c,x-160+i*82,560-40*ss((t-.3)/.5),74,110,(110,156,110),1,6);ret(c,x-160+i*82,590-40*ss((t-.3)/.5),74,16,CARTA)
        ret(c,x-190,640,380,210,(120,78,52),1,18)
    return pitt(tela(fr,f))
sh(a('B4.1',d=-.25),lambda t,D,T:tessera(T-_t5+0,D,a('B4.1','poliziotto',-.35)-_t5),.2)
nota(_t5+.3,a('B4.0','pagare',-.7),'Biglietto inventato da noi')
sh(a('B4.2',d=-.3),lambda t,D,T:casa(t,D),.25)
_t6=a('B4.2','cantina',-.3);sh(_t6,lambda t,D,T:cantina(T-_t6,a('B4.2','toglie',-.1)-_t6,9999),.25)
sh(a('B4.3',d=-.2),zoomma(lambda t,D,T:cantina(9,0,9999),960,560,1.15,1.75))
nota(a('B4.2','dietro',-.2),a('B4.3','altro',-.25),'Il retro è una nostra ricostruzione libera')
def scarto(t,D,T):
    fr=sfum((46,42,50),(20,20,28));pitt(fr,False);attacca(fr,RETRO,960,540,760*(1+.05*t/D),-2);u=ss((t-.35)/.25);v=ss((t-.65)/.25)
    def f(c):
        if u>0:li(c,[(640,170),(640+640*u,170+740*u)],ROSSO,34)
        if v>0:li(c,[(1280,170),(1280-640*v,170+740*v)],ROSSO,34)
    return tela(fr,f)
sh(a('B4.3','scartato',-.35),scarto,.15)
scritta(a('B4.3','altro',-.1),a('B4.3','scartato',-.4),'Un *altro* Urlo',140)
# ---------------- B5
_t7=a('B5.0',d=-.45)
sh(_t7,zoomma(lambda t,D,T:cantina(T-_t7+5,-5,a('B5.0','volta',-.2)-_t7+5),960,560,1.1,1.35),.3)
sh(a('B5.0','copia',-.9),lambda t,D,T:copie(t,D),.2)
def copie(t,D):
    fr=sfum((44,40,52),(20,20,30));pitt(fr,False)
    for i in range(3):attacca(fr,MINI,420+i*540,520,430,(-3,1,3)[i],su(t-i*.12,.25));
    if t>.35:posa(fr,testo('?',330,wg=850,col=ORO),960,540,su(t-.35),True)
    return fr
sh(a('B5.0','casa',-.5),cam('P',(1920,2700,3600),(2400,3200,2600),lambda fr,t,D,T,c:(fr*(.4+.6*np.exp(-(((xx-960)/520)**2+((yy-540)/420)**2))[...,None])).astype(np.uint8)))
sh(a('B5.1',d=-.2),cam('P',(2700,3700,2100),MAC,lambda fr,t,D,T,c:cera(fr,c,su(t,.3),T,.55)))
scritta(a('B5.1',d=0),z('B5.1',.45),'Le *macchie*',190)
_a=cv2.imread('urlo.jpg');_k=np.zeros(_a.shape[:2],np.uint8);_k[3150:4600,1450:3560]=(cv2.dilate(CERA,np.ones((9,9)))>.12)*255
_pul=cv2.inpaint(_a[3100:4650,1400:3600],_k[3100:4650,1400:3600],7,cv2.INPAINT_TELEA);_fa=_a.copy();_fa[3100:4650,1400:3600]=_pul
def _tinta(q):
    q=cv2.convertScaleAbs(q,alpha=1.12,beta=3);h=cv2.cvtColor(q,cv2.COLOR_BGR2HSV).astype(np.float32);h[...,1]=np.clip(h[...,1]*1.08,0,255);return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
MINIF=_tinta(cv2.resize(_fa,(800,993),interpolation=cv2.INTER_AREA));_zone=[cv2.resize(_tinta(i[3320:4420,2380:3480]),(440,440),interpolation=cv2.INTER_AREA) for i in (_a,_fa)];del _a,_fa,_k,_pul
def lentina(fr,im,x,y,R0,o,rgb):
    d=np.sqrt((xx-x)**2+(yy-y)**2);m=np.clip((R0-d)/2,0,1)[...,None]*o;p=cv2.warpAffine(im,np.float32([[R0/220,0,x-R0],[0,R0/220,y-R0]]),(W,H));k=np.clip((10-np.abs(d-R0-5))/2,0,1)[...,None]*o
    fr[:]=((fr*(1-m)+p*m)*(1-k)+np.array(rgb[::-1])*k).astype(np.uint8)
def falsario(t,D,T):
    fr=sfum((58,48,50),(26,22,28));pitt(fr,False);attacca(fr,MINI,520,520,640,-2,1,bordo=((250,243,228),8));attacca(fr,MINIF,1400,520,640,2,1)
    u=ss((T-a('B5.2','rifa',.0))/.5);v=ss((T-a('B5.2','firma',-.3))/.4);w=ss((T-a('B5.2','schizzi',-.1))/.4)
    for x,s in ((520,'vero'),(1400,'falso')):posa(fr,testo(s,64,wg=750),x,975,1,True)
    q=lambda X,Y,cx,ang:(cx+(X/QW-.5)*640,520+(Y/QH-.5)*794)
    if w<=0:
        if u>0 and v<=0:
            for cx in (520,1400):ellisse(fr,cx,245,300,125,u)
        if v>0:
            for cx in (520,1400):ellisse(fr,*q(400,4630,cx,0),110,42,v)
    else:
        lentina(fr,_zone[0],620,560,300,w,ORO);lentina(fr,_zone[1],1500,560,300,w,(226,60,40))
    return fr
sh(a('B5.2',d=-.25),falsario,.2)
sh(a('B5.3',d=-.2),cam('P',(2200,3200,2600),(2750,3700,1700),lambda fr,t,D,T,c:(fr*(.35+.65*np.exp(-(((xx-960)/560)**2+((yy-540)/460)**2))[...,None])).astype(np.uint8)))
sh(a('B5.3','macchie',-.25),cam('P',(2950,3850,1300),(2950,3850,1050),lambda fr,t,D,T,c:cera(fr,c,su(t,.3),T,.6)))
sh(a('B5.3','urlo',-.35),cam('P',(1920,2383,7000),(1920,2383,8800)))
scritta(a('B5.3','urlo',-.1),a('B5.4',d=-.2),'È *lui*',190)
sh(a('B5.4',d=-.2),cam('P',(1950,3000,1900),(2000,2950,1700),parla()))
sh(a('B5.5',d=-.2),cam('P',(1920,2383,8000),(1920,2383,9232)))
_t8=a('B5.5','quattro',-.3);sh(_t8,lambda t,D,T:tribunale(T-_t8,D,a('B5.5','tre',-.3)-_t8,0),.2)
_t9=a('B5.5','motivo',-.3);sh(_t9,lambda t,D,T:tessera_r(T-_t9,D),.2)
def tessera_r(t,D):
    fr=tessera(.5,D,99);u=ss((t-1.6)/.35);
    if u>0:tela(fr,lambda c:li(c,[(450,452),(450+1010*u,452-54*u)],ROSSO,12))
    return fr
scritta(a('B5.5','tre',-.1),a('B5.5','motivo',-.4),'4 condannati, *3* liberi',110,y=70)
sh(a('B5.6',d=-.25),cam('P',(1920,2383,8800),(1500,1500,4600)),.25)
sh(a('B5.6','frase',-.3),cam('P',(1055,712,1300),SCR,M_))
sh(a('B5.6','conosceva',-.7),cam('P',(1300,700,640),(1300,700,560),M_))
# ---------------- C1
sh(a('C1.0',d=-.5),cam('P',(1055,712,900),(1300,700,600),M_),.35)
scritta(a('C1.0',d=-.1),a('C1.0','milleottocentonovantacinque',-.3) if any(p=='milleottocentonovantacinque' for p,_ in R['C1.0']['parole']) else a('C1.0','munch',-1.8),'Chi è *stato*?',160)
_t10=a('C1.0','pazzo',.8);sh(_t10,lambda t,D,T:mostra(t,D),.25)
def mostra(t,D):
    fr=sfum((132,70,54),(92,46,40),0,820)
    def f(c):
        ret(c,0,830,W,250,(70,46,38))
        for x in (120,1560):ret(c,x,220,250,320,(150,108,60));ret(c,x+16,236,218,288,(VERDE if x<500 else BLU));c.save();c.rectangle(x+16,236,218,288);c.clip();[fascia(c,260+j*52,12,20,(OCRA,CARTA)[j%2],0,j,x-60,x+300,.8,120) for j in range(6)];c.restore()
    tela(fr,f);attacca(fr,MINI,960,430,500,0,bordo=((150,108,60),18))
    def g(c):
        for i,(x,cp,s) in enumerate(((380,'cilindro',1),(560,'capelli',1),(760,'bombetta',1),(1180,'cilindro',-1),(1370,'capelli',-1),(1560,'bombetta',-1))):
            w=1.4+.4*math.sin(t*4+i*2) if i in (0,3,5) else .3;persona(c,x,1010,1.05,(26,22,32),None,.1,(.3,w),cp,s,(196,130,96),cp=='capelli')
    return pitt(tela(fr,g))
scritta(a('C1.0','munch',-.2) if a('C1.0','munch')>_t10+1 else _t10+.5,a('C1.0','critico',-.4),'*1895*, la prima volta a casa',96,y=60)
sh(a('C1.0','critico',-.3),lambda t,D,T:giornale(t,D,a('C1.0','uomo',-.2)-a('C1.0','critico',-.3)),.2)
nota(a('C1.0','critico',0),a('C1.0','primo',-.4),'Parole riassunte da una recensione dell’epoca (H. Grosch)')
_ti=[a('C1.0','primo',-.2),a('C1.1','secondo',-.2),a('C2.0','visitatore',-.2)]
sh(_ti[0]-.1,lambda t,D,T:bacheca(t,T,_ti),.2)
sh(a('C1.1',d=-.3),zoomma(lambda t,D,T:dibattito(t,D),960,540,1.0,1.08),.3)
sh(a('C1.1','sostiene',-.4),zoomma(lambda t,D,T:dibattito(t+4,D),560,470,1.7,1.85))
sh(a('C1.1','secondo',-.35),lambda t,D,T:bacheca(t,T,_ti),.2)
def fumetto(t0,t1,txt):SC.append((t0,t1,lambda fr,o,T:posa(fr,testo(txt,96,f=CI,lar=900),1190,250,o)))
fumetto(a('C1.1','autore',-.3),a('C1.1','secondo',-.45),'l’autore non è\nsano di mente')
nota(a('C1.1','autore',-.3),a('C1.1','secondo',-.45),'Parole riassunte, non una citazione')
nota(_ti[0]+.2,a('C1.1',d=-.35),'I sospettati li mettiamo in fila noi')
nota(a('C2.1',d=0),a('C2.1','secolo',-.45),'I sospettati li mettiamo in fila noi')
# ---------------- C2
_an=[(1893,'dipinge l’Urlo'),(1895,'la prima mostra a casa'),(1904,'qualcuno nota la scritta')];_t11=a('C2.0',d=-.4);sh(_t11,lambda t,D,T:linea(t+3,D,_an,(0,.6,3.6)),.3)
sh(a('C2.0','quadro',-.3),lambda t,D,T:mostra(t,D),.2)
def lente(fr,t,D,T,c):
    x,y=pw((720+560*ss(t/max(1,D-.6)),705),c);r=250;B=matita(vista('P',(720+560*ss(t/max(1,D-.6)),705,820)).copy(),(720+560*ss(t/max(1,D-.6)),705,820),1.);d=np.sqrt((xx-x)**2+(yy-y)**2);m=np.clip((r-d)/2,0,1)[...,None]
    p=cv2.warpAffine(B,np.float32([[1,0,x-960],[0,1,y-540]]),(W,H));fr=(fr*(1-m)+p*m).astype(np.uint8);k=np.clip(1-np.abs(d-r-10)/10,0,1)[...,None];fr=(fr*(1-k)+np.array(ORO[::-1])*k).astype(np.uint8);return tela(fr,lambda q:li(q,[(x+185,y+185),(x+330,y+330)],OCRA,34))
sh(a('C2.0','critico',-.3),cam('P',(1200,900,2700),(1150,860,2300),lente))
sh(a('C2.0','spiegazione',-.3),cam('P',(1000,712,1000),(1150,705,900),M_))
sh(a('C2.0','visitatore',-.35),lambda t,D,T:bacheca(t,T,_ti),.2)
sh(a('C2.0','matita',-.5),lambda t,D,T:vandalo(t,D),.2)
def vandalo(t,D):
    c=(1055,712,1500);fr=matita(vista('P',c).copy(),c,1,min(1,t/max(1,D-.4)));x,y=pw((710+690*min(1,t/max(1,D-.4)),700),c);y+=10*math.sin(t*22)
    def f(q):
        li(q,[(x+90,y+70),(x+900,y+760)],(22,20,30),190);ce(q,x+128,y+110,92,PELLE);li(q,[(x,y),(x+190,y+60)],(222,150,50),26);li(q,[(x,y),(x+26,y+9)],(40,36,40),14)
        for i in range(3):li(q,[(x+60+i*26,y+44+i*28),(x+126+i*22,y+72+i*32)],PELLE,38)
    return tela(fr,f)
sh(a('C2.1',d=-.25),lambda t,D,T:zoom_b(t,D,T),.2)
def zoom_b(t,D,T,fisso=None):
    fr=bacheca(t,T,_ti);i=fisso if fisso is not None else 0 if T<a('C2.1','studente',-.15) else 1 if T<a('C2.1','sconosciuto',-.15) else 2;x=370+i*590
    if True:m=np.exp(-((((xx-x)/300)**4+((yy-730)/340)**4)))[...,None];fr=(fr*(.38+.62*m)).astype(np.uint8)
    return fr
sh(a('C2.1','secolo',-.4),lambda t,D,T:zoom_b(t,D,T,2),.2)
sh(a('C2.1','voi',-.2),lambda t,D,T:(bacheca(9,T,_ti)*np.where(yy<440,.3,.95)[...,None]).astype(np.uint8),.15);scritta(a('C2.1','voi',-.1),a('C3.0',d=-.35),'*Voi* chi scegliete?',150,y=70,x=960,al='c')
# ---------------- C3
sh(a('C3.0',d=-.45),cam('P',(1920,2383,9232),(1800,2100,7000)),.35)
def infra(fr,t,D,T,c):
    u=(T-a('C3.0','infrarosso',-.1))/2.6
    if u<=0:return fr
    B=vista('I',c);x=-80+u*(W+160);m=np.clip((x-xx)/4,0,1)[...,None];fr=fr*(1-m)+B*m;k=np.exp(-((xx-x)/30)**2)[...,None];return np.clip(fr*(1-k)+np.array([90,80,255])*k,0,255).astype(np.uint8)
sh(a('C3.0','fotografa',-.4),cam('P',(1500,900,3600),(1200,760,2000),infra))
sh(a('C3.0','risaltare',-.5),cam('I',(1100,712,1100),SCR))
nota(a('C3.0','infrarosso',.3),a('C3.1',d=-.3),'Effetto nostro sulla foto del quadro, non è la ripresa del museo')
def strati(t,D,T):
    fr=sfum((34,42,68),(16,20,34));pitt(fr,False);im=vista('P',(1055,712,900))[330:760];u=ss((t-.4)/.8)
    def quad(P,im,o=1.):
        h,w=im.shape[:2];A=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(P));m=cv2.warpPerspective(np.full((h,w),255,np.uint8),A,(W,H))[...,None]/255.*o;fr[:]=(fr*(1-m)+cv2.warpPerspective(im,A,(W,H))*m).astype(np.uint8)
    b=lambda y:[(420,y),(1500,y-60),(1780,y+190),(230,y+270)]
    q=np.full((430,1920,3),(98,142,176),np.uint8);quad(b(720),(q*TEX[:430]).clip(0,255).astype(np.uint8));quad(b(720-190*u),im)
    v=ss((T-a('C3.1','matita',-.2))/.6);w=np.full((430,1920,3),(240,246,250),np.uint8);k=matita(np.full((H,W,3),250,np.uint8),(1055,712,900),1.)[330:760]
    P=b(720-400*u);A=cv2.getPerspectiveTransform(np.float32([[0,0],[1920,0],[1920,430],[0,430]]),np.float32(P));m=cv2.warpPerspective(250-k[...,1].astype(np.float32),A,(W,H))[...,None]/200.;m2=cv2.warpPerspective(np.full((430,1920),1.,np.float32),A,(W,H))[...,None];fr[:]=np.clip(fr*(1-.16*m2*v)+255*.16*m2*v,0,255).astype(np.uint8);m=np.clip(m*v*1.3,0,1);fr[:]=(fr*(1-m)+np.array(ORO[::-1])*m).astype(np.uint8)
    for y,s in ((720,'cartone'),(720-190*u,'colore'),(720-400*u,'matita')):posa(fr,testo(s,64,wg=750,col=ORO if s=='matita' else PAN),70,y+100,u if s!='matita' else v)
    return fr
sh(a('C3.1',d=-.25),strati,.2)
sh(a('C3.2',d=-.25),cam('P',(1055,712,2600),(1055,712,1500),M_),.2)
def grande(t,D,T):
    c=(1800,1200,5200);fr=vista('P',c).copy();u=su(t,.25);posa(fr,testo('PAZZO!',420,wg=900,col=(28,22,34),ombra=0.),960,420,u,True);return fr
sh(a('C3.2','offendere',-.5),grande)
sh(a('C3.2','qui',-.2),cam('P',(1200,900,3000),(1055,712,760),lambda fr,t,D,T,c:matita(fr,c,su(t,.6)),ease=.8))
for i,(k,s) in enumerate((('C3.1','La matita è *sopra*'),('C3.2','Lettere *minuscole*'),('C3.3','La *calligrafia*'))):scritta(a(k,d=.2),a(k,d=2.6),f'{i+1}. {s}',100,y=60)
def mano(t,D,T):
    fr=sfum((60,46,44),(28,22,28));pitt(fr,False)
    c=(1055,712,880);im=matita(vista('P',c).copy(),c,1.)[380:700];attacca(fr,im,960,340,1500,-1,1,bordo=((250,243,228),10))
    pg=np.full((520,1500,3),(208,228,238),np.uint8);pg=(pg*TEX[200:720,:1500]).clip(0,255).astype(np.uint8);b=np.zeros((520,1500,4),np.uint8);q=cairo.Context(cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,1500,520));q.set_line_cap(cairo.LINE_CAP_ROUND);rg=np.random.default_rng(12)
    q.transform(cairo.Matrix(1,0,-.32,1,150,0))
    for r in range(5):
        x=50;y=92+r*92
        while x<1330:
            P=[(x,y)]
            for _ in range(int(rg.integers(2,8))):
                g=rg.choice(['n','e','l','u','g','a','d','m','t'],p=[.18,.2,.09,.1,.07,.13,.08,.07,.08]);h=17+rg.random()*4
                if g in 'nm':
                    for _ in range(1 if g=='n' else 2):P+=[(x+3,y-h),(x+13,y-h),(x+15,y)];x+=16
                elif g in 'ea':P+=[(x+12,y-h*.6),(x+7,y-h),(x,y-h*.5),(x+5,y),(x+15,y-2)];x+=15
                elif g=='u':P+=[(x+2,y-h),(x+4,y),(x+13,y-2),(x+14,y-h),(x+17,y)];x+=17
                elif g in 'ld':P+=[(x+14,y-h*2.3),(x+6,y-h*2.6),(x+3,y-h),(x+6,y),(x+14,y-2)];x+=14
                elif g=='t':P+=[(x+6,y-h*1.9),(x+5,y),(x+14,y-3)];x+=14
                else:P+=[(x+11,y-h),(x+2,y-h*.7),(x+8,y-3),(x+13,y-h),(x+9,y+h*1.2),(x-3,y+h),(x+15,y-3)];x+=16
            curva(q,P,(50,52,92),3.6,.9);x+=26+rg.random()*14
    k=b[...,3:]/255.;pg=(pg*(1-k)+b[...,:3]).clip(0,255).astype(np.uint8);attacca(fr,pg,960,800+60*(1-su(t,.5)),1500,1,1)
    n=int(max(0,t-1.)/.42);xs=[430,640,850,1090,1290,1500];
    for i in range(min(6,n)):
        tela(fr,lambda c:(li(c,[(xs[i],420),(xs[i]+(-1)**i*40,690)],ORO,6,.9),ce(c,xs[i],420,12,ORO),ce(c,xs[i]+(-1)**i*40,690,12,ORO)))
    return fr
sh(a('C3.3',d=-.25),mano,.2);nota(a('C3.3',d=2.7),a('C3.3','trovano',-.35),'Lettera disegnata da noi. La frase: «Kan kun være malet af en gal Mand!»')

sh(a('C3.3','trovano',-.3),cam('I',(1055,712,1000),(1300,700,560),M_))
sh(a('C3.4',d=-.3),cam('P',(400,4630,900),(410,4630,760)),.3)      # la firma vera, in basso a sinistra
scritta(a('C3.4','edvard',-.15),a('C4.0',d=-.4),'*Edvard Munch*',210,x=960,y=150,al='c')
# ---------------- C4
sh(a('C4.0',d=-.5),cam('P',(1055,712,900),(1055,712,1500),M_),.35)
sh(a('C4.0','quadro',-.3),cam('P',(1500,1300,4200),TUT))
_t12=a('C4.1',d=-.3);sh(_t12,zoomma(lambda t,D,T:dibattito(T-_t12,D,a('C4.1','probabilmente',-.1)-_t12),1060,560,1.0,1.18),.3)
scritta(a('C4.1','munch',-.2),a('C4.1','quella',-.3,2),'Forse c’era anche *Munch*',110,y=70,x=1810,al='r')
sh(a('C4.1','quella',-.25,2),cam('P',(1300,700,700),(1320,695,480),M_),.25)
_f=[a('C4.1','nonno',-.1),a('C4.1','padre',-.1),a('C4.1','laura',-.3),a('C4.1','casa',-.2)];_tf=a('C4.1','padre',-.4);sh(_tf,lambda t,D,T:famiglia(T-_tf,D,[q-_tf for q in _f]),.3)
sh(a('C4.1','casa',1.7),cam('P',FAC,(2030,2780,800)),.3)
sh(a('C4.2',d=-.3),cam('P',(1055,712,1300),(1055,712,1000),M_),.3)
sh(a('C4.2','battuta',-.4),cam('P',VOLTO,(2030,2760,1200)))
def scrive(t,D,T):
    c=inter((1055,712,1100),(1055,712,950),t/D);u=min(1,max(0,(T-a('C4.2','scrivo',-1.1))/2.6));return matita(vista('P',c).copy(),c,1,u) if u>0 else vista('P',c).copy()
sh(a('C4.2','dire',-.5),scrive)
fr_=lambda t0,t1,txt:SC.append((t0,t1,lambda fr,o,T:(sfuma_basso(fr,o),posa(fr,testo(txt,92,f=CI,lar=1600),110,800,o))))
fr_(a('C4.2','voi',-.2),a('C4.2','sotto',-.5),'«Per voi sono pazzo?\nAllora ve lo scrivo io.»')
sh(a('C4.2','sotto',-.4),cam('P',(2020,2650,700),(2020,2650,560)),.25)
sh(a('C4.2','quasi',-.25),lambda t,D,T:linea(t,D,[(1895,'quella sera'),(1935,'si difende ancora')],(0,.7)) if False else appunti(t,D),.25)
def appunti(t,D):
    fr=(np.exp(-(((xx-1500)/900)**2+((yy-300)/600)**2))[...,None]*np.array([50,110,170])+np.array([24,22,30])).clip(0,255).astype(np.uint8)
    def f(c):
        ret(c,0,840,W,240,(66,44,36));po(c,[(1500,300),(1620,300),(1690,430),(1430,430)],OCRA);li(c,[(1560,430),(1560,840)],(60,44,40),14);ret(c,1480,826,160,20,(60,44,40));ce(c,1560,450,130,(255,220,140),.2)
        persona(c,760,1010,1.75,(24,22,32),None,.75,(1.15+.05*math.sin(t*8),.9),'capelli',1,(214,160,90));ret(c,980,812,380,30,CARTA);ret(c,1010,800,320,14,(226,210,180))
        for i in range(8):u=ss(t*1.2-i*.35);u and li(c,[(1010,560-i*0+0),(1010,560)],CARTA,0)
    fr=pitt(tela(fr,f));posa(fr,testo('anni Trenta',110,wg=800,col=ORO),110,70,su(t));return fr
sh(a('C4.3',d=-.25),cam('P',(2030,2850,2100),(2030,2800,1800),parla()),.25)
# ---------------- D1
def grigio(fr,t,D,T,c):
    g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY);u=.85*ss(t/1.2);return cv2.addWeighted(cv2.merge([g,g,g]),u,fr,1-u,0)
sh(a('D1.0',d=-.5),cam('P',(2030,2900,2600),(2030,2800,1700),grigio),.4);scritta(a('D1.0',d=0),a('D1.0','due',-.3),'*1908*',190)
def museo(t,D,T):
    fr=sfum((74,84,104),(46,54,72),0,820);tela(fr,lambda c:(ret(c,0,840,W,240,(96,78,64)),ret(c,0,832,W,10,(150,140,130))));pitt(fr);u=ss(t/1.4);attacca(fr,MINI,960,400+0*u-900*(1-u)*0,560,0,1,bordo=((150,108,60),16));tela(fr,lambda c:persona(c,1450-120*u,1000,1.1,(28,26,36),t*6 if u<1 else None,0,(.3,1.7),'cilindro',-1,(150,150,170)));return fr
sh(a('D1.0','due',-.3),museo,.25);scritta(a('D1.0','due',-.1),a('D1.0','frase',-.4),'*1910*',190)
sh(a('D1.0','frase',-.3),cam('P',(1055,712,1500),SCR,M_))
def pennellata(fr,t,D,T,c):
    fr=matita(fr,c,1.);u=ss((T-a('D1.1','pennellata',-.1))/.8);v=ss((T-a('D1.1','mai',-.45))/.5)
    if u>0 and v<1:
        T1=Tela();x0,y0=pw((680,720),c);x1,y1=pw((680+760*u,712),c);curva(T1.c,[(x0,y0),((x0+x1)/2,y0+16),(x1,y1)],(206,62,40),210,.97);F2=np.ascontiguousarray(fr).copy();T1.su(F2,1-v);fr=np.where(np.abs(F2.astype(int)-fr).sum(2,keepdims=True)>6,np.clip(F2*(1+(TEX-1)*1.3),0,255),fr).astype(np.uint8)
    return fr
sh(a('D1.1',d=-.25),cam('P',(1055,712,1050),(1055,712,980),pennellata),.2)
sh(a('D1.2',d=-.35),cam('P',(960,712,820),(1130,706,820),M_,ease=.1),.35);frase_it('D1.2',a('D1.2','adesso',-.25))
sh(a('D1.2','adesso',-.2),cam('P',(1500,1200,4000),TUT))
sh(a('D1.3',d=-.25),cam('P',(1055,712,1300),(1055,712,1000),lambda fr,t,D,T,c:matita(fr,c,1-ss((t-.5)/.6)+ss((T-a('D1.3','lasciata',-.3))/.4))),.2)
scritta(a('D1.3','cancellata',-.3),a('D1.3','mettete',-.4),'*Cancellata* o lasciata lì?',130)
sh(a('D1.3','mettete',-.35),cam('P',(1920,2383,7000),(1920,2383,8200)))
nota(a('D1.3','mettete',0),z('D1.3',.3),'30 pagine di giochi da stampare, gratis: link in descrizione',56,980)
VE=cv2.imread('vermeer.jpg');sh(a('D1.4',d=-.3),lambda t,D,T:ver(t,D),.3)
def ver(t,D):
    k=1.0+.22*ss(t/max(1,D));y=1330-560*ss((t-1.2)/max(1,D-1.8));fr=cv2.warpAffine(VE,np.float32([[k,0,960-k*980],[0,k,540-k*y]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return cv2.convertScaleAbs(fr,alpha=1.12,beta=6)
sh(a('D1.5',d=-.3),cam('P',(2030,2780,1700),(2030,2770,1500),parla()),.3)
sh(z('D1.5',.3),cam('P',(2030,2700,2200),(1920,2383,9232),ease=1),.3)
_e6=a('D1.6',d=-.25);sh(_e6,cam('P',(2030,2780,1500),(2030,2775,1450),parla()),.3)
_fin=z('D1.6',.9)
_bk=cv2.GaussianBlur(vista('P',(1900,800,3300)),(0,0),16)
def coda(t,D,T):
    fr=np.roll(_bk,int(0),1);w=10*np.sin(yy/150+t*.6);fr=cv2.remap(fr,(xx+w*2).astype(np.float32),(yy+6*np.sin(xx/210+t*.5)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);fr=(fr*.62).astype(np.uint8)
    posa(fr,testo('Un altro quadro, un altro segreto',92,wg=780,al='c'),960,150,su(t-.4),True);return fr
sh(_fin,coda,.6)
S.sort(key=lambda s:s[0]);ST=[s[0] for s in S];SC=[q for q in SC if q[1]>q[0]+.1]
def fotogramma(i):
    T=i/FPS;k=max(0,bisect.bisect_right(ST,T)-1);t0,f,dis=S[k];t1=S[k+1][0] if k+1<len(S) else FINE
    fr=f(T-t0,max(.05,t1-t0),T)
    if dis and k and T-t0<dis:p0,pf,_=S[k-1];fr=mix(np.ascontiguousarray(pf(T-p0,max(.05,t0-p0),T)),np.ascontiguousarray(fr),ss((T-t0)/dis))
    fr=np.ascontiguousarray(fr)
    if not fr.flags.writeable:fr=fr.copy()
    for q0,q1,g in SC:
        if q0<=T<=q1:g(fr,min(ss((T-q0)/.18),ss((q1-T)/.18)),T)
    return fr
if __name__=='__main__':
    for j,(s,n) in enumerate(zip(S,S[1:]+[[FINE]])):
        d=n[0]-s[0]
        if d<.6 or d>7.5:print('piano',j,round(s[0],1),'durata',round(d,1))
    print(len(S),'inquadrature, media',round(FINE/len(S),1),'primi 10 s:',sum(q<10 for q in ST))
