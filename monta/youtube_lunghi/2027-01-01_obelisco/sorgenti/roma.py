"""Roma 1586 in miniatura: obelisco, castello di travi, argani, folla. Muso/faccia verso -y come in cose.py"""
from cose import *
R_=random.Random
GR='#b87a66'; LEG='#a8703c'; LEG2='#7d4e28'; CORDA='#d9bd86'; FERRO='#3c3f44'; TERRA='#c9a877'; MUR='#dcc7a0'
H=10.; W0=1.15; W1=.78
def legno(k=LEG,l=1.1): return mat(k,.6,legno=l)
def trave(p,q,s=.2,m=None,par=None):
    """trave squadrata da p a q"""
    p,q=Vector(p),Vector(q); d=q-p; L=d.length; o=box(0,0,0,s,s,L,m or legno(),.02,None,par); o.location=(p+q)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def corda(p,q,sag=0,r=.035,par=None,k=CORDA):
    m=[(a+b)/2 for a,b in zip(p,q)]; m[2]-=sag; return tubo([p,tuple(m),q],r,mat(k,.9,rum=40),par)
def piram(x,y,z,a,b,h,m,par=None,bev=.02):
    """tronco di piramide: lato a sotto, b sopra"""
    V=[(-a/2,-a/2,0),(a/2,-a/2,0),(a/2,a/2,0),(-a/2,a/2,0),(-b/2,-b/2,h),(b/2,-b/2,h),(b/2,b/2,h),(-b/2,b/2,h)]; F=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    me=bpy.data.meshes.new('p'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('p',me); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat(m) if isinstance(m,str) else m); o.parent=par
    if bev: b_=o.modifiers.new('b','BEVEL'); b_.width=bev; b_.segments=2
    return o
def lato(z): return W0+(W1-W0)*z/(H-1.)
def obelisco(x=0,y=0,z=0,incl=0,vest=0,palla=0,croce=0,rot=0,s=1.,rotto=-1,k=GR):
    """incl = gradi dalla verticale, verso +y. origine al piede"""
    g=vuoto(x,y,z,rot,s); p=vuoto(0,0,0); p.parent=g; p.rotation_euler=(math.radians(-incl),0,0); m=mat(k,.5,tess=26,coat=.25)
    piram(0,0,0,W0,W1,H-1.,m,p); piram(0,0,H-1.,W1,.04,1.,m,p,0)
    if palla: sfera(0,0,H+.12,.3,mat('#b98a2e',.25,metal=1),par=p); cil(0,0,H+.38,.05,.3,mat('#b98a2e',.25,metal=1),.01,par=p)
    if croce:
        b=mat('#5d5138',.35,metal=.8); [sfera(a*.16,0,H+.0,.2,b,(1,1,.9),p) for a in(-1,0,1)]; sfera(0,0,H+.2,.2,b,par=p); box(0,0,H+.35,.06,.06,.75,b,.01,None,p); box(0,0,H+.75,.42,.06,.06,b,.01,None,p)
    if vest:
        le=[legno('#b98448',1.),legno('#a06c36',1.),legno('#c6935a',1.)]; r=R_(4)
        for a in range(4):
            q=vuoto(0,0,0,a*90); q.parent=p
            for i in range(4):
                xx=(i-1.5)/4; trave((xx*W0*1.02,-W0/2-.07,.15+r.random()*.1),(xx*W1*1.02,-W1/2-.07,H-1.1-r.random()*.1),.24,le[(i+a)%3],q)
        for i,zz in enumerate((.9,2.3,3.7,5.1,6.5,7.9)):
            l=lato(zz)+.44
            if i==rotto: continue
            f=mat(FERRO,.35,metal=.9)
            for a in range(4): q=vuoto(0,0,0,a*90); q.parent=p; box(0,-l/2,zz,l+.04,.07,.17,f,.015,None,q); [sfera(j*l*.33,-l/2-.05,zz+.085,.045,f,par=q) for j in(-1,0,1)]
    return p
def base(x=0,y=0,z=0,h=1.9,scr=0):
    m=mat('#d9cdb6',.7,tess=30); box(x,y,z,2.3,2.3,.3,m,.04); box(x,y,z+.3,1.9,1.9,.22,m,.05); box(x,y,z+.52,1.55,1.55,h-.95,m,.03); box(x,y,z+h-.43,1.85,1.85,.2,m,.05); box(x,y,z+h-.23,1.5,1.5,.14,m,.03)
    b=mat('#8d6a2c',.3,metal=.9); [sfera(x+a*.45,y+c*.45,z+h-.02,.13,b,(1,1,.8)) for a in(-1,1) for c in(-1,1)]
