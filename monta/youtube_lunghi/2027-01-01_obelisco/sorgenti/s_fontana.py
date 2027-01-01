from roma import *
def sala(k='#7a3b32',w=9,d=7,h=5.5):
    stanza(k,'#8a5a34',w=w,d=d,h=h); cielo('#5a4a44',.55); m=mat('#efe2c6',.7)
    for x in(-w*.36,w*.36): box(x,d/2-.1,0,.5,.3,h-.5,m,.04); box(x,d/2-.12,h-.5,.8,.4,.3,m,.05)
    o=box(0,d/2-.02,1.7,1.5,.1,2.3,mat('#bcd6ea',.3,em=1.6),.02); box(0,d/2-.08,2.8,1.5,.06,.07,m,.01); box(0,d/2-.08,1.7,.07,.06,2.3,m,.01); box(0,d/2-.12,1.55,1.9,.3,.16,m,.03)
    area(-3,-3,4.6,(0,0,.9),2.2,330,'#ffd9a0'); area(3.5,-2,3.5,(0,1,1),2,120,'#a8c4e8'); punto(0,1.8,3.9,60,'#ffc98a',.3)
def trono(x,y,rot=0):
    g=vuoto(x,y,0,rot); m=mat('#a81f1a',.7,rum=40); o=mat('#d2a93e',.25,metal=.9); box(0,0,0,1.3,1.2,.3,mat('#8c2f2a',.8),.03,None,g); box(0,.42,.3,.95,.16,2.0,m,.06,None,g); box(0,.44,2.2,1.05,.18,.16,o,.05,None,g); [sfera(q*.47,.42,2.45,.11,o,par=g) for q in(-1,1)]; [box(q*.5,.05,.3,.14,.8,.75,o,.04,None,g) for q in(-1,1)]; return g
def modellino(x,y,z,incl=0,s=.115,z0=.6):
    """il castello giocattolo con l'obelisco di piombo; incl 0..88"""
    g=vuoto(x,y,z,0,s); box(0,0,-.5,11,15,.5,legno('#c9a05a',.5),.1,None,g)
    N=set(bpy.context.scene.objects); castello(0,0,0,camp=1,prop=1); a=math.radians(incl)
    p=obelisco(0,-4.2*math.sin(a),z0+.4,incl,k='#8b9097'); m=mat('#8d939b',.32,metal=.75)
    for o in p.children: o.data.materials.clear(); o.data.materials.append(m)
    ty=6.2*math.sin(a)-4.2*math.sin(a); tz=z0+.4+6.2*math.cos(a)
    for xx in(-.8,.8): corda((xx,-.5,11.9),(xx*.5,ty,tz),0,.08); 
    for q in(-1,1): corda((q*.9,-1.4,11.7),(q*4.6,-6.4,.3),0,.08)
    for o in [o for o in bpy.context.scene.objects if o not in N and not o.parent]: o.parent=g
    return g
def commissione(incl=0,ma=0.):
    nuovo(); sala(); tavolo(0,0,4.4,2.2,.9,'#7a4a2a'); modellino(0,-.05,.97,incl)
    fontana(-1.75,-.2,rot=60,braccia=((-.1,-.52,1.0+ma),(.3,-.5,1.05-ma)),bocca='s'); cardinale(1.9,.5,rot=-65,i=1,testa=(4,0)); cardinale(1.2,1.75,rot=-25,i=2,bocca='o'); papa(0,1.95,rot=0,testa=(8,0)); cardinale(-1.3,1.8,rot=30,i=3,bocca='o')
