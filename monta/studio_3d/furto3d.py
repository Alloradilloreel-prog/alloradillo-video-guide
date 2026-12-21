import sys,os,random; from studio import *; import math,cv2
FP=10; D=31.0
nuovo(432,768,10)
import json
# --- quadri generici per la quadreria (inventati): macchie scure
os.makedirs('tex',exist_ok=True); rg=np.random.default_rng(5)
for i in range(7):
    p=f'tex/gen{i}.png'
    if not os.path.exists(p):
        a=cv2.resize(rg.random((6,5)).astype(np.float32),(240,300),interpolation=cv2.INTER_CUBIC)[:,:,None]*np.array([.20,.30,.38]); a[:120]*=np.linspace(1.9,1,120)[:,None,None]
        b=(np.clip(a,0,1)*255).astype(np.uint8).copy()
        if i%2: cv2.ellipse(b,(120,120),(26,34),0,0,360,(95,130,165),-1); cv2.ellipse(b,(120,235),(70,85),0,0,360,(30,32,48),-1)
        cv2.imwrite(p,cv2.GaussianBlur(b,(0,0),4))
mu=mat('muro',.24,.9); pa=mat('pav',(.24,.19,.14),.35); zo=mat('zoc',.08); oro=mat('oro',(.5,.38,.16),.35); leg=mat('leg',(.16,.10,.06),.5); pie=mat('pie',.5,.9); fe=mat('ferro',.03,.4); chi=mat('chi',.62); ott=mat('ott',(.7,.55,.25),.25)
fas=lambda t,a,b: max(0,min(1,(t-a)/(b-a))); S=lambda x:x*x*(3-2*x)
HERE='/home/claude/lavoro/tv/'
la=dict(g=mat('camice',.72,.9),p=mat('pantl',.07,.8),s=mat('scal',.02,.3),v=mat('pelle',(.60,.46,.36),.6),n=mat('nero',.018,.5),c=mat('capl',.06,.7))
idr=dict(g=mat('blu',(.06,.10,.2),.8),p=mat('panti',(.09,.09,.11),.8),s=la['s'],v=la['v'],n=mat('capi',(.10,.055,.03),.5),c=mat('capi2',(.13,.10,.07),.8))
gua=dict(g=mat('gg',.04,.7),p=mat('gp',.04,.8),s=la['s'],v=la['v'],n=mat('gb',.45,.6),c=mat('gk',.04,.6))
sig=dict(g=mat('sg',(.14,.12,.10),.8),p=mat('sp',.10,.8),s=la['s'],v=la['v'],n=la['n'],c=la['c'])
def gioconda(n,cx,cy,cz,rot,con_cornice=True,w=.53,h=.77):
    """crea quadro (53x77 cm) come insieme di pezzi con origine nel centro"""
    P=[telo(n+'t',0,-.012,0,w,h,HERE+'tex/gioconda.png'),box(n+'r',-w/2,w/2,-.01,.012,-h/2,h/2,leg)]
    if con_cornice: P+=cornice(n+'c',0,.012,0,w,h,.10,oro,.06)
    return P
def metti(P,pos,rot): 
    for o in P: o.location=pos; o.rotation_euler=rot
def cammina(t,v=1.0,sw=1.0):
    f=t*v*2*math.pi*.9; a=math.sin(f)
    return ((-.09,-.30*a*sw,.09*max(0,math.cos(f))*sw),(.09,.30*a*sw,.09*max(0,-math.cos(f))*sw)),((-.27,.24*a*sw-.06,.88),(.27,-.24*a*sw-.06,.88)),.90+.02*abs(math.cos(f))
