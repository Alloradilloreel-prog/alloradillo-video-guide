"""Oggetti del 1973 per il diorama: tutti senza marchio"""
from d3 import *
VET=lambda k='#9fb6bd':mat(k,.08,metal=.0,coat=1)
FAM=dict(aldo=dict(vest='#7a5a3c',vest2='#3c4658',baffi=1,cravatta='#b23a2a',capk='#2e1c14'),rosa=dict(vest='#c8763a',vest2='#a34f2c',gonna=1,cap='chignon',capk='#5a3218',grem='#efe3c8'),carla=dict(vest='#3f7f78',gonna=1,cap='caschetto',capk='#2a1a12'),paolo=dict(bimbo=1,vest='#d9a22e',vest2='#6b7a3a',capk='#8a5226'),fid=dict(vest='#8c2f2a',vest2='#2f3a52',cap='corti',capk='#8a4a22'))
def P(n,x,y,z=0,rot=0,**k): d=dict(FAM[n]); d.update(k); return omino(x,y,z,rot,**d)
def auto(x,y,rot=0,k='#d9c9a0',s=1.,aperta=0,taxi=0):
    """utilitaria squadrata generica; lunga 3, larga 1.5; muso verso -y"""
    p=vuoto(x,y,0,rot,s); m=mat(k,.28,coat=.8); cr=mat('#d8d8d8',.18,metal=1); ne=mat('#1b1b1d',.7)
    a=[(-1.5,.3),(-1.5,.78),(-1.42,.86),(-.62,.92),(1.38,.9),(1.5,.8),(1.5,.3)]
    o=estruso(a,1.5,m,0,0,0,(0,0,90),.09,p)   # profilo lungo y
    # tetto e montanti
    if not aperta: estruso([(-.72,.88),(-.36,1.5),(-.26,1.55),(.86,1.55),(.98,1.5),(1.3,.88)],1.3,m,0,0,0,(0,0,90),.06,p)
    else:
        box(0,.3,1.49,1.32,1.3,.07,m,.04,None,p)
        for q in(-1,1): tubo([(q*.62,-.68,.9),(q*.6,-.5,1.22),(q*.58,-.33,1.52)],.035,m,p); tubo([(q*.62,1.2,.9),(q*.6,.95,1.5)],.05,m,p); tubo([(q*.64,.3,.9),(q*.6,.3,1.5)],.035,m,p)
    if not aperta:
        v=mat('#26343a',.06,coat=1)
        estruso([(-.6,.93),(-.33,1.42),(.22,1.42),(.22,.93)],1.325,v,0,0,0,(0,0,90),.03,p); estruso([(.32,.93),(.32,1.42),(.84,1.42),(1.08,.93)],1.325,v,0,0,0,(0,0,90),.03,p)
        box(0,-.60,.98,1.1,.02,.5,v,.01,(-31,0,0),p); box(0,1.175,.98,1.05,.02,.44,v,.01,(27,0,0),p)
    for q in(-1,1):
        for yy in(-.95,.95): cil(q*.68,yy,.0,.31,.2,ne,bev=.05,rot=(0,90,0),par=p).location=(q*.68,yy,.31); cil(q*.785,yy,0,.17,.03,cr,bev=.01,rot=(0,90,0),par=p).location=(q*.79,yy,.31)
        cil(q*.52,-1.5,0,.13,.05,mat('#fff3cf',.1,coat=1),rot=(90,0,0),par=p).location=(q*.52,-1.52,.66); toro(q*.52,-1.54,.66,.135,.018,cr,(90,0,0),p); box(q*.6,1.52,.6,.16,.03,.12,mat('#a81f1a',.2,coat=1),.02,None,p); box(q*.755,-.05,.8,.02,.16,.025,cr,.005,None,p)
    for yy,z in((-1.56,.36),(1.56,.36)): box(0,yy,z,1.5,.07,.1,cr,.03,None,p)
    box(0,-1.51,.56,.62,.03,.2,mat('#2a2a2c',.5),.02,None,p); 
    if taxi: box(0,.2,1.56,.42,.16,.15,mat('#f4e9c8',.3,em=.6),.03,None,p); scritta3('TAXI',0,.115,1.635,.12,'#1a1a1a',par=p)
    return p
