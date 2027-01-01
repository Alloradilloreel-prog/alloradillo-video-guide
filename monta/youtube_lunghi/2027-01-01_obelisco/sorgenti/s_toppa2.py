from s_toppa import *
from s_palla import palla_
def rampa_moto(u=0,cam='a'):
    """l'obelisco cammina sulla rampa verso la base nuova (verso -y)"""
    nuovo(); luce(); terra(); rampa(y0=-12,y1=30); y=4.5-3.0*u; obelisco(0,y,ZB+.55+.28,90,vest=1); z=ZB
    for i in range(9): o=cil(0,0,0,.14,2.1,legno(LEG2)); o.rotation_euler=(0,math.pi/2,0); o.location=(0,1.2+i*1.35-1.5*u,z+.14)
    box(0,39,0,70,19,ZB,mat(TERRA,.95,tess=14),.1); base(0,-14.2,0,h=ZB); basilica(-17,44,0); case_intorno(50,9,-8)
    for q in(-1,1): corda((q*.5,y,ZB+.95),(q*.62,y-8.6,ZB+.82),.06,.05)
    for q in(-1,1):
        for i in range(4): yy=y-2.6-i*1.5; p=operaio(q*1.05,yy,6*q+4*math.sin(u*40+i),i*3+(q>0),z=ZB-.09+.03*abs(math.sin(u*38+i*1.7)),braccia=((-.16,.34,.86),(.2,-.4,.9)) if q<0 else ((-.2,-.4,.9),(.16,.34,.86)),testa=(6,0))
    fontana(6.6,-7.5,0,-62,braccia=((-.34,-.05,.5),(.5,-.3,1.25)),testa=(-14,0)); guardia(7.6,-3.6,0,-70)
def trionfo2(u=0):
    cantiere('sera',argani=0); r=R_(3)
    for i in range(26):
        row=i//9; x=-4.6+(i%9)*1.12+r.uniform(-.08,.08); y=-8.9-row*.95
        if row==1 and abs(x)<.5: continue
        su=row==2 and abs(x)<1.3
        p=operaio(x,y,r.uniform(-16,16),i*3+1,nocap=1,bocca='o',braccia=((-.42,-.05,1.5),(.42,-.05,1.5))); p.location.z=.07*abs(math.sin(u+i*1.3))
    dz=.07*abs(math.sin(u))
    for q in(-1,1): operaio(q*.5,-9.95,-q*25,5+q,nocap=1,z=dz,bocca='o',braccia=((-.1,-.1,1.72),(.34,-.02,1.6)) if q<0 else ((-.34,-.02,1.6),(.1,-.1,1.72)))
    fontana(0,-9.75,1.02+dz,0,braccia=((-.5,-.05,1.35),(.5,-.05,1.35)),bocca='s'); trombettiere(-3.1,-12.0,0,-24,.7+.2*math.sin(u)); trombettiere(3.3,-12.0,0,28,.7-.2*math.sin(u))
    for x in(-1.7,1.8): p=operaio(x,-12.2,10*(-1 if x>0 else 1),int(x*3)+9,nocap=0,braccia=((-.3,-.42,.85+.14*math.sin(u*2)),(.3,-.42,.85-.14*math.sin(u*2)))); o=cil(0,0,0,.26,.34,mat('#a8231a',.5),par=p); o.location=(0,-.5,.58); cil(0,-.5,.74,.25,.02,mat('#f2e6c8',.7),par=p); toro(0,-.5,.74,.26,.025,LEG2,None,p); toro(0,-.5,.42,.26,.025,LEG2,None,p)