FERMO=((-.10,-.03,0),(.10,.02,0))
# ---------- SCENA 1: SALON CARRE' ----------
def salone():
    amb(.10)
    box('muro',-6,6,0,.2,0,6,mu); box('pav',-6,6,-8,0,-.1,0,pa); box('zoc',-6,6,-.05,0,0,.55,zo)
    lay=[(-1.12,1.75,.72,.95,0),(1.12,1.72,.72,1.0,1),(-1.12,3.0,.85,1.0,2),(0,3.05,.95,.95,3),(1.15,3.05,.8,1.0,4),(-2.15,1.9,.8,1.3,5),(2.2,1.9,.8,1.3,6),(2.2,3.3,.8,.9,0),(-2.15,3.4,.8,.9,1)]
    for i,(x,z,w,h,k) in enumerate(lay): telo('q%d'%i,x,-.03,z,w,h,HERE+f'tex/gen{k}.png'); cornice('k%d'%i,x,0,z,w,h,.10,oro,.08)
    for i,(x,z) in enumerate(((-.16,1.98),(.16,1.98),(-.16,1.42),(.16,1.42))): solido('h%d'%i,[('c',(x,0,z),(x,-.05,z),.012,.012),('c',(x,-.05,z),(x,-.05,z+.03),.012,.010)],fe,.005,.006)
    solido('ring',[('c',(-3+.75*i,-.95,.95),(-2.25+.75*i,-.95,.95),.02,.02) for i in range(8)],ott,.01,.014)
    for i in range(5): solido('rp%d'%i,[('c',(-2.6+1.3*i,-.95,0),(-2.6+1.3*i,-.95,.95),.018,.018)],ott,.01,.012)
    luce('l1','AREA',(0,-3.2,5.6),330,(0,-.4,1.4),2.5); luce('l2','AREA',(1.5,-6,4),90,(0,0,1.5),1.5)
P1=(1.25,-5.3,3.55); V1=(-.05,-.3,1.55)
def s1(t):
    for i in range(4): bpy.data.objects['h%d'%i].hide_render=t<2.85
    # t 0-6.6: entra, stacca, se ne va
    cam(P1,V1,34)
    y=-.62
    if t<1.7: x=2.7-2.7*S(fas(t,0,1.7)); pi,ma,an=cammina(t); persona('la',(x,-.62),-math.pi/2,ma,pi,an,-.05,(0,0),la,1.,True,None,True); metti(QG,(0,-.03,1.70),(0,0,0)); return
    if t<4.0:   # di spalle, stacca
        a=S(fas(t,1.9,2.5)); b=S(fas(t,2.9,3.6)); gu=.9*math.sin(fas(t,1.75,2.4)*math.pi*2) if t<2.4 else 0
        z=1.70+.05*math.sin(math.pi*fas(t,2.6,3.0))-.38*b; q=(0,-.03-.30*b,z)
        L=lambda dx,dz:( -dx*1.0, -( -(-.62)+0+q[1]) if 0 else -( q[1]+.62), z+dz)
        ma=[]
        for s in(-1,1):
            ri=np.array([s*.27,-.05,.9]); ar=np.array([s*.36,-(q[1]+.62-.03),z-.12]); ma.append(tuple(ri+(ar-ri)*a))
        persona('la',(0,-.66),math.pi,ma,FERMO,.93,.02,(gu,0),la,1.,True,None,True); metti(QG,q,(0,0,0)); return
    u=t-4.0; x=-2.9*fas(u,0,2.4)**1.05; pi,ma,an=cammina(u,1.15); X=x
    persona('la',(X,-.66),-math.pi/2 if 0 else math.pi/2*-1,ma,pi,an,-.06,(0,0),la,1.,True,None,True) if 0 else persona('la',(X,-.66),-math.pi/2,((-.2,-.36,1.02),(.2,-.36,1.02)),pi,an,.03,(-.9 if .5<u<1.1 else 0,0),la,1.,True,None,True)
    metti(QG,(X-.40,-.66,1.18+.012*math.sin(u*11)),(0,0,-math.pi/2)); 
# martedi': custode e signore davanti al vuoto
def s4(t):
    cam(P1,V1,34); metti(QG,(50,0,0),(0,0,0))
    x=2.6-1.95*S(fas(t,0,1.8)); 
    if t<1.8: pi,ma,an=cammina(t); persona('gu',(x,-1.35),-math.pi/2,ma,pi,an,-.03,(0,0),gua,1.,True,'k'); 
    else:
        g=S(fas(t,2.0,2.4)); sc=S(fas(t,3.3,3.7))*(1-S(fas(t,4.5,4.9))); an=-math.pi/2-g*(math.pi/2-.35)
        m=((-.27-.10*sc,-.06-.25*sc,.88+.30*sc),(.27+.10*sc,-.06-.25*sc,.88+.30*sc)); persona('gu',(.65,-1.35),an,m,FERMO,.93+.02*sc,.0,(.75*sc,0),gua,1.,True,'k')
    # il pittore col cavalletto
    ind=S(fas(t,1.3,1.9))*(1-S(fas(t,3.3,3.8))); persona('si',(-.62,-1.55),math.pi-.25,((-.24,-.05-.45*0,.9),(.27-.05*ind,-.06-.5*ind,.9+.62*ind)),FERMO,.93,.0,(-.9*S(fas(t,3.0,3.4)),0),sig,.98,True,None)