def cavallo(x,y,rot=0,k='#7a4a2a',s=1.,passo=0,sella='#8c2f2a',crin='#2a1a12'):
    """cavallo di legno tornito, muso verso -y"""
    p=vuoto(x,y,0,rot,s); m=mat(k,.42,legno=1.4,coat=.3); c=mat(crin,.6,rum=20)
    sfera(0,0,1.15,.42,m,(.82,1.55,.9),p)
    tubo([(0,-.42,1.25),(0,-.68,1.62),(0,-.84,2.0)],.2,m,p); sfera(0,-1.02,2.02,.2,m,(.85,1.55,.9),p,(18,0,0)); sfera(0,-1.27,1.92,.13,m,(1,1.1,1),p)
    for q in(-1,1): cil(q*.1,-.82,2.14,.05,.18,m,.01,.005,None,p); sfera(q*.165,-1.02,2.08,.03,mat('#120c08',.1),(1,1,1),p)
    tubo([(0,-.72,2.24),(0,-.56,1.95),(0,-.42,1.6),(0,-.3,1.45)],.075,c,p); tubo([(0,.6,1.3),(0,.85,1.15),(0,.9,.65)],.07,c,p)
    for i,(q,yy) in enumerate(((-1,-.42),(1,-.42),(-1,.42),(1,.42))):
        d=(.16 if (i in(0,3)) else -.16)*passo; tubo([(q*.2,yy,1.),(q*.2,yy+d*.4,.55),(q*.2,yy+d,.08)],.085,m,p); cil(q*.2,yy+d,0,.1,.1,c,.085,.01,None,p)
    if sella: sfera(0,.02,1.42,.3,mat(sella,.6),(.95,.95,.5),p)
    tubo([(-.17,-1.2,2.0),(0,-1.3,2.08),(.17,-1.2,2.0),(.2,-.7,1.75),(.12,-.2,1.62)],.015,'#2a1810',p)
    return p
def palazzo(x,y,w,h,k,rot=0,piani=3,col=4,persiane='#3f5a48',prof=2,neg=1,luce=0,seme=0):
    """facciata verso -y"""
    r=random.Random(seme+int(x*7)); p=vuoto(x,y,0,rot); m=mat(k,.9,tess=40); b=mat('#e8dcc4',.8); box(0,prof/2,0,w,prof,h,m,.03,None,p); box(0,prof/2-.05,h,w+.3,prof+.3,.14,b,.04,None,p); box(0,-.02,1.95 if neg else .5,w+.06,.1,.1,b,.02,None,p)
    ph=(h-2.2)/piani; pe=mat(persiane,.6); ve=mat('#2a3338',.1,coat=1); acc=mat('#ffcf7a',.5,em=3.5)
    for j in range(piani):
        for i in range(col):
            xx=-w/2+w*(i+.5)/col; z=2.3+j*ph; hh=ph*.62; ww=min(.62,w/col*.42); L=luce and r.random()<luce; box(xx,-.01,z,ww,.05,hh,acc if L else ve,.01,None,p); box(xx,-.03,z-.08,ww+.2,.16,.07,b,.02,None,p); box(xx,-.02,z+hh,ww+.16,.1,.07,b,.02,None,p)
            if r.random()<.75 or L:
                for q in(-1,1): box(xx+q*(ww*.75+.02),-.045,z,ww*.48,.04,hh,pe,.008,None,p); [box(xx+q*(ww*.75+.02),-.07,z+hh*(.08+.115*n),ww*.4,.02,.025,pe,.004,None,p) for n in range(8)]
            else: box(xx,-.045,z,ww,.05,hh,pe,.008,None,p); [box(xx,-.075,z+hh*(.08+.115*n),ww*.9,.02,.025,pe,.004,None,p) for n in range(8)]
            if j and r.random()<.3: box(xx,-.22,z-.12,ww+.6,.42,.06,b,.02,None,p); [box(xx-(ww+.5)/2+n*(ww+.5)/7,-.41,z-.06,.02,.02,.4,'#2a2a2a',.003,None,p) for n in range(8)]; box(xx,-.41,z+.33,ww+.56,.03,.03,'#2a2a2a',.004,None,p)
    if neg:
        n=max(2,int(w/1.9))
        for i in range(n):
            xx=-w/2+w*(i+.5)/n; ww=w/n*.72
            if i%3==1: box(xx,-.01,.02,.8,.08,1.7,mat('#5b3a22',.5,legno=1),.02,None,p); sfera(xx+.28,-.07,.85,.035,mat('#c9a24a',.2,metal=1),par=p)
            else: box(xx,-.02,.35,ww,.05,1.3,mat('#ffd68a',.4,em=2) if luce and i%2 else ve,.01,None,p); box(xx,-.3,1.62,ww+.15,.6,.05,mat(r.choice(['#a8432e','#3f6a5a','#c9983a','#2f4d6b']),.8),.015,(16,0,0),p)
    return p