def campana(x,y,z,ang=0,s=1.,par=None):
    p=vuoto(x,y,z,0,s); p.rotation_euler=(0,math.radians(ang),0)
    if par: p.parent=par
    b=mat('#b98a2e',.22,metal=1); tornito([(0,0),(.1,0),(.2,-.06),(.25,-.3),(.3,-.55),(.42,-.72),(.4,-.76),(.3,-.7)],0,0,0,b,p); cil(0,0,0,.05,.14,b,par=p); tubo([(0,0,-.3),(0,0,-.8)],.03,FERRO,p); sfera(0,0,-.82,.08,FERRO,par=p); return p
def castello(x=0,y=0,z=0,h=12.2,camp=0,prop=1,c_ang=0,a=1.75,d=1.25):
    """due torri ai lati (x=±a), aperto lungo y"""
    g=vuoto(x,y,z); m=legno(LEG,1.0); m2=legno(LEG2,1.2); fe=mat(FERRO,.4,metal=.8)
    for q in(-1,1):
        for xx in(a,a+1.25):
            for yy in(-d,d): trave((q*xx,yy,0),(q*xx,yy,h),.3,m,g); [box(q*xx,yy,zz,.34,.34,.07,fe,.01,None,g) for zz in(1.6,3.9,6.2,8.5,10.8)]
        for i in range(6):
            zz=.9+i*2.15
            if zz>h: break
            for yy in(-d,d): trave((q*(a-.15),yy,zz),(q*(a+1.4),yy,zz),.17,m2,g)
            for xx in(a,a+1.25): trave((q*xx,-d-.15,zz),(q*xx,d+.15,zz),.17,m2,g)
            if i<5:
                s_=1 if i%2 else -1; trave((q*(a+1.25),-d*s_,zz),(q*(a+1.25),d*s_,zz+2.1),.13,m2,g)
                trave((q*a,-d,zz),(q*(a+1.25),-d,zz+2.1),.13,m2,g) if i%2 else trave((q*(a+1.25),-d,zz),(q*a,-d,zz+2.1),.13,m2,g); trave((q*a,d,zz),(q*(a+1.25),d,zz+2.1),.13,m2,g)
        if prop:
            for yy in(-d,d): trave((q*(a+4.2),yy*1.5,0),(q*(a+1.3),yy,h*.72),.22,m,g); trave((q*(a+.6),yy*3.6,0),(q*(a+.6),yy,h*.6),.2,m,g)
    for yy in(-d,-d*.35,d*.35,d): trave((-(a+1.5),yy,h+.15),(a+1.5,yy,h+.15),.32,m,g)
    for xx in(-1.1,-.4,.4,1.1): trave((xx,-d-.2,h-.12),(xx,d+.2,h-.12),.2,m2,g)
    for q in(-1,1): trave((q*(a+.6),0,h+.3),(q*.0,0,h+1.5),.2,m,g); 
    trave((0,-d,h+.3),(0,-d,h+1.75),.16,m,g); trave((0,-d-.35,h+1.7),(0,-d+.35,h+1.7),.13,m2,g)
    if camp: campana(0,-d-.28,h+1.6,c_ang,.95,g)
    for xx in(-.95,-.35,.35,.95): puleggia(xx,-d-.25,h-.45,g); puleggia(xx,d+.25,h-.45,g)
    return g
def puleggia(x,y,z,par=None,s=1.):
    p=vuoto(x,y,z,0,s); 
    if par: p.parent=par
    b=mat('#b98a2e',.3,metal=.9); o=cil(0,0,-.05,.2,.1,b,par=p,rot=(90,0,90)); toro(0,0,0,.2,.04,legno(LEG2),(0,90,0),p); box(-.1,0,-.12,.04,.14,.42,mat(FERRO,.4,metal=.8),.01,None,p); box(.1,0,-.12,.04,.14,.42,mat(FERRO,.4,metal=.8),.01,None,p); return p
