from s_nuovo import *
from s_fontana import sala,trono
def scena_mar(u=0,ora='sera'):
    sollevo(24,ora=ora,gente=1) if 0 else cantiere(ora,argani=4)
    r=R_(11)
    for i in range(20):
        x=-4.5+(i%10)*1.0+r.uniform(-.1,.1); y=-9.4+(i//10)*-1.0+(i%2)*.2
        if abs(x-.3)<.9 and y<-9.7: continue
        p=operaio(x,y,(20 if x<0 else -20)+r.uniform(-10,10),i*3+2,nocap=i%2,bocca='n' if i<10 else 'o',testa=(0,(18 if x<0 else -18)))
    g=.06*math.sin(u); return marinaio(.25,-10.5+.0,.06*abs(math.sin(u*1.)),0,1.06,bocca='o',braccia=((-.46,-.12,1.45+g),(.46,-.12,1.5-g)),testa=(-8,0))
def scena_tri(u=0):
    cantiere('sera',argani=0,nuovo_=1); r=R_(3)
    for i in range(22):
        x=-4.2+(i%8)*1.15+r.uniform(-.1,.1); y=-9.0-(i//8)*1.0; 
        p=operaio(x,y,r.uniform(-20,20),i*3+1,nocap=1,bocca='o',braccia=((-.3,-.05,1.75),(.3,-.05,1.75)) if abs(x)<1.3 and i//8==1 else ((-.42,-.05,1.5),(.42,-.05,1.5))); p.location.z=.1*abs(math.sin(u+i*1.3))
    f=fontana(0,-10.0,1.78+.1*abs(math.sin(u)),0,braccia=((-.5,-.05,1.35),(.5,-.05,1.35)),bocca='s'); t=trombettiere(-3.1,-11.6,0,-24,.7+.2*math.sin(u)); t=trombettiere(3.3,-11.6,0,28,.7-.2*math.sin(u))
    for x in(-1.7,1.8): p=operaio(x,-11.9,10*(-1 if x>0 else 1),int(x*3)+9,nocap=0,braccia=((-.3,-.42,.85+.14*math.sin(u*2)),(.3,-.42,.85-.14*math.sin(u*2)))); o=cil(0,0,0,.26,.34,mat('#a8231a',.5),par=p); o.location=(0,-.5,.58); cil(0,-.5,.74,.25,.02,mat('#f2e6c8',.7),par=p); toro(0,-.5,.74,.26,.025,LEG2,None,p); toro(0,-.5,.42,.26,.025,LEG2,None,p)
def palma(x,y,z,rx=0,rz=0,s=1.,par=None,k='#5f8a3a'):
    g=vuoto(x,y,z,rz,s); g.rotation_euler=(math.radians(rx),0,math.radians(rz)); 
    if par: g.parent=par
    tubo([(0,0,0),(0,.05,.8),(0,.3,1.6)],.025,'#8a7a3a',g); m=mat(k,.6)
    for i in range(13):
        t=.35+i*.1; zz=t; yy=.05*min(1,t/.8)+max(0,t-.8)*.3
        for q in(-1,1): l=.55*(1-abs(i-5)/11); tubo([(0,yy,zz),(q*l*.6,yy+.02,zz+.2),(q*l,yy+.06,zz+.16)],.018,m,g)
    return g
if __name__=='__main__':
    scena_mar(); scatti([('mar_a',(-.3,-14.6,1.5),(.2,-10.3,1.35),42,2.8),('mar_b',(.1,-12.5,1.55),(.25,-10.5,1.3),50,2.4)])
    # corde che fumano, secchi d'acqua
    nuovo(); luce('sera'); terra(); castello(camp=1); obelisco(0,0,1.0,12,vest=1); basilica(-15,18); case_intorno(24,8,-6)
    scatti([('corde',(1.3,-6.2,12.0),(.0,-1.4,11.5),46,3)],28) if 0 else None
    for xx in(-.95,-.35,.35,.95): corda((xx,-1.5,11.8),(xx*1.15,-2.9,6.5),0,.11)
    scatti([('corde',(2.0,-7.0,10.2),(0,-1.5,11.0),44,3.2)])
    nuovo(); luce('sera'); terra(); castello(camp=1); base(h=1.); obelisco(0,0,1.0,vest=1); basilica(-15,18); case_intorno(24,8,-6); argano(-3.2,-7.,ang=20,i=2,corda_a=(3.6,-5.4,2.9)); w=mat('#a9dcf0',.05,coat=1,alpha=.75); r=R_(4)
    corda((-3.2,-7.2,.45),(4.2,-5.3,3.1),.05,.1)
    for i,(x,y,a) in enumerate(((-.5,-8.5,170),(1.0,-8.3,185),(2.6,-7.8,190))):
        p=operaio(x,y,a,i*4+1,braccia=((-.2,-.5,1.35),(.2,-.5,1.35)),bocca='o'); q=vuoto(0,-.62,1.42); q.parent=p; q.rotation_euler=(math.radians(68),0,0); tornito([(0,0),(.17,0),(.22,.36),(.2,.36),(.15,.04)],0,0,0,legno(LEG),q); toro(0,0,.28,.21,.02,FERRO,None,q)
        for j in range(150): t=r.random(); sfera(x+r.uniform(-.16,.16)*(1+t),y+.85+1.3*t,1.5+1.0*t-1.1*t*t+r.uniform(-.12,.12),r.uniform(.012,.05),w)
    scatti([('secchi',(.4,-13.2,1.9),(.7,-7.6,1.6),40,3.2)])
    scena_tri(); scatti([('trionfo_a',(1.0,-17.0,2.5),(0,-9.6,2.0),38,4),('trionfo_b',(.3,-13.6,2.6),(0,-10,2.75),52,2.8)])
    # palme al papa
    nuovo(); sala('#5b6b4a'); trono(1.8,1.3,-25); papa(1.6,.85,.3,-38,braccia=((-.55,-.35,1.05),(.34,-.1,.6))); marinaio(-.6,-.1,rot=62,braccia=((-.1,-.45,.95),(.28,-.5,.95))); palma(-.08,-.1,.7,8,-50,1.05); [omino(-1.7-i*.8,.4+i*.25,0,62,**{**MAR,'vest':k,'vest2':'#4a5a78','gonna':i==0,'cap':('lunghi','corti')[i]},braccia=((-.1,-.45,.9),(.26,-.48,.95))) for i,k in enumerate(('#c9983a','#a8432e'))]; [palma(-1.25-i*.8,.45+i*.25,.7,8,-50,.9) for i in range(2)]
    scatti([('palme',(.0,-5.6,1.8),(.2,.4,1.45),40,3.2)])
    # il nome sulla base
    nuovo(); luce('giorno'); terra('#b9a98c'); m=mat('#d9cdb6',.75,tess=22); box(0,0,0,7,2,.5,m,.06); box(0,.1,.5,6.2,2,.35,m,.08); box(0,.2,.85,5.6,2,4.2,m,.04); k=mat('#5a4630',.8)
    for i,t in enumerate(('DOMINICVS  FONTANA','TRANSTVLIT  ET  EREXIT')): scritta3(t,0,-.815,1.62-i*.3,.2,k,sp=.006)
    for i in range(5): box(0,-.81,3.0+i*.34,[3.6,4.2,3.9,4.1,2.4][i],.01,.14,mat('#b3a486',.9),.01)
    for x,a,im in((-1.5,175,3),(1.7,160,8)): operaio(x,-2.2,a,im,nocap=1,vest='#3f6f9a' if x<0 else '#d9622e',vest2='#3a3f4a',testa=(-16,0))
    scatti([('nome_a',(.4,-6.6,1.9),(.1,0,1.75),44,4),('nome_b',(-.5,-3.1,1.75),(.1,-.8,1.52),52,3.5)])
    # cavaliere
    nuovo(); sala(); tavolo(.9,.2,2.2,1.4,.9); r=R_(5); o=mat('#e0b040',.22,metal=1); [cil(.9+r.gauss(0,.3),.15+r.gauss(0,.2),.96+r.random()*.03+.05*j*0,.085,.022,o,rot=(r.uniform(-14,14),r.uniform(-14,14),0)) for j in range(190)]; [cil(.35+.24*i,-.2,.96+.024*j,.085,.022,o) for i in range(5) for j in range(4+(i*3)%7)]
    p=fontana(-.75,.1,rot=18,braccia=((-.34,-.05,.5),(.36,-.22,.62))); tubo([(-.17,-.16,1.02),(0,-.27,.78),(.17,-.16,1.02)],.02,o,p); sfera(0,-.3,.72,.08,o,(1,.4,1),p); [tubo([(0,-.3,.72),(.13*math.cos(a*.785),-.3,.72+.13*math.sin(a*.785))],.02,o,p) for a in range(8)]
    scatti([('cavaliere',(.1,-3.9,1.6),(.1,.1,1.2),44,3)])
    # oggi
    nuovo(); luce('giorno'); box(0,0,-.2,120,120,.2,mat('#a9a49a',.9,tess=20),0); tr=mat('#e6dcc6',.8,tess=30)
    for a in range(24): an=math.radians(a*15); trave((math.cos(an)*2.5,math.sin(an)*2.5,.005),(math.cos(an)*17,math.sin(an)*17,.005),.05,mat('#efe8d8',.8))
    obelisco(0,0,ZB,croce=1); base(h=ZB); g=basilica(0,36,0,1,1.25)
    for q in(-1,1):
        P=[]
        for i in range(24): an=math.radians(-66+i*5.6); P.append((q*(9.5+10*math.cos(an)),1+14*math.sin(an),q*math.cos(an),math.sin(an)))
        for i,(x,y,u,v) in enumerate(P):
            for d in(0,1.5): cil(x+u*d,y+v*d,0,.34,4.1,tr,.3,v=20)
            if i: X=P[i-1]; e=.06; trave((X[0]+X[2]*.75,X[1]+X[3]*.75,4.35),(x+u*.75,y+v*.75,4.35),.5,tr); [trave((X[0]+X[2]*d,X[1]+X[3]*d,4.35),(x+u*d,y+v*d,4.35),.62,tr) for d in(0,1.5)]
            if i%2: omino(x,y,4.66,90*q,.55,vest='#e6dcc6',vest2='#e6dcc6',capk='#e6dcc6',occhi=0) if 0 else cil(x+u*.2,y+v*.2,4.6,.2,.85,tr,.1,v=16)
    r=R_(12)
    for i in range(34):
        x,y=r.uniform(-9,9),r.uniform(-11,7)
        if abs(x)<2.2 and abs(y)<2.4: continue
        k=r.randrange(99); p=omino(x,y,0,math.degrees(math.atan2(-x,y))+r.uniform(-40,40),r.uniform(.82,1),vest=['#d9622e','#3f6f9a','#e9dfc8','#2f8a6c','#c9302a','#f0c83a','#6b4a8a'][k%7],vest2=['#3a3f4a','#5b6b8a','#c9b48a'][k%3],cap=['corti','caschetto','lunghi','chignon','nonno'][k%5],capk=CAP_[k%5],bimbo=k%9==0,gonna=k%4==0,testa=(-10,0),braccia=((-.16,-.42,1.2),(.16,-.42,1.2)) if k%4==1 else None)
        if k%4==1: box(0,-.47,1.18,.2,.03,.32,mat('#16181c',.2,coat=1),.02,None,p)
    scatti([('oggi_a',(3.5,-27,4.2),(0,0,7.2),33,8),('oggi_b',(-2.6,-13.5,1.3),(0,0,6.6),25,8)])
