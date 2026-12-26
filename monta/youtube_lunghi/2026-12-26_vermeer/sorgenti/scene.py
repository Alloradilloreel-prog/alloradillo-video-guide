from motore import *
TJ=json.load(open('tempi.json'));R={x['id']:x for x in TJ['righe']};FINE=TJ['fine'];ORD=[x['id'] for x in TJ['righe']]
def a(i,w=None,d=0.,n=1):
    """inizio riga, oppure inizio della n-esima parola w"""
    r=R[i]
    if w is None:return r['t0']+d
    z=[t for p,t in r['parole'] if p==w]
    if len(z)<n: raise SystemExit(f'parola {w} assente in {i}')
    return z[n-1]+d
def z(i,d=0.):return R[i]['t1']+d
def lento(f,q=.05):
    def g(t,D,T):
        fr=f(t,D,T);k=1+q*min(1,t/D);return cv2.warpAffine(fr,np.float32([[k,0,W/2*(1-k)],[0,k,H/2*(1-k)]]),(W,H),flags=cv2.INTER_LINEAR)
    return g
S=[]   # (t, funzione(t locale, durata, t assoluto), dissolvenza)
def sh(t,f,dis=0.):S.append([t,f,dis])
def cam(k,c0,c1,over=None,ease=.5):
    def f(t,D,T):
        c=inter(c0,c1,min(1,t/D),ease);fr=vista(k,c).copy()
        if over:fr2=over(fr,t,D,T,c);fr=fr if fr2 is None else fr2
        return fr
    return f
def su(t,s=.35):return ss(t/s)
def inout(T,t0,t1,s=.4):return min(ss((T-t0)/s),ss((t1-T)/s))
MURO=(1085,500,900);TUTTO=(960,1240,4900);TUTTO2=(960,1240,4500);VISO=(930,1330,960);LETT=(780,1740,900);RIFL=(640,1390,900);CUP=(1200,272,900);MASC=(1080,1090,900)
def trema(t,am=1.):return am*9*math.exp(-t*5)*math.sin(t*60)
# --- A1
sh(0,cam('P',(1040,470,1000),(1090,520,900)))
def bussa(fr,t,D,T,c):
    k=.0
    for q in (0,.22,.5):
        if t>=q:k+=trema(t-q)
    A=vista('P',(c[0]+k,c[1]+k*.6,c[2]));B=vista('D',(c[0]+k,c[1]+k*.6,c[2]))
    return mix(A,B,(ss((t-.5)/.9)*.34*(1-ss((t-D+.35)/.35)))*campo(mCh,c)/255.)
def bus(i,cc=CUP,forza=.34):sh(a(i,d=-.75),cam('P',cc,(cc[0]+15,cc[1]-10,cc[2]*.97),bussa))
bus('A1.1')
sh(z('A1.1',.3),cam('P',TUTTO,(960,1240,3300)))
def lente(fr,t,D,T,c):
    c=inter((1080,760,2300),(1090,740,2150),t/D);A=vista('P',c).copy();B=vista('X',c)
    u=ss(t/2.6);p=pw((820+u*455,560-u*310),c);r=205*su(t,.5)
    d=np.sqrt((xx-p[0])**2+(yy-p[1])**2);m=np.clip((r-d)/3+.5,0,1);A=mix(A,B,m)
    k=np.clip(1-np.abs(d-r-7)/7,0,1)[...,None]*su(t,.5);A=(A*(1-k)+np.array(ORO[::-1])*k).astype(np.uint8)
    return A
sh(a('A1.2','colore',-.5),cam('P',(1080,760,2300),(1090,740,2150),lente),.3)
def altezza(fr,t,D,T,c):
    B=vista('D',c);A=mix(fr,B,.62*(campo(mCh,c)/255.)*su(t,.5))
    u=ss(t/.7);Tl=Tela();cc=Tl.c
    for x,y0,y1,q in ((950,135,1075,0),(735,1165,2090,.35)):
        u=ss((t-q)/.7)
        if u<=0:continue
        p,q2=pw((x,y0),c),pw((x,y0+(y1-y0)*u),c)
        for lw,rgb,al in ((14,(0,0,0),.4),(7,ORO,1)):
            cc.set_line_width(lw);col(cc,rgb,al);cc.move_to(*p);cc.line_to(*q2);cc.stroke()
            for v in (p,q2):cc.move_to(v[0]-22,v[1]);cc.line_to(v[0]+22,v[1]);cc.stroke()
    Tl.su(A);return A
sh(a('A1.2','grande',-.15),cam('P',(960,1150,4100),(960,1130,3900),altezza),.3)
sh(a('A1.3',d=-.2),cam('P',(1060,520,1500),(1085,500,1100)))
sh(a('A1.3','lettera',-.15),cam('P',(800,1700,1300),LETT))
sh(a('A1.4',d=-.25),cam('P',VISO,(925,1330,900)))
# --- A2
sh(z('A1.4',.45),cam('P',(960,1240,4400),(960,1300,3000)),.4)
sh(a('A2.0','davanti',-.1),cam('P',(420,1150,1700),(520,1180,1500)))
sh(a('A2.0','foglio',-.1),cam('P',(820,1700,1150),LETT))
sh(a('A2.1',d=-.2),cam('P',(960,1360,1150),VISO))
sh(a('A2.1','scrive',-.35),cam('P',(720,1740,1000),(700,1750,900)))
sh(a('A2.2',d=-.2),cam('P',(900,1200,2600),(760,1250,1900)))
sh(a('A2.2','vetro',-.4),cam('P',(560,1250,1500),RIFL,lambda fr,t,D,T,c:ellisse(fr,*pw((640,1330),c),*(np.array([165,235])*W/c[2]),(T-a('A2.2','viso',-.2))/.9)))
def doppio(t,D,T):
    fr=np.zeros((H,W,3),np.uint8);u=t/D
    A=vista('P',(925,1310,1500-90*u));B=vista('P',(545,1330,1460-90*u))
    fr[:,:955]=A[:,480:1435];q=su(T-a('A2.2','vetro',-.2,2),.7);B=cv2.convertScaleAbs(B,alpha=.25+1.0*q,beta=4*q);fr[:,965:]=B[:,480:1435];fr[:,955:965]=(20,24,24);return fr