# ------------------------------------------------------------ persone
STOF=['#a8432e','#3f6a5a','#c9983a','#2f4d6b','#7a5a3c','#6b3a4a','#8a8f5a','#b5793a','#4a5a78','#94503a']
CAP_=['#3a2418','#5a3218','#8a5226','#2a1a12','#a88a5a']
def berretto(p,k='#26303a',piuma=0):
    """berretto del Cinquecento, sull'omino p (testa a z 1.33)"""
    h=vuoto(0,.02,1.5); h.parent=p; h.rotation_euler=(math.radians(-10),math.radians(8),0); m=mat(k,.8,rum=30); cil(0,0,0,.27,.08,m,.28,.02,par=h); sfera(0,0,.12,.35,m,(1,1,.34),h)
    if piuma: [tubo([(.22+j*.012,0,.1),(.40+j*.03,.1,.28+j*.02),(.36+j*.05,.28,.5-j*.05)],.02,'#f2efe6',h) for j in range(4)]
def barba(p,k='#5a3a22',l=.2): z=1.19-l*.9; sfera(0,-.125,z,.17,mat(k,.8,rum=14),(1,.8,l*.9/.17),p); [sfera(q*.185,-.1,1.17,.045,mat(k,.8,rum=14),(1,1,1.7),p) for q in(-1,1)]
def gorgiera(p): toro(0,-.01,1.05,.15,.055,mat('#f4efe2',.7),None,p)
def paglia(p): cil(0,0,1.5,.44,.03,mat('#d9b566',.9,rum=50),par=p); cil(0,0,1.52,.24,.16,mat('#d9b566',.9,rum=50),.2,.03,par=p)
def operaio(x,y,rot=0,i=0,z=0,**k):
    r=R_(i*7+3); d=dict(vest=STOF[i%10],vest2=STOF[(i*3+4)%10],cap=r.choice(['corti','caschetto','corti','nonno']),capk=CAP_[i%5],baffi=i%3==1); nc=k.pop('nocap',0); d.update(k); p=omino(x,y,z,rot,**d)
    if i%4==0 and not nc: paglia(p)
    return p
FON=dict(vest='#22384a',vest2='#1b2a38',capk='#3a2418',cap='corti')
def fontana(x,y,z=0,rot=0,s=1.,**k): p=omino(x,y,z,rot,s,**{**FON,**k}); barba(p,'#4a2c18',.15); gorgiera(p); berretto(p,'#15202b',1); return p
def papa(x,y,z=0,rot=0,s=1.,**k):
    d=dict(vest='#f4efe2',vest2='#f4efe2',gonna=1,cap='corti',capk='#9a8f80'); d.update(k); p=omino(x,y,z,rot,s,**d); barba(p,'#a89c8a',.13); o=mat('#d2a93e',.22,metal=1); w=mat('#f4efe2',.6)
    h=vuoto(0,.02,1.5); h.parent=p; h.rotation_euler=(math.radians(-6),0,0); tornito([(.25,0),(.27,.16),(.25,.34),(.17,.5),(.05,.58),(0,.585)],0,0,0,w,h)
    for zz,r in((.05,.262),(.2,.272),(.35,.245)): toro(0,0,zz,r,.032,o,None,h); [sfera(r*math.cos(a*.785),r*math.sin(a*.785),zz+.06,.03,o,par=h) for a in range(8)]
    sfera(0,0,.62,.05,o,par=h); box(0,0,.66,.03,.03,.14,o,.005,None,h); box(0,0,.72,.1,.03,.03,o,.005,None,h)
    for q in(-1,1): box(q*.1,-.3,.25,.08,.03,.62,mat('#c9302a',.7),.01,(-9,0,0),p)
    tornito([(.262,.62),(.285,.66),(.262,.8),(.225,.95),(.14,1.04)],0,0,0,mat('#b3261e',.6,rum=30),p); tubo([(0,-.24,.98),(0,-.3,.8)],.018,o,p); box(0,-.3,.62,.05,.03,.2,o,.01,None,p); box(0,-.3,.7,.14,.03,.05,o,.01,None,p); return p