def michel(x,y,rot=0,**k): p=omino(x,y,0,rot,vest='#3a3a42',vest2='#2c2c34',capk='#9a948a',cap='nonno',**k); barba(p,'#a8a298',.3); berretto(p,'#2a2a30'); return p
if __name__=='__main__':
    commissione(0); scatti([('mod_a',(.6,-5.2,2.2),(0,0,1.35),40,3.2),('mod_b',(-.7,-2.7,1.75),(.05,0,1.5),46,2.2),('font_v',(-.2,-2.3,1.55),(-1.75,-.2,1.25),52,2.4),('comm_v',(-.3,-1.9,1.75),(.3,1.9,1.35),40,2.6)])
    # michelangelo
    nuovo(); sala('#4a5a58'); trono(1.5,1.2,-28); papa(1.35,.75,.3,-30,braccia=((-.55,-.3,1.0),(.34,-.1,.6)),bocca='o'); michel(-1.1,-.1,52,bocca='t',braccia=((-.5,-.2,1.05),(.42,-.32,1.1)))
    m=mat('#f4f0e8',.55,tess=12); box(-2.7,1.5,0,1.5,1.3,.5,legno(LEG2),.03); box(-2.7,1.5,.5,1.15,1.,1.1,m,.12); piram(-2.7,1.5,1.55,1.0,.8,.5,m,bev=.1); sfera(-2.7,1.5,2.1,.3,m,(1.2,.9,1))
    r=R_(3); [box(-2.7+r.uniform(-1,1),.6+r.uniform(-.3,.3),0,.12,.1,.08,m,.02,(0,0,r.uniform(0,90))) for _ in range(18)]
    scatti([('mich_a',(.2,-5.6,1.7),(.1,.3,1.35),40,3.2),('mich_b',(.1,-2.6,1.45),(-1.05,0,1.25),54,2.4)])
    # gara: la fila degli inventori
    nuovo(); sala('#5b6b4a',w=14,d=8); trono(4.3,1.9,-20); papa(4.2,1.5,.3,-35,bocca='t'); r=R_(7)
    for i in range(16):
        x,y=2.2-i*.82,-.2-(i%2)*.35+.02*i; p=operaio(x,y,78+r.uniform(-10,10),i*3+2,nocap=1,braccia=((-.16,-.42,.8),(.2,-.42,.85))); berretto(p,STOF[(i*3)%10],i%3==0) if i%2 else None
        if i%3!=1: q=vuoto(0,-.44,.95); q.parent=p; o=cil(0,0,0,.07,.85,mat('#eeddb4',.9),par=q,rot=(0,90,0)); o.location=(0,0,0)
        else: g=vuoto(0,-.5,1.0,0,.06); g.parent=p; K=set(bpy.context.scene.objects); obelisco(0,0,0,20 if i%2 else 0,k='#8b9097'); [trave((a,-1.5,0),(0,0,9),.5) for a in(-4,4)]; [setattr(o,'parent',g) for o in bpy.context.scene.objects if o not in K and not o.parent]
    for i in range(26): o=cil(0,0,0,.08,1.0,mat('#eeddb4' if i%3 else '#e2c890',.9)); o.location=(4.9+r.uniform(-.6,.6),-.4+r.uniform(-.5,.5),.1+.13*(i//7)); o.rotation_euler=(0,math.pi/2,r.uniform(0,3))
    scatti([('gara',(1.6,-6.8,2.5),(.2,.2,1.1),34,4),('gara_b',(5.2,-3.1,1.7),(-1.0,-.3,1.0),40,3)])
    # il papa affida i lavori
    nuovo(); sala(); trono(1.3,1.2,-25); papa(1.1,.7,.3,-40,braccia=((-.62,-.42,1.0),(.34,-.1,.6)),bocca='s'); fontana(-.75,-.1,rot=55,braccia=((-.3,-.05,.5),(.1,-.62,1.12)),testa=(10,0)); pergamena(.14,.28,1.0,.6,.5,(-10,0,-35)); cil(.16,.24,1.0,.08,.05,mat('#a8231a',.4),rot=(80,0,-35))
    guardia(3.0,1.5,rot=-20); guardia(-2.6,1.9,rot=12)
    scatti([('affida',(-.6,-5.0,1.7),(.3,.4,1.35),42,3),('fontana_solo',(.6,-2.4,1.35),(-.72,-.1,1.25),58,2.4)])
    # misura
    nuovo(); luce(); terra(); obelisco(0,0,1.0); base(h=1.0); basilica(-11,9,-12); rotonda(5.8,5,-15); case_intorno(24,8,-6)
    for q in(-.32,.32): trave((1.25+q,-2.2,0),(.5+q,-.85,4.9),.1,legno(LEG2))
    for i in range(13): t=i/13+.05; trave((1.25-.34-.75*t,-2.2+1.35*t,4.9*t),(1.25+.34-.75*t,-2.2+1.35*t,4.9*t),.07)
    fontana(.72,-1.35,2.95,rot=165,braccia=((-.35,-.4,1.1),(.38,-.35,1.3))); corda((.45,-.75,8.5),(.45,-.95,1.3),0,.03,k='#c9302a'); [box(.45,-.97+.022*j,1.6+j*.8,.16,.05,.05,'#c9302a',0) for j in range(9)]
    operaio(-1.6,-2.6,200,4,testa=(-16,0)); operaio(2.6,-2.9,150,7,testa=(-14,0))
    scatti([('misura',(4.2,-9.8,2.6),(.2,0,3.7),32,5),('misura_b',(3.4,-5.0,4.6),(.5,-1,4.1),44,3)])
    # bilancia
    nuovo(); sala('#4a5a58'); tavolo(0,0,3.2,1.6,.9); o=mat('#c9a24a',.2,metal=1); cil(0,0,.96,.3,.08,o); cil(0,0,1.,.04,1.25,o); b=vuoto(0,0,2.2); b.rotation_euler=(0,math.radians(7),0); box(0,0,-.03,1.9,.06,.07,o,.02,None,b)
    for q in(-1,1):
        zz=-.95-0*q; x=q*.92; z=2.2-.12*q*.92
        for a in range(3): corda((x,0,z),(x+.34*math.cos(a*2.1),.34*math.sin(a*2.1),z-.85),0,.01)
        tornito([(0,0),(.3,.02),(.38,.08),(.36,.08),(0,.03)],x,0,z-.92,o)
    box(.92,0,1.22,.36,.36,.36,mat(GR,.5,tess=14,coat=.3),.02); [cil(-.92+a,b_,1.42,.1-.02*i,.22-.04*i,o,bev=.015) for i,(a,b_) in enumerate(((-.12,0),(.1,.05),(.02,-.16)))]
    fontana(0,1.1,rot=0,testa=(4,-14),braccia=((-.4,-.25,.95),(.45,-.25,.95))); pergamena(-.1,-.45,.67,.8,.5,(90,0,8))
    scatti([('bilancia',(.5,-3.5,1.9),(.1,.2,1.55),46,3)])