sh(a('A2.2','stanza',-.45),doppio)
sh(a('A2.2','seconda',-.2),cam('P',(640,1350,1000),(645,1330,900),lambda fr,t,D,T,c:cv2.convertScaleAbs(fr,alpha=1.25,beta=5)))
sh(a('A2.3',d=-.25),cam('P',(930,1330,1000),(925,1320,900)))
# --- A3
sh(z('A2.3',.45),cam('P',(1100,1000,2300),(1060,900,1850)),.4)
def asta(fr,t,D,T,c):
    u=(t-.5)/2.6
    if u>0:freccia(fr,pw((100,95),c),pw((1420,60),c),u,curva=0)
sh(a('A3.0','seguite',-.2),cam('P',(760,420,2000),(1000,440,2000),asta))
sh(a('A3.0','dipinta',-.4),cam('P',(960,1240,3600),(960,1240,4300)))
def tira(t,D,T):
    c=inter((1450,1150,2300),(1450,1150,2000),t/D);A=vista('P',c);x,_=pw((1380,0),c);s=W/c[2]
    q=ss((t-.5)/.6)*(1-ss((t-D+.3)/.5));k=np.clip((xx-x+30)/(560*s),0,1);x2=pw((1954,0),c)[0]
    k=np.where(xx<x2,np.sin(np.clip((xx-x+30)/(x2-x+30),0,1)*np.pi),0)
    dx=q*46*k*np.sin(yy/250+t*3.4)*(.4+yy/H)
    return cv2.remap(A,(xx+dx).astype(np.float32),yy+q*7*k*np.sin(xx/90+t*4),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
sh(a('A3.0','viene',-.2),tira)
sh(a('A3.1',d=-.3),cam('P',(1430,800,1000),(1440,1250,1000)),.4)
sh(a('A3.1','avanti',-.3),cam('P',(1380,2120,1100),(1420,2200,950)))
sh(a('A3.2',d=-.25),cam('P',(1500,1100,1300),(960,1240,4600),ease=1))
sh(a('A3.3',d=-.2),cam('P',(960,1240,4300),(1000,900,3000)))
sh(a('A3.3','solo',-.2),cam('P',(1500,700,1500),(1180,560,1300),ease=1))
bus('A3.4')
# --- B1: mappa schematica
def geo(vis):
    """carta muta: terre emerse (Natural Earth, pubblico dominio), Mercatore"""
    lon0,lat0,k=vis;my=lambda la:math.degrees(math.log(math.tan(math.pi/4+math.radians(la)/2)))
    pr=lambda lo,la:(W/2+(lo-lon0)*k,H/2-(my(la)-my(lat0))*k)
    fr=SCURO.copy();Tl=Tela();c=Tl.c
    for pol in json.load(open('terre.json')):
        for n,(lo,la) in enumerate(pol):
            p=pr(lo,min(80,max(-60,la)));c.line_to(*p) if n else c.move_to(*p)
        c.close_path()
    col(c,(92,88,74));c.fill();Tl.su(fr);return np.clip(fr*VIG3,0,255).astype(np.uint8),pr
G0,pr0=geo((9.5,50.6,62));G1,pr1=geo((25.5,57.6,34))
CIT=dict(PARIGI=pr0(2.35,48.86),DRESDA=pr0(13.74,51.05));CIT1=dict(DRESDA=pr1(13.74,51.05),URSS=pr1(37.62,55.75))
def rotta(fr,p,q,u):
    Tl=Tela();c=Tl.c;c.set_line_width(7);col(c,ORO);c.set_dash([4,18]);mx,my=(p[0]+q[0])/2,min(p[1],q[1])-110;n=max(1,int(60*ss(u)))
    P=[((1-t)**2*p[0]+2*t*(1-t)*mx+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*my+t*t*q[1]) for t in [i/60 for i in range(n+1)]]
    c.move_to(*P[0]);[c.line_to(*z) for z in P[1:]];c.stroke();Tl.su(fr);return P[-1]
MINI=cv2.resize(M['P'][1][OY//2-90:OY//2+1315,OX//2-70:OX//2+1030],None,fx=.27,fy=.27,interpolation=cv2.INTER_AREA)
def incolla(fr,im,x,y):
    h,w=im.shape[:2];x,y=int(x-w/2),int(y-h/2);X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1>X0 and Y1>Y0:fr[Y0:Y1,X0:X1]=im[Y0-y:Y1-y,X0-x:X1-x]
def mappa(giro):
    def f(t,D,T):
        CI_=CIT if giro==0 else CIT1;fr=(G0 if giro==0 else G1).copy();vis=['PARIGI','DRESDA'] if giro==0 else ['DRESDA','URSS']
        for i,n in enumerate(vis):
            x,y=CI_[n];Tl=Tela();Tl.c.arc(x,y,15,0,7);col(Tl.c,PAN);Tl.c.fill();Tl.su(fr,su(t-.15*i))
            posa(fr,testo('Unione Sovietica' if n=='URSS' else n.capitalize(),74,wg=620),x,y+66,su(t-.15*i),True)
        A,B=CI_[vis[0]],CI_[vis[1]]
        if giro==0:
            u=(T-a('B1.0','parte',-.3))/1.6;p=rotta(fr,A,B,u) if u>0 else A;anno='1742'
        else:
            u=(T-a('B1.4','rossa'))/2.2;tt=a('B1.4','torna',-.1);anno='1945';p=rotta(fr,A,B,u) if u>0 else A
            if T>tt:
                w=1-ss((T-tt)/1.6);mx,my=(A[0]+B[0])/2,min(A[1],B[1])-110;p=((1-w)**2*A[0]+2*w*(1-w)*mx+w*w*B[0],(1-w)**2*A[1]+2*w*(1-w)*my+w*w*B[1]);anno='1955' if T>tt+.9 else '1945'
        incolla(fr,MINI,p[0],p[1]-225)
        posa(fr,testo(anno,170,wg=700,col=ORO),120 if giro==0 else 1330,840,su(t));return fr
    return f
sh(a('B1.0',d=-.5),lento(mappa(0),.04),.5)
def targa(nome,barra=None,x=960):
    def f(fr,t,D,T,c):
        p=pw((960,2478),c);s=W/c[2];y=min(955,p[1]+175*s);spr=testo(nome,64,wg=650,col=(40,28,14),ombra=0.)
        w=max(520,spr[1].shape[1]+60);Tl=Tela();q=Tl.c;q.rectangle(960-w/2,y-58,w,116);col(q,(206,164,86));q.fill_preserve();q.set_line_width(4);col(q,(110,78,30));q.stroke();Tl.su(fr,su(t));posa(fr,spr,960,y,su(t),True)
        if barra is not None and T>barra:
            u=ss((T-barra)/.35);Tl=Tela();q=Tl.c;q.set_line_width(13);col(q,ROS);q.move_to(960-w*.44,y+16);q.line_to(960-w*.44+w*.88*u,y+16-32*u);q.stroke();Tl.su(fr)
    return f
sh(a('B1.0','rembrandt',-.45),cam('P',(960,1180,4500),(960,1200,4350),targa('REMBRANDT',a('B1.1','rembrandt',.1))))
bus('B1.2')
sh(z('B1.2',.35),cam('P',(960,1180,4500),(960,1190,4400),targa('PIETER DE HOOCH',a('B1.3','volte',.7))))
sh(a('B1.3','vermeer',-.35),cam('P',(960,1190,4400),(960,1200,4200),targa('VERMEER')))
sh(a('B1.3','ragazza',-.6),cam('P',(940,1340,1100),VISO))
def notte(fr,t,D,T,c):
    k=ss(t/1.2);g=cv2.cvtColor(fr,cv2.COLOR_BGR2GRAY);g=cv2.merge([g,g,g]);A=mix(fr,g,.8*k);A=velo(A,.45*k)
    b=max(0,math.sin(T*7.3))**10*.5+max(0,math.sin(T*4.1+1))**14*.6
    A[...,2]=cv2.add(A[...,2],int(60*b*ss((T-a('B1.4','bombe',-.1))/.5)));A[...,1]=cv2.add(A[...,1],int(26*b*ss((T-a('B1.4','bombe',-.1))/.5)));return A
sh(a('B1.4',d=-.3),cam('P',(960,1240,3900),(960,1240,4800),notte),.4)
sh(a('B1.4','millenovecentoquarantacinque',-.4) if any(p=='millenovecentoquarantacinque' for p,_ in R['B1.4']['parole']) else a('B1.4','nel',-.3),lento(mappa(1),.03),.4)
sh(a('B1.5',d=-.3),cam('P',(960,1360,1700),(940,1340,1100)),.3)
sh(a('B1.5','nessuno',-.3),cam('P',(1000,760,1900),(1080,520,1200)))
# --- B2 lastra
def raggi(c0,c1,ti,dur):
    def f(t,D,T):
        c=inter(c0,c1,t/D);A=vista('P',c);u=(T-ti)/dur
        if u<=0:return A.copy()
        B=vista('X',c);y=-60+u*(H+120);m=np.clip((y-yy)/3,0,1);A=mix(A,B,m)
        k=np.exp(-((yy-y)/26)**2)[...,None]*.95;return np.clip(A*(1-k)+np.array([255,244,214])*k,0,255).astype(np.uint8)
    return f
sh(a('B2.0',d=-.4),cam('P',(960,1240,4600),(960,1240,4400)),.4)
sh(a('B2.0','dottore',-.6),raggi((960,1240,4400),(960,1240,4000),a('B2.0','raggi',-.2,2),3.4))
sh(a('B2.1',d=-.2),cam('X',(960,1240,3300),(930,1500,1900)))
sh(a('B2.1','finestra',-.4),cam('X',(480,1180,1700),(480,1150,1500)))
sh(a('B2.1','muro',-.5),cam('X',(1000,1000,2700),(1030,790,2300)))
sh(a('B2.1','cupido',-.5),cam('X',(1180,350,1200),CUP))
sh(a('B2.2',d=-.25),cam('X',CUP,(1230,262,860)))
CARTE=[('LONDRA','una signora alla spinetta',(1170,272,900),'signora'),('NEW YORK','una lezione di musica interrotta',(950,560,900),'musica'),('NEW YORK','solo una gamba e una maschera',(1215,1060,620),'terzo')]
def carte(t,D,T):
    fr=SCURO.copy()
    for i,(cit,des,c,w) in enumerate(CARTE):
        u=ss((T-a('B2.3',w,-.35))/.6);x=340+i*620;y=450
        vv=cv2.copyMakeBorder(np.full((500,500,3),(26,29,30),np.uint8),26,26,26,26,cv2.BORDER_CONSTANT,value=(46,82,112));vv=cv2.copyMakeBorder(vv,5,5,5,5,cv2.BORDER_CONSTANT,value=(104,160,196));incolla(fr,vv,x,y)
        posa(fr,testo('?',190,wg=700,col=(120,112,96)),x,y,1-u,True)
        if u<=0:continue
        im=vista('D',c)[:, 420:1500];im=cv2.resize(im,(500,500),interpolation=cv2.INTER_AREA)
        im=cv2.copyMakeBorder(im,26,26,26,26,cv2.BORDER_CONSTANT,value=(46,82,112));im=cv2.copyMakeBorder(im,5,5,5,5,cv2.BORDER_CONSTANT,value=(104,160,196))
        g=fr.copy();incolla(g,im,x,y);cv2.addWeighted(g,u,fr,1-u,0,fr)
        posa(fr,testo(cit,56,wg=700,col=ORO,al='c'),x,y+322,u,True);posa(fr,testo(des,46,f=CS,al='c',lar=540),x,y+410,u,True)
    posa(fr,testo('Qui vedete sempre il Cupido di Dresda',60,f=CI,col=(236,230,216)),90,970,su(t))
    return fr
sh(a('B2.3',d=-.25),cam('X',(1230,262,860),(1220,290,960)))
sh(a('B2.3','vermeer',-.2) if any(p=='vermeer' for p,_ in R['B2.3']['parole']) else a('B2.3','dipinto',-.5),lento(carte,.025),.35)
def inventario(t,D,T):
    c=(960+40*t/D,1240,1500);fr=velo(cv2.GaussianBlur(vista('P',(900,2050,1500)),(0,0),14),.55)
    x0,y0,w,h=560,70-int(20*t/D),800,980;Tl=Tela();q=Tl.c;q.rectangle(x0+14,y0+18,w,h);col(q,(0,0,0),.45);q.fill();q.rectangle(x0,y0,w,h);col(q,(232,217,184));q.fill()
    rg=np.random.default_rng(5);q.set_line_width(4)
    for i in range(11):
        y=y0+190+i*70
        if i==6:continue
        col(q,(92,70,46),.62);x=x0+90;fine=x0+260+rg.integers(150,430)
        q.move_to(x,y)
        while x<fine:
            dx=rg.integers(9,18);q.curve_to(x+dx*.3,y-rg.integers(4,26),x+dx*.7,y+rg.integers(0,9),x+dx,y);x+=dx
            if rg.random()<.14:q.stroke();x+=20;q.move_to(x,y)
        q.stroke()
    Tl.su(fr,su(t))
    posa(fr,testo('Le cose di casa Vermeer',56,f=CS,col=(70,48,28),ombra=0),x0+90,y0+62,su(t))
    u=su(T-a('B2.4','cupido',-.25),.4);posa(fr,testo('un Cupido',88,f=CI,col=(150,36,20),ombra=0),x0+90,y0+552,u)
    ellisse(fr,x0+262,y0+608,225,66,(T-a('B2.4','cupido',.25))/.8,rgb=ROS)
    posa(fr,testo('Disegno nostro, non il documento originale',46,f=CI,col=(236,230,216),lar=400),90,870,su(t));return fr
sh(a('B2.4',d=-.25),cam('P',(960,1240,3300),(960,1240,3800)),.3)
sh(a('B2.4','elenco',-.4),lento(inventario),.35)
def sparito(fr,t,D,T,c):
    g=vista('D',CUP);p=ss((T-a('B2.4','tracce',-.9))/1.6);return mix(g,SCURO,p)
sh(a('B2.4','esisteva',-.5),cam('D',CUP,CUP,sparito))
bus('B2.5')
# --- B3
sh(z('B2.5',.4),cam('P',(1000,700,2300),(1060,560,1700)),.4)
def copre(t,D,T):
    c=inter((1050,900,2600),(1060,760,2300),t/D);A=vista('W',c);B=vista('D',c);p=(T-a('B3.0','cancella',-.6))/2.2
    m=(campo(mCh,c)/255.);A2=mix(A,B,(m*ss((T-a('B3.0','dipinge',-.4))/1.)).astype(np.float32))
    if p>0:A2=mix(A2,A,raschia(c,p,x0=745,x1=1480))
    return A2
sh(a('B3.0','ripensato',-.6),copre)
sh(a('B3.0','silenzio',-.7),cam('W',(1060,700,2000),(1085,560,1300)))
def date_linea(voci,sotto=None):
    pass
def linea(segni,extra=None,k0='P'):
    """linea del tempo: segni = [(anno, testo, istante)]"""
    x=lambda an:180+(an-1650)/(2025-1650)*1560
    def f(t,D,T):
        fr=velo(cv2.GaussianBlur(vista(k0,(1000+50*t/D,900,2300)),(0,0),9),.66);y=600;Tl=Tela();q=Tl.c;q.set_line_width(6);col(q,PAN,.9);u=su(t,.9);q.move_to(180,y);q.line_to(180+1560*u,y);q.stroke();Tl.su(fr)
        if extra:extra(fr,t,T,x,y)
        for an,te,ti,su_ in segni:
            v=ss((T-ti)/.4)
            if v<=0:continue
            Tl=Tela();Tl.c.arc(x(an),y,15*v,0,7);col(Tl.c,ORO);Tl.c.fill();Tl.su(fr)
            yy0=y-150 if su_ else y+70
            X=min(max(x(an),230),1690);posa(fr,testo(str(an),84,wg=700,col=ORO,al='c'),X,yy0,v,True);posa(fr,testo(te,50,f=CS,al='c',lar=430),X,yy0+(70 if su_ else 74),v,True)
        return fr
    return f
def ponte(fr,t,T,x,y):
    v=ss((T-a('B3.1','piedi',-.3))/1.6)
    if v>0:
        Tl=Tela();q=Tl.c;q.set_line_width(20);col(q,ROS,.95);q.move_to(x(1979),y);q.line_to(x(1979)+(x(2017)-x(1979))*v,y);q.stroke();Tl.su(fr)
sh(a('B3.1',d=-.25),linea([(1979,'la radiografia',a('B3.1',d=.4),True),(2017,'il restauro',a('B3.1','quarant',-.1),False)],ponte),.3)
sh(a('B3.2',d=-.25),cam('P',VISO,(925,1330,900)))
sh(z('B3.2',.4),cam('P',(960,1240,4500),(960,1240,3700)),.35)
def pulisce(fr,t,D,T,c):
    B=vista('W',c);p=(T-a('B3.3','togliere',-.3))/(a('B3.3','tempo')-a('B3.3','togliere'))
    return mix(fr,B,raschia(c,p*.9,x0=100,x1=900,solo=False,giu=.1,morb=.12)) if p>0 else None
sh(a('B3.3','deve',-.2),cam('P',(480,1200,1900),(560,1230,1700),pulisce))
def toppa(u0,rgb=ORO):
    def f(fr,t,D,T,c):
        PT=[(752,12),(1476,12),(1474,250),(1445,520),(1414,795),(1396,1030),(1376,1290),(1072,1290),(1040,1210),(985,1172),(905,1172),(850,1210),(826,1290),(762,1290),(752,12)]
        Q=[pw(p,c) for p in PT];L=[0]
        for i in range(1,len(Q)):L.append(L[-1]+math.dist(Q[i],Q[i-1]))
        u=ss((T-u0)/1.6)
        if u<=0:return
        Tl=Tela();q=Tl.c
        for lw,cc,al in ((15,(0,0,0),.4),(8,rgb,1)):
            q.set_line_width(lw);q.set_dash([30,22]);col(q,cc,al);q.move_to(*Q[0]);tot=L[-1]*u
            for i in range(1,len(Q)):
                if L[i]<=tot:q.line_to(*Q[i])
                else:
                    k=(tot-L[i-1])/(L[i]-L[i-1]);q.line_to(Q[i-1][0]+(Q[i][0]-Q[i-1][0])*k,Q[i-1][1]+(Q[i][1]-Q[i-1][1])*k);break
            q.stroke()
        Tl.su(fr)
    return f
sh(a('B3.4',d=-.3),cam('W',(1050,760,2600),(1070,690,2300),toppa(a('B3.4','diverso',-.8))),.3)
# --- C1 torta: strati in prospettiva
def _strati():
    import numpy as np
    r=lambda k:cv2.resize(np.asarray(M[k][0][OY+70:OY+510,OX+925:OX+1445]),(625,529))
    P_,D_=r('W'),r('D');rg=np.random.default_rng(2);h,w=D_.shape[:2]
    # del Cupido si vede solo dal petto in su: gli strati sono la parte alta del muro
    P_,D_=P_[:520],D_[:520];h=520
    tela=np.zeros((h,w,3),np.float32);Y,X=np.mgrid[0:h,0:w];tr=.5+.25*np.sin(X*1.1)+.25*np.sin(Y*1.1);tela[:]=(150,186,206);tela*=(.72+.3*tr)[...,None]
    ver=np.zeros((h,w,3),np.float32);ver[:]=(120,205,235);lu=np.exp(-((X-Y*.6-150)/60.)**2);ver+=(lu*110)[...,None]
    n=cv2.GaussianBlur(rg.normal(0,1,(h,w)),(0,0),5);n/=n.std();n2=cv2.GaussianBlur(rg.normal(0,1,(h,w)),(0,0),1.3);n2/=n2.std()
    spo=np.zeros((h,w,3),np.float32);spo[:]=(28,40,52);spo*=(1+.35*n+.25*n2)[...,None];spa=np.clip(.72+.25*n+.2*n2,.25,1)
    U=np.ones((h,w),np.float32)
    return dict(tela=(tela,U),cupido=(D_.astype(np.float32),U),vernice=(np.clip(ver,0,255),U*.42+(lu*.3).astype(np.float32)),sporco=(np.clip(spo,0,255),spa.astype(np.float32)),muro=(P_.astype(np.float32),U))
STR=_strati()
LIV=[('tela','la tela'),('cupido','il Cupido'),('vernice','la vernice'),('sporco','lo sporco'),('muro','il muro vuoto')]
def torta(tempi,sep=lambda T:0.,fuoco=None):
    def f(t,D,T):
        fr=SCURO.copy();q=SCURO.shape
        for i,(n,et) in enumerate(LIV):
            u=ss((T-tempi[n])/.7) if tempi.get(n) else 0
            if u<=0:continue
            img,al=STR[n];h,w=al.shape
            liv=i if i<3 else (3-0 if n=='sporco' else (3+sep(T)))
            y=830-liv*140-int(170*(1-u));x=820
            Pq=np.float32([[x-520,y],[x+40,y-190],[x+560,y],[x,y+190]])  # alto-sx, alto-dx, basso-dx, basso-sx
            Hm=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),Pq)
            # spessore
            Tl=Tela();c=Tl.c;sp=22 if n!='sporco' else 9
            base=img.reshape(-1,3).mean(0)[::-1]
            for (A,B,k) in ((Pq[0],Pq[3],.62),(Pq[3],Pq[2],.42)):
                c.move_to(*A);c.line_to(*B);c.line_to(B[0],B[1]+sp);c.line_to(A[0],A[1]+sp);c.close_path();col(c,tuple(np.clip(base*k,0,255)),.95 if n!='vernice' else .5);c.fill()
            Tl.su(fr,u)
            W2=cv2.warpPerspective(img,Hm,(W,H),flags=cv2.INTER_AREA);A2=cv2.warpPerspective(al*float(u),Hm,(W,H))[...,None]
            spento=.45 if fuoco and fuoco(T)==2 and n!='sporco' else 1.
            fr=np.clip(fr*(1-A2)+W2*A2*spento,0,255).astype(np.uint8)
            posa(fr,testo(et,58 if n!='sporco' else 84,wg=640,col=ORO if n=='sporco' else PAN),1420,y-34,u)
        if sep(T)>.3:posa(fr,testo('?',150,wg=800,col=ORO),1450,830-3*140-120,ss(sep(T)-.2))
        return fr
    return f
tt=dict(tela=a('C1.0','tela',-.35),cupido=a('C1.0','cupido',-.35),vernice=a('C1.0','vernice',-.4),muro=a('C1.0','muro',-.5))
sh(a('C1.0',d=-.4),cam('W',(1060,560,1300),(1080,520,950)),.4)
sh(a('C1.0','immaginate',-.2),lento(torta(tt),.03),.35)
ts=dict(tela=1e-3,cupido=1e-3,vernice=1e-3,muro=1e-3)
sh(a('C1.1',d=-.25),lento(torta(ts,lambda T:1.1*ss((T-a('C1.1',d=.2))/1.6)),.03))
SP=cv2.resize(STR['sporco'][0]*1.7+12,(W,H),interpolation=cv2.INTER_CUBIC)
def sporco(t,D,T):
    d=cv2.resize(np.clip(SP,0,255)[int(8*t):int(8*t)+1000,int(14*t):int(14*t)+1778],(W,H))*VIG3*.8;fr=np.clip(d*(.35+.65*ss(t/.25)),0,255).astype(np.uint8)
    posa(fr,testo('SPORCO',250+0,wg=800,col=PAN),960,540,ss(t/.18),True);return fr
sh(a('C1.2',d=-.12),sporco)
def polvere(fr,t,D,T,c):
    rg=np.random.default_rng(9);n=150;X=rg.random(n)*W;Y=rg.random(n)*H;V=rg.random(n);L=np.zeros((H//2,W//2),np.float32)
    for i in range(n):cv2.circle(L,(int((X[i]+22*math.sin(T*.5+i))%W/2),int((Y[i]+T*(9+16*V[i]))%H/2)),1+int(V[i]*2.2),float(.25+.6*V[i]),-1)
    L=cv2.resize(cv2.GaussianBlur(L,(0,0),1.2),(W,H))[...,None];return np.clip(fr+L*np.array([150,190,210]),0,255).astype(np.uint8)
sh(a('C1.3',d=-.3),cam('W',(1050,800,2500),(1070,720,2100)),.4)
sh(a('C1.3','sporco',-.4),cam('D',(960,1240,4900),(960,1240,4300),polvere),.4)
sh(a('C1.3','cosi',-.4),cam('D',(960,1000,3300),(1030,800,2500),polvere))
def decenni(fr,t,T,x,y):
    v=ss((T-a('C1.4','decennio',-.6))/1.2)
    if v>0:
        Tl=Tela();q=Tl.c;q.rectangle(x(1690),y-34,(x(1800)-x(1690))*v,68);col(q,ROS,.85);q.fill();Tl.su(fr);posa(fr,testo('il muro arriva dopo (data incerta)',56,f=CS,al='c'),x(1800),y+92,v,True)
sh(a('C1.4',d=-.3),linea([(1657,'il quadro',a('C1.4',d=-.1),False),(1675,'muore Vermeer',a('C1.4','muore',.1),True)],decenni,'D'),.35)
sh(a('C1.4','quindi',-.25),cam('W',(1050,760,2100),(1080,560,1300)))
sh(a('C1.5',d=-.3),cam('P',(960,1000,3300),(1040,760,2500),toppa(a('C1.5','toppa',-.5),ROS)),.35)
# --- C2
def esita(t,D,T):
    c=inter((1080,520,1250),(1090,500,1050),t/D);fr=vista('W',c).copy();u=ss(t/1.3);q=1-.5*ss((t-D+1.2)/1.)
    x=1010+420*(1-u)+q*(7*math.sin(T*31)+4*math.sin(T*47));y=560-260*(1-u)+q*(6*math.sin(T*37+1)+4*math.sin(T*53));bisturi(fr,x,y,-.55,1.25);return fr
sh(a('C2.0',d=-.45),cam('P',(960,1240,4600),(960,1100,3600)),.4)
sh(a('C2.0','sbaglia',-.6),cam('P',(930,1330,1500),(960,1240,4700),ease=1))
sh(a('C2.0','tremare',-.5),esita)
sh(a('C2.0','oppure',-.3),cam('P',(960,1000,3300),(1040,760,2400)))
sh(a('C2.0','grattare',-.4),esita)
sh(a('C2.1',d=-.3),cam('W',(1050,760,2300),(1060,740,2150)))
def bisturi(fr,x,y,ang,sc=1.):
    Tl=Tela();q=Tl.c
    q.translate(x+14,y+20);q.rotate(ang);q.scale(sc,sc);q.move_to(0,0);q.line_to(150,-46);q.line_to(640,-40);q.line_to(640,14);q.line_to(150,6);q.close_path();col(q,(0,0,0),.33);q.fill();q.identity_matrix()
    q.translate(x,y);q.rotate(ang);q.scale(sc,sc)
    q.move_to(0,0);q.curve_to(50,-40,110,-46,170,-44);q.line_to(170,4);q.line_to(60,8);q.close_path();g=cairo.LinearGradient(0,-46,0,8);g.add_color_stop_rgb(0,.95,.96,.98);g.add_color_stop_rgb(.55,.72,.75,.79);g.add_color_stop_rgb(1,.98,.98,1);q.set_source(g);q.fill()
    q.rectangle(165,-36,60,34);col(q,(120,124,130));q.fill();q.rectangle(220,-46,2400,54);g=cairo.LinearGradient(0,-46,0,8);g.add_color_stop_rgb(0,.80,.82,.85);g.add_color_stop_rgb(.4,.55,.58,.62);g.add_color_stop_rgb(1,.28,.30,.33);q.set_source(g);q.fill()
    for i in range(12):q.rectangle(250+i*22,-46,7,54);col(q,(60,64,70),.6);q.fill()
    Tl.su(fr)
def giafatto(c,p):return np.maximum(raschia(c,p),raschia(c,.33,x0=770,x1=1250,giu=.05,morb=.04))
def microscopio(c0,c1,x0,x1,p0,p1,tondo=True):
    def f(t,D,T):
        c=inter(c0,c1,t/D);A=vista('W',c);B=vista('D',c);colpo=t*1.5;k=colpo%1;av=(int(colpo)+ss(k/.75))/max(1,D*1.5);p=p0+(p1-p0)*min(1,av)
        m=raschia(c,p,x0=x0,x1=x1,giu=.05,morb=.04);fr=mix(A,B,m)
        # bordo rilevato della vernice
        e=cv2.Sobel(m,cv2.CV_32F,1,0,ksize=3);fr=np.clip(fr.astype(np.float32)+np.clip(e,0,1)[...,None]*-70,0,255).astype(np.uint8)
        fx=x0+(p*1.55-.28)*(x1-x0);yq=c[1]+c[2]*.16*math.sin(int(colpo)*2.4);px,py=pw((fx,yq),c)
        rg=np.random.default_rng(int(colpo));Tl=Tela();q=Tl.c
        for i in range(16):
            u=k;gx,gy=px+rg.normal(20,26)+u*rg.normal(30,30),py+rg.normal(0,24)+u*u*150*rg.random()+u*20;s=rg.random()*7+3;q.move_to(gx,gy);q.line_to(gx+s*1.6,gy+s*.5);q.line_to(gx+s*.6,gy+s*1.5);q.close_path();col(q,(214,196,160),1-u);q.fill()
        Tl.su(fr);bisturi(fr,px-26+34*ss(k/.75),py+10*math.sin(k*6),-.55,1.05)
        if tondo:
            d=np.sqrt((xx-W/2)**2+(yy-H/2)**2);mm=np.clip((575-d)/10,0,1)[...,None];fr=(fr*mm).astype(np.uint8)
        return fr
    return f
sh(a('C2.2',d=-.25),cam('W',(1050,700,1800),(1080,560,1200)),.3)
sh(a('C2.2','bisturi',-.45),microscopio((960,560,1000),(980,560,950),770,1250,.17,.27))
sh(a('C2.3',d=-.3),microscopio((1080,500,1000),(1090,490,960),770,1250,.27,.33,False))
sh(z('C2.3',.4),cam('W',(1050,760,2300),(1060,740,2200),lambda fr,t,D,T,c:mix(fr,vista('D',c),giafatto(c,.27+.03*t/D+.08*ss((T-a('C2.4','pezzetto'))/1.)+.09*ss((T-a('C2.4','altro',.2))/1.2)))))
sh(a('C2.4','sotto',-.3),cam('W',(1050,900,1500),(960,700,1300),lambda fr,t,D,T,c:mix(fr,vista('D',c),giafatto(c,.47+.03*t/D))))
# rivelazione lunga
T0=z('C2.4',.6);T1=a('C2.5',d=-.3)
def rivela(t,D,T):
    c=inter((1040,700,2150),(960,1240,4700),ss((t-3.)/(D-4.5)),1);p=.50+.52*ss((t-.3)/(D-4.5));A=vista('W',c);B=vista('D',c);return mix(A,B,giafatto(c,p))
sh(T0,rivela,.5)
sh(T1,cam('D',CUP,(1215,262,860)))
# --- C3
sh(a('C3.0',d=-.5),cam('D',(960,1240,4800),(960,1240,4200)),.4)
def tendina(ti,dur,c0,c1):
    def f(t,D,T):
        c=inter(c0,c1,t/D);A=vista('P',c);B=vista('D',c);u=ss((T-ti)/dur);x=int(W*u*1.02);fr=A.copy();fr[:,:x]=B[:,:x]
        if 0<x<W-4:fr[:,max(0,x-4):x+4]=(PAN[2],PAN[1],PAN[0])
        return fr
    return f
sh(a('C3.0','finestra',-.4),tendina(a('C3.0','e',-.4,4) if False else a('C3.0','nera',.35),1.4,(480,1150,1800),(480,1150,1650)))
sh(a('C3.0','luce',-.4),tendina(a('C3.0','vernice',-.2),1.6,(1080,1500,1900),(1080,1480,1750)))
sh(a('C3.1',d=-.3),cam('D',(960,1240,3300),(940,1400,1700)),.35)
sh(a('C3.1','prima',-.4),cam('P',(960,1150,2700),(960,1050,3300)),.3)
sh(a('C3.1','qualunque',-.6),cam('P',(780,1720,1150),(740,1740,980)))
sh(a('C3.1','addio',-.4),cam('P',VISO,(925,1330,900)))
sh(a('C3.1','conto',-.45),cam('P',(720,1745,960),(690,1750,900)))
sh(a('C3.2',d=-.3),cam('D',(900,1500,1500),(1000,850,2300),ease=1),.4)
sh(a('C3.2','lettera',-.5),cam('D',(800,1700,1200),LETT))
sh(a('C3.3',d=-.25),cam('D',VISO,(925,1330,900)))
sh(z('C3.3',.35),cam('D',(1050,800,2500),(1060,760,2300)))
sh(a('C3.4','terra',-.4),cam('D',(1110,1060,1150),(1130,1080,900),lambda fr,t,D,T,c:ellisse(fr,*pw((1338,1100),c),*(np.array([92,70])*W/c[2]),(T-a('C3.4','maschere',-.2))/.8)))
sh(a('C3.4','museo',-.5),cam('D',(960,1240,4700),(960,1150,3800)),.4)
def copri(fr,t,D,T,c):return mix(vista('D',c),fr,raschia(c,(t-.3)/(D*.75)))
sh(a('C3.5',d=-.3),cam('W',(1050,760,2300),(1060,740,2150),copri),.3)
sh(a('C3.6',d=-.25),cam('D',(940,1340,1050),VISO))
sh(a('C3.7',d=-.25),cam('D',(760,1730,1000),LETT))
sh(a('C3.8',d=-.25),cam('D',(925,1320,980),(925,1320,900)))
# --- D1
sh(z('C3.8',.5),cam('P',(1050,760,2300),(1080,560,1400)),.5)
sh(a('D1.1',d=-.25),cam('D',(960,1240,3600),(1020,800,2500)),.3)
sh(a('D1.1','padrone',-.6),cam('D',CUP,(1190,300,1000)))
sh(a('D1.1','qualcuno',-.4),cam('P',(960,1180,4500),(960,1200,4350),targa('REMBRANDT ?')))
sh(a('D1.2',d=-.25),cam('D',(1230,262,860),(1230,250,820)))
sh(z('D1.2',.5),cam('P',(1040,470,1000),(1090,520,900)),.5)
def affiora(fr,t,D,T,c):
    c=inter((1150,300,1000),(1190,272,920),t/D);return mix(vista('P',c),vista('D',c),ss((t-.3)/(D*.8)))
sh(a('D1.4',d=-1.9),cam('P',CUP,CUP,affiora),.6)
def scelta(t,D,T):
    fr=np.zeros((H,W,3),np.uint8);c=(1080,960,2900-80*t/D);A=vista('P',c);B=vista('D',c);fr[:,:955]=A[:,480:1435];fr[:,965:]=B[:,480:1435];fr[:,955:965]=(20,24,24)
    q=T>=a('D1.5','tolto',-.4);k=1.
    sfuma_basso(fr,1.)
    posa(fr,testo('LASCIARLO',84,wg=700,al='c'),478,960,ss((T-a('D1.5','lasciato',-.3))/.4),True);posa(fr,testo('TOGLIERLO',84,wg=700,al='c'),1442,960,ss((T-a('D1.5','tolto',-.3))/.4),True);return fr
sh(a('D1.5',d=-.3),cam('P',(960,1240,3300),(960,1240,3800)),.3)
sh(a('D1.5','avreste',-.5),scelta,.3)
sh(a('D1.6',d=-.25),cam('D',(1200,272,900),(1150,300,1000)))
sh(a('D1.7',d=-.25),cam('D',(925,1330,960),(925,1330,900)))
def fine(t,D,T):
    c=inter((1330,1240,4400),(1300,1240,4600),min(1,t/8),1);fr=vista('D',c).copy()
    o=ss((t-1.6)/.8);posa(fr,testo('Alloradillo',92,wg=700,col=ORO),1300,360,o);posa(fr,testo('Un quadro,\nuna storia\nda raccontare.',56,f=CS),1304,490,o)
    k=ss((t-D+.9)/.8);return velo(fr,k)
sh(z('D1.7',.6),fine,.4)
S.sort(key=lambda s:s[0])
# --- scritte sopra tutto: (t0,t1,funzione)
SC=[]
@functools.lru_cache(60)
def alone(w,h):
    m=np.zeros((h+260,w+260),np.float32);m[130:-130,130:-130]=1;m=cv2.GaussianBlur(m,(0,0),55)*.72;return np.zeros(m.shape+(3,),np.float32),m
def posaf(fr,spr,x,y,o):
    h,w=spr[1].shape;posa(fr,alone(w-60,h-70),x-90,y-96,o);posa(fr,spr,x,y,o)
def scritta(t0,t1,s,sz=84,x=110,y=900,**k):SC.append((t0,t1,lambda fr,o:posaf(fr,testo(s,sz,**k),x,y,o)))
def nota(t0,t1,s='ANIMAZIONE'):SC.append((t0,t1,lambda fr,o:posa(fr,testo(s,42,wg=640,col=(236,230,216)),90,52,o)))
def capitolo(t,s,n):SC.append((t+.1,t+3.6,lambda fr,o:(posaf(fr,testo(s,74,wg=650,col=ORO),110,90,o))))
CAP=[(0,'Il muro vuoto'),(a('A2.0',d=-.6),'La ragazza e la lettera'),(a('A3.0',d=-.6),'La tenda'),(a('B1.0',d=-.6),'Il cognome sbagliato'),(a('B2.0',d=-.6),'La lastra'),(a('B3.3',d=-.4),'Il restauro'),(a('C2.0',d=-.6),'Il bisturi'),(a('C3.0',d=-.6),'La lettera cambia'),(a('D1.0',d=-.6),'Chi è stato?')]
for n,(t,s) in enumerate(CAP[1:]):capitolo(t+.2,s,n)
scritta(a('A2.0','intorno'),a('A2.0','davanti'),'Olanda, 1657 circa',84,y=900)
scritta(a('A3.1','pittore'),a('A3.1','avanti',-.5),'La gara fra Zeusi e Parrasio',74,y=850);scritta(a('A3.1','pittore'),a('A3.1','avanti',-.5),'la racconta Plinio il Vecchio',52,y=945,f=CI)
scritta(a('B2.0','quell',-.3),a('B2.0','dottore',-.7),'1979',170,y=810,wg=700,col=ORO)
nota(a('B2.0','raggi',0,2),a('B2.3','vermeer'),'RICOSTRUZIONE GRAFICA DELLA RADIOGRAFIA')
nota(a('A3.0','viene'),z('A3.0',.2))
nota(a('B3.0','dipinge',-.3),a('B3.0','silenzio',-.8))
scritta(a('B3.3',d=0),a('B3.3','deve',-.3),'2017',170,y=810,wg=700,col=ORO)
nota(a('B3.3','deve',.2),z('B3.3',.1))
nota(a('C1.0','immaginate'),z('C1.1',.1),'SCHEMA, SPESSORI NON IN SCALA')
scritta(a('C2.1',d=-.1),z('C2.1',.5),'2018: si fa.',150,y=820,wg=700,col=ORO)
nota(a('C2.0','tremare'),a('C2.0','oppure',-.4));nota(a('C2.0','grattare'),a('C2.0','sbaglia',-.7))
nota(a('C2.2','bisturi'),T1-3)
scritta(a('C3.0','settembre',-.1),a('C3.0','finestra',-.6),'Settembre 2021',110,y=880,wg=700,col=ORO)
scritta(a('C3.4','amore',-.1,2),z('C3.4',.5),'L’amore sincero\nvince sulla bugia',78,y=800)
NOMI=dict(C='CUPIDO',R='LA RAGAZZA')
def battuta(r):
    t0,t1=r['t0']-.1,r['t1']+.45;s=testo('«'+r['testo']+'»',66,f=CI,lar=1500);n=testo(NOMI[r['chi']],36,wg=700,col=ORO);h=s[1].shape[0]-80;y=1010-h
    def f(fr,o):sfuma_basso(fr,o);posa(fr,n,150,y-58,o);posa(fr,s,150,y,o)
    SC.append((t0,t1,f))
for r in TJ['righe']:
    if r['chi']!='N':battuta(r)
ST=[s[0] for s in S]
import bisect
def fotogramma(i):
    T=i/FPS;k=max(0,bisect.bisect_right(ST,T)-1);t0,f,dis=S[k];t1=S[k+1][0] if k+1<len(S) else FINE
    fr=f(T-t0,max(.05,t1-t0),T)
    if dis and k and T-t0<dis:
        p0,pf,_=S[k-1];fr=mix(pf(T-p0,max(.05,t0-p0),T),fr,ss((T-t0)/dis))
    fr=np.ascontiguousarray(fr)
    if not fr.flags.writeable:fr=fr.copy()
    for q0,q1,g in SC:
        if q0<=T<=q1:g(fr,inout(T,q0,q1,.35))
    return fr
if __name__=='__main__':
    import sys
    for j,(s,n) in enumerate(zip(S,S[1:]+[[FINE]])):
        d=n[0]-s[0]
        if d<1.2 or d>8.5:print('piano',j,round(s[0],1),'durata',round(d,1))
    print(len(S),'inquadrature, media',round(FINE/len(S),1),'s');print([(int(t),s) for t,s in CAP])