def cardinale(x,y,z=0,rot=0,s=1.,i=0,**k): p=omino(x,y,z,rot,s,vest='#b3261e',vest2='#c23a2c',gonna=1,cap='nonno',capk=CAP_[(i+2)%5],**k); cil(0,0,1.5,.46,.04,mat('#b3261e',.7),par=p); cil(0,0,1.52,.25,.13,mat('#b3261e',.7),.22,.03,par=p); gorgiera(p) if i%2 else None; return p
def guardia(x,y,z=0,rot=0,s=1.,alab=1,**k):
    d=dict(vest='#2f4f9a',vest2='#2f4f9a',cap='corti',capk='#5a3218',baffi=1,braccia=((-.34,-.05,.5),(.38,-.18,.85))); d.update(k); p=omino(x,y,z,rot,s,**d); g=mat('#e0a62a',.6); 
    for i in range(6):
        a=i*math.pi/3+.26; tubo([(.29*math.sin(a),-.29*math.cos(a),.05),(.285*math.sin(a),-.285*math.cos(a),.4),(.262*math.sin(a),-.262*math.cos(a),.68),(.222*math.sin(a),-.222*math.cos(a),.92)],.045,g,p)
    gorgiera(p); m=mat('#b9bec4',.2,metal=1); sfera(0,0,1.47,.3,m,(1,1.08,.75),p); cil(0,0,1.45,.4,.03,m,par=p).scale=(.85,1.15,1); o=cil(0,0,0,.2,.04,m,par=p,rot=(0,90,0)); o.location=(0,0,1.66); o.scale=(.7,1.3,1); sfera(.0,.2,1.72,.1,'#b3261e',(1,1.4,1.2),p)
    if alab: tubo([(.4,-.2,0),(.4,-.2,2.35)],.025,LEG2,p); piram(.4,-.2,2.35,.07,.005,.4,m,p,0); estruso([(0,0),(.26,.06),(.3,.3),(0,.24)],.03,m,.42,-.2,2.02,None,.005,p)
    return p
MAR=dict(vest='#e9dcc0',vest2='#2f8a3c',cap='corti',capk='#2a1a12')
def marinaio(x,y,z=0,rot=0,s=1.,**k):
    p=omino(x,y,z,rot,s,**{**MAR,**k}); m=mat('#b3261e',.8,rum=30); sfera(0,.03,1.5,.25,m,(1,1,.7),p); cil(0,.02,1.44,.27,.08,m,par=p); tornito([(.292,.5),(.3,.6),(.285,.7),(.262,.74)],0,0,0,'#6b3a26',p); return p
def argano(x,y,rot=0,ang=0,gente=1,cav=1,i=0,corda_a=None,passo=0,s=1.,num=0):
    """argano: tamburo in piedi, quattro stanghe; gira di ang gradi"""
    g=vuoto(x,y,0,rot,s); m=legno(LEG,1.); m2=legno(LEG2,1.2)
    for q in(-1,1): box(q*.55,0,0,.18,1.9,.2,m,.02,None,g); box(0,q*.6,.16,1.3,.18,.16,m,.02,None,g); trave((q*.55,.75,.2),(q*.55,.2,.6),.13,m2,g); trave((q*.55,-.75,.2),(q*.55,-.2,.6),.13,m2,g)
    box(0,0,.52,1.35,.34,.12,m,.02,None,g); t=vuoto(0,0,0,ang); t.parent=g; cil(0,0,.18,.22,.5,m2,.2,par=t); cil(0,0,.64,.26,.36,m,par=t); [toro(0,0,.26+j*.075,.22,.042,mat(CORDA,.9,rum=40),None,t) for j in range(4)]
    for a in range(2): o=box(0,0,.74,4.3,.13,.13,m,.02,None,t); o.rotation_euler=(0,0,a*math.pi/2)
    L=1.75
    for a in range(4):
        q=vuoto(0,0,0,a*90); q.parent=t
        if a==0 and cav:
            # cavallo attaccato alla stanga: tira in tondo
            c=cavallo(0,0,0,k=['#7a4a2a','#4a2e1e','#a87a4a','#8a8078'][i%4],s=.82,passo=passo,sella='#8c6a3a',crin='#2a1a12'); c.parent=q; c.location=(L+.15,1.45,0); c.rotation_euler=(0,0,math.radians(180)); [corda((L+.15+e*.2,1.75,1.0),(L+.1+e*.15,.05,.8),.03,.025,q) for e in(-1,1)]
        elif gente:
            for e in((L-.05,0),(L-.75,1)):
                o=operaio(0,0,0,i*5+a*2+e[1],braccia=((-.2,-.5,.93),(.2,-.5,.93)),testa=(6,0)); o.parent=q; o.location=(e[0],-.42,.03*abs(math.sin(passo*3+a+e[1]))); o.rotation_euler=(0,0,math.radians(180)); o.scale=(.82,.82,.82)
    if corda_a:
        A=Vector(corda_a); inv=A-Vector((x,y,0)); c_,s__=math.cos(-math.radians(rot)),math.sin(-math.radians(rot)); q=((inv.x*c_-inv.y*s__)/s,(inv.x*s__+inv.y*c_)/s,inv.z/s); corda((0,-.2 if q[1]<0 else .2,.38),q,.12,.035,g)
    if num: box(0,-.97,.3,.5,.05,.42,mat('#f4efe2',.7),.02,None,g); scritta3(str(num),0,-1.01,.5,.34,'#a8231a',par=g)
    return g