def lampione(x,y,acc=0,h=3.3,W=60):
    g=mat('#33403c',.45); cil(x,y,0,.12,.25,g,.07); cil(x,y,.2,.045,h,g); tubo([(x,y,h+.1),(x,y-.02,h+.35),(x+(-.35 if x>0 else .35),y,h+.4)],.03,g); xx=x+(-.38 if x>0 else .38); cil(xx,y,h+.26,.17,.12,g,.06); sfera(xx,y,h+.22,.13,mat('#ffe3a8' if acc else '#cfd2cc',.3,em=14 if acc else 0),(1,1,.8))
    if acc: punto(xx,y,h-.05,W,'#ffc983',.12)
def albero(x,y,s=1.,k='#5b4632'):
    r=random.Random(int(x*13+y*7)); m=mat(k,.9)
    tubo([(x,y,0),(x+.03,y,1.),(x,y,1.9*s)],.09*s,m)
    for i in range(9): a=i*2.4; l=r.uniform(.6,1.1)*s; z=r.uniform(1.2,1.9)*s; tubo([(x,y,z),(x+math.cos(a)*l*.5,y+math.sin(a)*l*.5,z+l*.6),(x+math.cos(a)*l*.8,y+math.sin(a)*l*.8,z+l*1.2)],.028*s,m)
def corso(luce=0,alterni=0,notte=0):
    """corso di citta' lungo y; larghezza strada 6"""
    box(0,8,-.12,60,60,.12,mat('#77736d' if not notte else '#4a4a52',.92,tess=55),0)
    for q in(-1,1): box(q*4.1,10,0,2.0,46,.13,mat('#b9ae9c',.9,tess=30),.03); box(q*3.08,10,0,.12,46,.15,mat('#d6cdbb',.8),.03)
    for i in range(16): box(0,-7+i*2.4,.001,.13,1.2,.006,mat('#efe8d6',.8),0)
    K=['#d9a45a','#c8714a','#e2c48c','#b85f45','#d8b077','#cf8a56','#e6cfa2','#b9744e']; PE=['#3f5a48','#5b3a2a','#40566b','#4b5a3a']
    y=-6
    for i in range(8):
        for q in(-1,1): w=5.; palazzo(q*5.1,y+i*5.05+2.5,w,6.4+((i*3+(q>0)*2)%4)*.7,K[(i*2+(q>0)*3)%8],rot=-90*q if q<0 else -90,persiane=PE[(i+(q>0))%4],piani=3,col=4,luce=luce,seme=i*2+(q>0)) if 0 else palazzo(q*5.1,y+i*5.05+2.5,w,6.4+((i*3+(q>0)*2)%4)*.7,K[(i*2+(q>0)*3)%8],rot=(90 if q<0 else -90),persiane=PE[(i+(q>0))%4],piani=3,col=4,luce=luce,seme=i*2+(q>0))
    palazzo(0,33,12,9,'#d8b077',0,piani=3,col=7,seme=5,luce=luce); 
    for i in range(6):
        for q in(-1,1): lampione(q*3.35,-3+i*5.2,acc=(alterni and i%2==0) or (luce and not alterni),W=150); 
        for q in(-1,1): albero(q*3.6,-.4+i*5.2,1.25)