# ---------- SCENA 2: SCALETTA + PORTA ----------
def scala():
    amb(.05)
    box('fondo',-3,.05,0,.2,0,4.5,pie); box('fondo2',1.05,3,0,.2,0,4.5,pie); box('fondo3',.05,1.05,0,.2,2.15,4.5,pie); box('pav',-3,3,-6,3,-.1,0,mat('pav2',.18,.7)); box('fuori',-2,3,3,3.1,0,4,mat('luce',.95,.9,1.3)); box('sin',-1.75,-1.6,-6,0,0,4.5,pie)
    for i in range(9): box('gr%d'%i,-1.6,-.75,-.32*(i+1) if 0 else -2.9+.32*i,-2.9+.32*(i+1),0,.17*(i+1),mat('gra',.3,.8))
    box('por',.05,1.05,-.05,0,0,2.15,leg); cornice('pf',.55,0,1.075,1.02,2.15,.09,mat('pf',.33),.08)
    for i,z in enumerate((.35,1.2)): cornice('pp%d'%i,.55,-.05,z+.25,.6,.5,.03,mat('pan',.08,.5),.02)
    luce('l1','AREA',(1.6,-3.6,3.9),150,(.2,-.6,1),1.); luce('l2','AREA',(-.8,-5.4,3.2),50,(0,0,1),1.)
    global POM; POM=solido('pom',[('c',(0,0,0),(0,-.06,0),.016,.016),('e',(0,-.085,0),(.04,.034,.04),None)],ott,.008,.006)
P2=(-.55,-4.7,3.0); V2=(.28,-.4,1.12)
def s2(t):
    # t 0-3.2: posa vetro e cornice, si infila il quadro sotto il camice
    cam(P2,V2,33); POM.location=(.93,-.05,1.02); via('id')
    a=S(fas(t,.3,1.1)); 
    metti(CO,(-.45,-1.05+.0,.52 if t>1.1 else .52+(1-a)*.45),(-.16,0,.25)); 
    if t<1.4: persona('la',(-.35,-1.75),math.pi-.1,((-.33,-.42,.62+.4*(1-a)),(.33,-.42,.62+.4*(1-a))),FERMO,.93-.12*a,.0-.35*a,(0,.1),la,1.,True,None,True); metti(QG,(50,0,0),(0,0,0)); return
    x=S(fas(t,1.5,2.0)); b=S(fas(t,2.1,2.9)); an=math.pi-.1+ (math.pi+.1)*x
    persona('la',(-.05,-1.7),an,((-.22,-.34+.12*b,1.08),(.22,-.34+.12*b,1.08)),FERMO,.93,.02,(0,.35*(1-b)),la,1.,True,None,True)
    if x>.6: metti(QG,(-.05,-1.7-.36+.30*b,1.12),(0,0,0)); 
    else: metti(QG,(50,0,0),(0,0,0))
    if b>.45: metti(QG,(50,0,0),(0,0,0))