def folla(x0,x1,y0,y1,n,seme=1,rot=0,guarda=None,fitto=.62,bocca=None):
    r=R_(seme); k=0
    for j in range(200):
        for i in range(int((x1-x0)/fitto)+1):
            if k>=n: return
            x=x0+i*fitto+r.uniform(-.1,.1)+(fitto/2 if j%2 else 0); y=y0+j*.66+r.uniform(-.1,.1)
            if y>y1: return
            a=rot if guarda is None else math.degrees(math.atan2(guarda[0]-x,-(guarda[1]-y))); i_=r.randrange(999)
            p=omino(x,y,0,a+r.uniform(-12,12),r.uniform(.8,1.),vest=STOF[i_%10],vest2=STOF[(i_//10)%10],gonna=i_%2,cap=['corti','chignon','caschetto','lunghi','nonno'][i_%5],capk=CAP_[i_%5],bocca=bocca or 's',baffi=i_%2==0 and i_%3==0,bimbo=i_%11==0,testa=(-14,r.uniform(-10,10))); k+=1
            if i_%7==2 and i_%11: berretto(p,STOF[(i_//3)%10],i_%2)
def transenna(x0,x1,y,rot=0):
    g=vuoto((x0+x1)/2,y,0,rot); L=x1-x0; n=int(L/1.5)
    for i in range(n+1): box(-L/2+i*L/n,0,0,.12,.12,1.0,legno(LEG2),.02,None,g)
    for z in(.45,.85): box(0,-.05,z,L,.07,.12,legno(LEG),.02,None,g)
# ------------------------------------------------------------ luoghi
def terra(k=TERRA,s=90): box(0,0,-.2,s,s,.2,mat(k,.95,tess=14),0)
def casa(x,y,w,h,k,rot=0,seme=0,tetto='#b5573a',d=3.):
    g=vuoto(x,y,0,rot); r=R_(seme+5); m=mat(k,.9,tess=40); box(0,0,0,w,d,h,m,.03,None,g); estruso([(-w/2-.2,0),(w/2+.2,0),(0,w*.3)],d+.4,mat(tetto,.9,tess=60),0,0,h,None,.03,g)
    n=max(1,int(w/1.3))
    for j in range(int(h/1.7)):
        for i in range(n):
            xx=-w/2+w*(i+.5)/n; zz=.75+j*1.7
            if j==0 and i==n//2: box(xx,-d/2-.01,0,.75,.08,1.5,legno(LEG2),.02,None,g); continue
            box(xx,-d/2-.01,zz,.5,.05,.72,mat('#2a3338',.15,coat=1),.01,None,g); box(xx,-d/2-.05,zz-.08,.7,.14,.08,mat('#e8dcc4',.8),.02,None,g)
            if r.random()<.6: [box(xx+q*.38,-d/2-.05,zz,.26,.05,.74,mat(['#5b6b4a','#6b4a32'][seme%2],.7),.01,None,g) for q in(-1,1)]
    return g
def case_intorno(y=17,n=9,x0=-24,seme=0,dx=5.2):
    K=['#d9a45a','#e2c48c','#cf8a56','#e6cfa2','#c8814a','#d8b077']
    for i in range(n): casa(x0+i*dx,y+(i%3)*1.1,4.9,4.4+((i*5+seme)%4)*1.1,K[(i+seme)%6],0,i+seme)
def basilica(x,y,rot=0,cupola=0,s=1.):
    """la nuova San Pietro in costruzione: tamburo senza cupola, con impalcature"""
    g=vuoto(x,y,0,rot,s); m=mat(MUR,.85,tess=30); b=mat('#efe2c6',.8); box(0,4,0,13,8,7,m,.05,None,g); box(0,4,7,13.5,8.5,.4,b,.06,None,g)
    for i in range(7): box(-5.7+i*1.9,-.12,0,.5,.3,6.9,b,.04,None,g); (box(-4.75+i*1.9,-.03,2.2,.85,.1,1.9,mat('#3a3a3c',.3),.02,None,g) if i<6 else None)
    cil(0,4,7.3,4.,1.,b,par=g,v=64); cil(0,4,8.3,3.4,3.,m,par=g,v=64); [cil(3.55*math.cos(a*math.pi/8),4+3.55*math.sin(a*math.pi/8),8.3,.22,3.,b,par=g) for a in range(16)]; cil(0,4,11.3,3.95,.35,b,par=g,v=64)
    if cupola: sfera(0,4,11.5,3.5,mat('#8fa3ad',.5,tess=20),(1,1,1.15),g); [toro(0,4,11.5,3.5*1.0,.07,b,(90,0,a*22.5),g) for a in range(8)]; cil(0,4,15.3,.7,1.2,b,par=g); sfera(0,4,16.5,.72,mat('#8fa3ad',.5),(1,1,1.1),g); sfera(0,4,17.5,.2,mat('#d2a93e',.2,metal=1),par=g)
    else:
        for a in range(10): an=a*math.pi/5; q=(3.3*math.cos(an),4+3.3*math.sin(an)); trave((q[0],q[1],11.5),(q[0],q[1],13.6),.14,legno(),g); q2=(3.3*math.cos(an+math.pi/5),4+3.3*math.sin(an+math.pi/5)); trave((*q,13.2),(*q2,13.2),.1,legno(LEG2),g); trave((*q,11.7),(*q2,13.2),.09,legno(LEG2),g)
        trave((1.2,4,11.5),(1.2,4,15.4),.2,legno(),g); trave((1.2,4,15.2),(-2.6,4,14.6),.16,legno(),g); corda((-2.5,4,14.6),(-2.5,4,12.6),0,.03,g)
    return g
def rotonda(x,y,rot=0,varco=0):
    g=vuoto(x,y,0,rot); m=mat('#d8b98a',.9,tess=30); cil(0,0,0,2.9,4.2,m,par=g,v=48); cil(0,0,4.2,3.1,.25,mat('#efe2c6',.8),par=g,v=48); cil(0,0,4.4,2.95,1.5,mat('#b5573a',.9,tess=40),.35,par=g,v=48); cil(0,0,5.8,.4,.6,m,par=g); sfera(0,0,6.5,.16,mat('#d2a93e',.2,metal=1),par=g)
    for a in(-40,40): q=vuoto(0,0,0,a); q.parent=g; box(0,-2.9,1.7,.7,.15,1.3,mat('#2a3338',.2,coat=1),.02,None,q)
    if varco: box(0,-2.55,0,2.1,.9,2.3,mat('#1c1410',1),.05,None,g); r=R_(2); [box(r.uniform(-1.9,1.9),-3.3-r.uniform(0,.8),0,r.uniform(.2,.45),r.uniform(.2,.4),r.uniform(.12,.3),mat(r.choice(['#d8b98a','#c9a06a','#b5724a']),.95),.03,(0,0,r.uniform(0,90)),g) for _ in range(26)]
    return g
def luce(ora='giorno'):
    sc=bpy.context.scene
    if ora=='giorno': cielo('#bcd6ea',1.05); sole((50,8,-38),4.4,'#ffe6bd',1.6)
    if ora=='alba': cielo('#46597f',.95); sole((76,0,-60),1.5,'#ffa468',3); 
    if ora=='sera': cielo('#d9c6c0',.8); sole((70,4,-58),3.9,'#ffc592',1.5)
    if ora=='notte': cielo('#141c36',.55); sole((50,0,30),.5,'#9ab4ff',3)
def stuoia(): pass
def pergamena(x,y,z,w,h,rot=(90,0,0),img=None,par=None): return box(x,y,z,w,.02,h,img or mat('#eeddb4',.9,rum=20),.005,rot,par)