def pattini(p):
    """la figura va messa a z=.27: gambe corte e pattini a rotelle"""
    for q in(-1,1):
        cil(q*.13,0,-.17,.05,.2,mat('#f0e6d2',.6),par=p); sfera(q*.13,-.03,-.17,.075,mat('#f0e6d2',.6),(1,1.5,.8),p); box(q*.13,-.03,-.235,.13,.34,.03,'#c9cdd0',.01,None,p)
        for yy in(-.15,.09):
            for a in(-.06,.06): o=cil(0,0,0,.04,.035,'#b23a2a',par=p,rot=(0,90,0)); o.location=(q*.13+a,yy,-.23)
def palla(x,y,z,r=.17):
    sfera(x,y,z+r,r,mat('#efe9dc',.45,coat=.3)); n=mat('#26221e',.5)
    for a,b in((90,0),(27,0),(27,72),(27,144),(27,216),(27,288),(-27,36),(-27,108),(-27,180),(-27,252),(-27,324)):
        a,b=math.radians(a),math.radians(b); v=Vector((math.cos(a)*math.cos(b),math.cos(a)*math.sin(b),math.sin(a))); o=cil(0,0,0,r*.3,.012,n,v=5,bev=.002); o.location=Vector((x,y,z+r))+v*(r-.004); o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
def telefono(x,y,z,rot=0,s=1.,k='#8f8f8a',cornetta=1,lucch=0,par=None):
    """telefono grigio a disco, generico"""
    p=vuoto(x,y,z,rot,s); 
    if par: p.parent=par
    m=mat(k,.3,coat=.5); sc=mat('#3a3a3c',.3,coat=.5)
    estruso([(-.32,0),(.32,0),(.32,.1),(.12,.36),(-.12,.36),(-.2,.34),(-.32,.1)],.56,m,0,0,0,(0,0,90),.05,p)
    d=vuoto(0,-.285,.222); d.parent=p; d.rotation_euler=(math.radians(63.4),0,0); cil(0,0,0,.215,.02,mat('#e9e4d6',.4),par=d); cil(0,0,.02,.2,.018,sc,par=d,v=60); cil(0,0,.036,.075,.012,mat('#e9e4d6',.4),par=d)
    for i in range(10): a=math.radians(60+i*28.5); cil(math.cos(a)*.143,math.sin(a)*.143,.033,.028,.008,mat('#f4efe2',.5),par=d,bev=0)
    if lucch: cil(.14,-.02,.04,.03,.05,mat('#c9a24a',.2,metal=1),par=d); box(.143,-.05,.075,.13,.12,.05,mat('#d2a93e',.2,metal=1),.015,None,d); toro(.143,.03,.1,.045,.013,mat('#cfcfcf',.15,metal=1),None,d); box(.143,-.055,.126,.018,.045,.004,'#1a1410',0,None,d)
    if cornetta: cornetta_(0,.02,.44,p)
    for q in(-1,1): box(q*.17,.02,.33,.06,.2,.1,m,.02,None,p)
    return p
def cornetta_(x,y,z,p=None,rot=None):
    h=vuoto(x,y,z); 
    if p: h.parent=p
    if rot: h.rotation_euler=[math.radians(a) for a in rot]
    m=mat('#8f8f8a',.3,coat=.5); tubo([(-.27,0,-.02),(-.15,0,.06),(.15,0,.06),(.27,0,-.02)],.048,m,h)
    for q in(-1,1): cil(q*.29,0,-.1,.095,.09,m,.07,.02,None,h)
    return h
def tavolo(x,y,lx,ly,h,k='#8a5a34',tov=None,par=None):
    m=mat(k,.4,legno=1.2,coat=.4); box(x,y,h-.06,lx,ly,.06,m,.02)
    for a in(-1,1):
        for b in(-1,1): cil(x+a*(lx/2-.1),y+b*(ly/2-.1),0,.035,h-.05,m,.05)
    if tov: box(x,y,h,lx+.12,ly+.12,.012,mat(tov,.9,rum=60),.005); 
def sedia(x,y,rot=0,k='#7a4a2a',h=.5,seduta=1):
    p=vuoto(x,y,0,rot); m=mat(k,.45,legno=1.2,coat=.3); seduta and box(0,0,h-.05,.52,.5,.05,mat('#c9a25a',.9,rum=50),.02,None,p)
    for a in(-1,1):
        cil(a*.21,-.2,0,.028,h-.04,m,par=p); cil(a*.21,.22,0,.028,1.15,m,par=p)
    for z in(.7,.86,1.02): box(0,.22,z,.42,.03,.07,m,.01,None,p)
    return p
