from s_cantiere import *
def studio(k='#e6c58e'): nuovo(); cielo('#ffe9c8',.7); box(0,0,-.2,60,60,.2,mat(k,.9),0); box(0,16,0,60,.2,30,mat(k,.95),0); spot(-5,-8,11,(0,0,1),2600,40,'#fff0d6',.6); area(6,-5,5,(0,0,1),4,260,'#bcd4ff')
def gira(ang=0,passo=0):
    studio(); argano(-.9,0,rot=0,ang=ang,i=1,passo=passo); z=ang/300; 
    for a in(4.4,6.0): trave((a,0,0),(a,0,5.2),.24)
    trave((4.1,0,5.1),(6.3,0,5.1),.28); puleggia(5.2,-.2,4.65); corda((-.7,-.2,.4),(5.15,-.2,4.8),0,.04); corda((5.3,-.2,4.6),(5.3,-.2,1.9+z),0,.04); box(5.3,-.2,.5+z,1.3,1.1,1.4,mat(GR,.5,tess=20,coat=.25),.04)
def leva(u=0):
    studio('#cfd6c0'); a=math.radians(9-18*u); g=vuoto(0,0,1.35); g.rotation_euler=(0,a,0); [corda((-5.7+i*.95,0,1.35+(5.7-i*.95)*math.sin(a)),(-5.7+i*.95,-.06,max(.75,min(1.5,1.35+(5.7-i*.95)*math.sin(a)))-.25),0,.035) for i in range(3)]; box(-1.9,0,-.13,8.6,.3,.26,legno(LEG,.8),.03,None,g); estruso([(-.8,0),(.8,0),(.16,1.22),(-.16,1.22)],.8,legno(LEG2,1.))
    bx=1.9; zz=1.35-bx*math.sin(a); corda((bx,0,zz),(bx,0,zz-.15),0,.05); hz=max(0,zz-.35-.9+.55); box(bx,0,hz-0.0,1.6,1.3,.02,mat(FERRO,.4,metal=.8),0); box(bx,0,hz-1.25,1.5,1.2,1.25,mat(GR,.5,tess=20,coat=.25),.04) if 0 else box(bx,0,max(0,zz-1.55),1.5,1.2,1.35,mat(GR,.5,tess=20,coat=.25),.04)
    for i in range(3):
        X=-5.7+i*.95; z=1.35-X*math.sin(a)*1.; operaio(X,.25,8-i*8,i*3+1,z=0,braccia=((-.14,-.3,min(1.5,z-.02)),(.14,-.3,min(1.5,z-.02))),bocca='o' if 0<u<1 else 's')