if __name__=='__main__':
    trionfo2(1.); scatti([('trionfo_b',(.3,-14.2,2.5),(0,-9.8,2.1),48,2.8)])
    # Castel Sant'Angelo con i cannoni
    nuovo(); luce('sera'); terra('#b9a070'); m=mat('#d2b48a',.9,tess=22); b=mat('#efe2c6',.8); box(0,0,0,11,11,2.2,m,.06); [cil(x,y,0,1.25,2.9,m) for x in(-5.4,5.4) for y in(-5.4,5.4)]; cil(0,0,2.2,4.2,4.3,m,v=72,bev=.04); cil(0,0,6.4,4.45,.35,b,v=72)
    for i in range(30): a=i*math.pi/15; o=box(4.25*math.cos(a),4.25*math.sin(a),6.75,.5,.5,.55,m,.03,(0,0,math.degrees(a)))
    box(0,0,6.5,3.4,3.4,2.3,m,.05); box(0,0,8.8,3.7,3.7,.3,b,.04); box(0,0,9.1,1.,1.,.7,b,.03); g=vuoto(0,0,9.8,0,.9); omino(0,0,9.8,0,.95,vest='#8a7a4a',vest2='#8a7a4a',cap='lunghi',capk='#8a7a4a'); [estruso([(0,0),(q*.9,.5),(q*.7,-.3)],.05,'#8a7a4a',0,.2,10.7) for q in(-1,1)]
    for x in(-2.4,-.8,.8,2.4): y=-math.sqrt(4.3**2-x*x)+.35; o=cil(0,0,0,.17,1.3,mat('#4a4436',.4,metal=.8),.13); o.rotation_euler=(math.radians(82),0,math.radians(x*9)); o.location=(x,y-.35,7.15)
    case_intorno(20,8,-20); box(0,-16,-.15,80,9,.2,mat('#4f8a96',.15,coat=.6),0)
    scatti([('castel',(6.5,-19,4.2),(0,0,5.6),33,8)])
    # la base nuova, vuota
    nuovo(); luce('sera'); terra(); base(h=ZB); basilica(-13,22); case_intorno(32,9,-8); [trave((4.5+.3*(i%4),-3.5+.1*i,.12+.25*(i//4)),(9.5+.3*(i%4),-2.2+.1*i,.12+.25*(i//4)),.24) for i in range(12)]; fontana(-2.6,-3.0,0,-150,braccia=((-.34,-.05,.5),(.1,-.44,1.02)),testa=(-16,0)); operaio(2.3,-2.6,150,3,testa=(-14,0))
    scatti([('base_v',(-.6,-13,2.0),(.2,0,2.5),36,4)])
    # palla con i colpi
    import s_palla
    nuovo(); sala('#4a5a58'); tavolo(0,0,3.6,1.9,.9); R0=R_(5)
    g=vuoto(0,0,.96); o=mat('#b98a2e',.3,metal=1,rum=8); sfera(0,0,.55,.55,o,par=g); toro(0,0,.55,.55,.014,mat('#8a6420',.35,metal=1),None,g); cil(0,0,1.06,.07,.12,o,par=g); tornito([(.07,0),(.05,.2),(.01,.62),(0,.63)],0,0,1.16,o,g); cil(0,0,-.03,.3,.06,mat('#3a2418',.5),par=g)
    for a_,b_,d in((-24,14,.04),(10,-16,.032),(30,18,.046),(-4,24,.026),(-34,-10,.03),(18,2,.022)):
        a,b=math.radians(a_),math.radians(b_); v=Vector((math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b))); e=v.to_track_quat('Z','Y').to_euler()
        for k in range(4): c=sfera(0,0,0,d*R0.uniform(.55,.95),mat('#140d06',1),(1,R0.uniform(.7,1.2),.25),g); c.location=Vector((0,0,.55))+v*.5465+Vector((R0.uniform(-.5,.5)*d,0,R0.uniform(-.5,.5)*d)); c.rotation_euler=e
    fontana(-1.05,1.0,rot=28,testa=(4,-8),braccia=((-.3,-.3,.95),(.5,-.45,1.1))); cardinale(1.15,1.05,rot=-28,i=1,bocca='o'); operaio(.15,1.55,0,7,bocca='o')
    scatti([('palla_a',(.3,-4.2,1.9),(0,.2,1.45),42,3),('palla_b',(.1,-2.2,1.75),(0,0,1.5),60,2.6)])
    # altre facce
    cantiere('sera',argani=8); folla(-4,4,-9.6,-8,22,seme=21,rot=0,bocca='n'); scatti([('zitti2',(.4,-13.2,1.6),(.1,-9,1.05),42,3)])
    cantiere(argani=8); folla(-4,4,-9.8,-8,20,seme=33,rot=-25,bocca='n'); guardia(-1.0,-10.6,rot=-28); scatti([('zitti3',(-2.2,-14.0,1.5),(-.2,-9.5,1.1),44,3)])