def s3(t):
    # t 0-9: porta chiusa, smonta pomello, idraulico
    cam(P2,V2,33); metti(CO,(-.45,-1.05,.52),(-.16,0,.25)); metti(QG,(50,0,0),(0,0,0))
    tolto=t>2.6
    ap=S(fas(t,7.2,7.9)); 
    for n in('por','pp0a','pp0b','pp0c','pp0d','pp1a','pp1b','pp1c','pp1d'):
        o=bpy.data.objects[n]; R=rotz(-1.62*ap); c=np.array([.05,0,0]); q=c-R@c; o.location=tuple(q); o.rotation_euler=(0,0,-1.62*ap)
    pd=(.93,-.05,1.02)
    if t<2.6:
        sc=.05*math.sin(t*26) if .4<t<1.6 else 0; gi=.03*math.sin(t*18) if t>=1.6 else 0
        POM.location=(pd[0],pd[1]+sc*.3,pd[2])
        persona('la',(.62,-.72),math.pi+.2,((-.24,-.52+sc,1.02+gi),(.28,-.30,.98)),FERMO,.93+sc*.2,-.08+sc,(0,0),la,1.,True,None,True); via('id'); return
    if t<5.0:
        # si gira verso la telecamera col pomello in mano
        g=S(fas(t,2.7,3.2)); gu=.0; an=math.pi+.2-(math.pi+.2)*g; k=S(fas(t,3.0,3.5))
        m=((-.26,-.05-.22*k,.9+.38*k),(.26,-.05-.22*k*0,.9)); persona('la',(.45,-.95),an,m,FERMO,.93,0,(.75*math.sin(max(0,t-3.4)*4.2) if 3.4<t<4.6 else 0,.25*k),la,1.,True,None,True)
        r=rotz(an)@np.array([m[0][0]+0.,m[0][1]-.06,m[0][2]+.10]); POM.location=(.45+r[0],-.95+r[1]+.05,r[2])
    else:
        # nasconde il pomello dietro la schiena
        k=S(fas(t,5.0,5.4)); es=S(fas(t,7.9,8.9)); X=.0+.45*(1)-.55*k*(1-S(fas(t,7.9,8.3))); 
        if t<7.9: persona('la',(X,-1.05),.55*k,((-.26+.16*k,-.27+.5*k,1.28-.33*k),(.26,-.05,.9)),FERMO,.93,0,(.45*k,0),la,1.,True,None,True); POM.location=(50,0,0)
        else:
            u=t-7.9; pi,ma,an=cammina(u,1.3); ma=tuple((m[0]*.8,m[1]*.5,m[2]) for m in ma); persona('la',(-.10+.74*fas(u,0,.55),-1.05+2.9*fas(u,.25,1.25)),math.pi-.35*(1-fas(u,.2,.5)),ma,pi,an,-.05,(0,0),la,1.,True,None,True); POM.location=(50,0,0)
    if t>=4.6:
        u=t-4.6; w=fas(u,0,1.5); 
        if w<1: pi,ma,an=cammina(u,1.0); persona('id',(2.0-1.15*S(w),-1.15+.25*S(w)),-math.pi/2,ma,pi,an,-.03,(0,0),idr,1.04,True,'b')
        elif t<7.9:
            la_=S(fas(u,1.7,2.2)); gi=.05*math.sin(t*15) if u>2.1 else 0; persona('id',(.85,-.90),-math.pi/2-(math.pi/2-.1)*S(fas(u,1.5,1.9)),((-.24,-.05-.45*la_,.9+.12*la_+gi*.4),(.25,-.05-.28*la_,.9+.05*la_)),FERMO,.93,-.12*la_,(.0,0),idr,1.04,True,'b')
        else:
            sa=S(fas(t,8.1,8.4)); persona('id',(1.32,-.95),-.35-.6*0,((-.27,-.05,.9),(.30+.05*sa,-.05-.22*sa,.9+.72*sa+.0)),FERMO,.93,0,(-.5,0),idr,1.04,True,'b')
TAGLI=[(0,s1,'salone',0),(6.4,s2,'scala',0),(9.4,s3,'scala',0),(18.6,s4,'salone',0),(24.4,None,'fine',0)]
QG=CO=None
def prepara(a):
    global QG,CO
    for o in list(bpy.data.objects): 
        if o.type!='CAMERA': bpy.data.objects.remove(o)
    if a=='salone': salone()
    else: scala()
    QG=gioconda('QG',0,0,0,0,a=='salone')
    if a=='scala': CO=cornice('CO',0,.012,0,.53,.77,.10,oro,.06)+[box('CObx',-.30,.30,.02,.05,-.42,.42,mat('vetro',.45,.1))]
if __name__=='__main__':
    os.makedirs('fr_b',exist_ok=True); cur=None
    T=[float(x) for x in sys.argv[2:]] if sys.argv[1]=='s' else [i/FP for i in range(int(24.4*FP))]
    for t in T:
        p=HERE+f'fr_b/{int(round(t*FP)):04d}.png'
        if sys.argv[1]!='s' and os.path.exists(p): continue
        t0,f,a,_=[x for x in TAGLI if x[0]<=t+1e-6][-1]
        if f is None: continue
        if (a,t0 if a=='salone' else 1)!=cur: prepara(a); cur=(a,t0 if a=='salone' else 1)
        f(t-t0); scatta(p)