if __name__=='__main__':
    gira(20); scatti([('argano_s',(1.4,-10.2,3.6),(1.6,0,2.0),38,6),('argano_v',(-3.2,-4.4,1.9),(-.8,0,.6),42,3)])
    leva(0); scatti([('leva_a',(-.6,-10.5,2.5),(-1.2,0,1.2),38,6)])
    # pianta: quaranta argani dall'alto
    nuovo(); luce(); terra(); castello(camp=1); obelisco(0,0,1.0,vest=1); base(h=1.0); k=0
    for R,n,o in((8.6,9,.0),(13.2,13,.2),(18,18,.1)):
        for i in range(n):
            an=2*math.pi*(i+.5)/n+o; x,y=R*math.cos(an)*1.25,R*math.sin(an)*.86; argano(x,y,rot=k*17,ang=0,gente=0,cav=0,corda_a=(1.9*(1 if x>0 else -1),1.3*(1 if y>0 else -1),.7)); k+=1
    scatti([('pianta',(0,-15,38),(0,-.6,0),34,16),('pianta_b',(13,-21,15),(1,0,1.5),30,11)])
    # case giu' per fare posto
    nuovo(); luce(); terra(); r=R_(9); casa(-3.4,2,4.6,5.2,'#e2c48c',8,2); casa(3.9,3,4.4,4.6,'#cf8a56',-6,5); case_intorno(13,7,-16)
    box(.3,2.4,0,3.6,2.8,1.9,mat('#d8a05a',.95,tess=30),.06); [box(-1.3+i*.75,1.05,1.9,.7,.25,r.uniform(.2,1.5),mat('#d8a05a',.95,tess=30),.04) for i in range(5)]; box(-.2,1.0,0,.8,.1,1.4,'#2a1a14',.01)
    for i in range(70): a=.25+r.random()*.35; box(r.uniform(-2.,2.6),r.uniform(-.9,.8),r.uniform(0,.5),a,a*.7,a*.55,mat(r.choice(['#d8a05a','#b5573a','#e2c48c','#9a6a44']),.95),.03,(r.uniform(-30,30),r.uniform(-30,30),r.uniform(0,90)))
    for i,(x,y,a) in enumerate(((-1.6,-1.6,160),(1.7,-1.5,-150),(.2,-1.7,180))): p=operaio(x,y,a,i*4+1,braccia=((-.1,-.5,1.35),(.16,-.5,1.45))); trave((.0,-.45,1.1),(.25,-.75,2.25),.07,legno(LEG2),p); o=box(0,0,0,.16,.5,.16,mat(FERRO,.4,metal=.8),.02,None,p); o.location=(.25,-.75,2.25)
    fontana(-3.3,-2.4,rot=25,braccia=((-.34,-.05,.5),(.52,-.25,1.1))); omino(3.0,-2.6,0,-30,vest='#a8432e',gonna=1,cap='chignon',bocca='o',braccia=((-.2,-.25,1.3),(.2,-.25,1.3))); omino(3.75,-2.3,0,-35,vest='#c9983a',bimbo=1,bocca='o')
    scatti([('case_giu',(.3,-8.6,2.7),(.2,.3,1.6),34,4)])
    # dentro la chiesetta
    nuovo(); cielo('#6a5a4c',.5); stanza('#d8c09a','#8f6a4a',w=10,d=7,h=6); m=mat('#efe2c6',.7)
    for x in(-3.6,-1.9,1.9,3.6): cil(x,2.9,0,.24,3.6,m,.2); box(x,2.9,3.6,.6,.6,.2,m,.04)
    box(0,2.7,0,2.4,.9,1.05,m,.04); box(0,2.9,1.05,1.5,.2,1.9,mat('#d2a93e',.3,metal=.8),.05); box(0,2.78,1.2,1.15,.08,1.55,mat('#2f4d7a',.6),.02); omino(0,2.72,1.25,0,.72,vest='#3f6fb0',vest2='#3f6fb0',gonna=1,cap='lunghi',capk='#3f6fb0'); toro(0,2.75,2.28,.24,.02,mat('#ffdf7a',.2,metal=1),(90,0,0))
    for q in(-.95,.95): cil(q,2.5,1.05,.045,.4,'#f4efe2'); sfera(q,2.5,1.52,.045,mat('#ffcf7a',.5,em=18),(1,1,1.6)); punto(q,2.4,1.6,24,'#ffb45a',.08)
    argano(-.6,-.1,ang=-62,i=2,corda_a=(5.2,-1.2,.8)); box(4.95,-1.2,0,.3,2.0,2.4,mat('#cfe4f4',.5,em=5),.05); area(4.5,-1.2,1.6,(-1,0,.6),1.8,420,'#fff0d0'); area(-3,-3,4.8,(0,0,.8),2,260,'#ffd9a0'); r=R_(3)
    [box(4.3+r.uniform(-.5,.4),-1.2+r.uniform(-1.2,1.2),0,.3,.25,.2,mat('#d8c09a',.95),.03,(0,0,r.uniform(0,90))) for _ in range(16)]
    omino(-3.6,1.3,0,35,vest='#2a2a30',vest2='#2a2a30',gonna=1,cap='nonno',bocca='o',braccia=((-.2,-.25,1.35),(.2,-.25,1.35)))
    scatti([('chiesa_arg',(-.2,-6.6,2.5),(.1,.4,1.35),32,4),('prete',(-1.9,-2.2,1.5),(-3.5,1.3,1.15),46,2.6)])