def lampada(x,y,z,k='#d98a3a',W=90,acc=1,filo=6.):
    cil(x,y,z,.36,.24,mat(k,.45,coat=.3,em=.35 if acc else 0),.14,.02); cil(x,y,z+.2,.008,filo,'#2a2018',bev=0)
    if acc: sfera(x,y,z+.03,.09,mat('#fff0c8',.4,em=16)); punto(x,y,z-.12,W,'#ffc27a',.12)
def sigaretta(x,y,z,rot=(0,0,0),s=1.,par=None):
    p=vuoto(x,y,z,0,s); p.rotation_euler=[math.radians(a) for a in rot]
    if par: p.parent=par
    cil(0,0,0,.014,.05,'#c98a4a',par=p,bev=0); cil(0,0,.05,.014,.13,'#f4f0e6',par=p,bev=0); cil(0,0,.18,.014,.018,mat('#ff5a1a',.5,em=3.5),par=p,bev=0); return p
def tv(x,y,z,rot=0,s=1.,schermo=None,em=2.):
    """televisore in legno; schermo verso -y; s=1: largo 1.5"""
    p=vuoto(x,y,z,rot,s); l=mat('#7a4a28',.35,legno=1.3,coat=.6); box(0,.3,0,1.5,.85,1.02,l,.06,None,p); box(0,-.135,.05,1.38,.04,.92,mat('#d8cfb8',.5),.03,None,p); box(-.2,-.16,.1,.93,.04,.8,mat('#17181a',.2,coat=1),.09,None,p)
    q=box(-.2,-.185,.15,.82,.025,.7,schermo or mat('#8fa9b8',.2,em=em),.07,None,p)
    for i in range(2): cil(.5,-.17,0,.075,.06,mat('#c9a24a',.25,metal=1),rot=(90,0,0),par=p).location=(.5,-.18,.82-i*.2)
    for i in range(7): box(.5,-.16,.14+i*.045,.2,.02,.02,'#4a3a28',.004,None,p)
    for a in(-1,1): tubo([(0,.35,1.02),(a*.4,.35,1.65)],.012,mat('#d8d8d8',.15,metal=1),p); sfera(a*.4,.35,1.65,.025,mat('#d8d8d8',.15,metal=1),par=p)
    return p
def stanza(k,k2='#8a5a34',w=8,d=6,h=4.2,parato=None,finestra=None,zocc='#5a3a24',lati=1):
    box(0,0,-.1,w+2,d+2,.1,mat(k2,.45,legno=-1.0,coat=.25),0); m=mat(k,.9,rum=40); box(0,d/2+.05,0,w+2,.1,h,m,0); box(0,d/2-.02,0,w+2,.06,.2,zocc,.01)
    if lati:
        for q in((-1,1) if lati==1 else (-1,)): box(q*(w/2+.05),0,0,.1,d,h,m,0); box(q*(w/2-.02),0,0,.06,d,.2,zocc,.01)
    if parato:
        r=random.Random(3); pm=mat(parato,.9); 
        for i in range(int(w/.55)):
            for j in range(int(h/.55)): 
                x,z=-w/2+.28+i*.55,.45+j*.55
                if z<h-.2: o=cil(x+(.27 if j%2 else 0),d/2-.005,0,.17,.012,pm,rot=(90,0,0),bev=0,v=24); o.location=(x+(.27 if j%2 else 0),d/2-.004,z); o=cil(0,0,0,.08,.014,m,rot=(90,0,0),bev=0,v=20); o.location=(x+(.27 if j%2 else 0),d/2-.008,z)
def quadretto(x,y,z,w,h,k='#c9a24a',kk='#6b8a7a'): box(x,y,z,w,.05,h,mat(k,.35,metal=.6),.02); box(x,y-.02,z+.05,w-.1,.03,h-.1,mat(kk,.6),.005); sfera(x+w*.15,y-.035,z+h*.65,w*.1,'#f1dca0',(1,.1,1)); estruso([(-w/2+.05,0),(w/2-.05,0),(w/2-.05,h*.3),(0,h*.42),(-w/2+.05,h*.22)],.012,'#3f5a48',x,y-.038,z+.05,None,0)
