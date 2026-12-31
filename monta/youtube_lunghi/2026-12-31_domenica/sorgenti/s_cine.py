from s_casa import *
def sala(verso):
    cielo('#1a1420',.12); box(0,0,-.1,12,18,.1,mat('#4a1f1c',.95,rum=30),0); ro=mat('#7a2320',.9,rum=30)
    for q in(-1,1): box(q*5.2,0,0,.1,18,6,mat('#5a2622',.9),0); [box(q*5.1,-7+i*2.6,.3,.1,.5,5,mat('#8a5a34',.5,legno=1),.02) for i in range(7)]
    box(0,8.4,0,11,.1,6,mat('#2a1210',.9),0); s=mat('#dfe6f2',.6,em=2.6); box(0,8.25,1.4,6.6,.05,3.7,s,.02)
    for q in(-1,1):
        for i in range(9): cil(q*(3.55+i*.2),8.15-.05*(i%2),.6,.12,5.0,mat('#a82a24',.7))
    box(0,7.8,0,11,.9,.7,mat('#5a3420',.5,legno=1),.03); box(0,-8.4,0,11,.1,6,mat('#2a1210',.9),0); box(0,-8.3,4.2,.7,.1,.4,mat('#ffe6b0',.4,em=8),.02)
    area(0,7.6,3.2,(0,0,1),4,520,'#cfdcf4')
    r=random.Random(5); n=0
    V=['#4a5a6a','#7a3a2e','#5a6a4a','#8a6a3a','#6a4a6a','#3f6a66','#7a5a4a']; CK=['#2a1a12','#5a3218','#8a8078','#b5702e','#1d1614']
    for j in range(5):
        for i in range(-4,5):
            x=i*.98+(.49 if j%2 else 0); y=-4.2+j*1.75; box(x,y-.28,.35,.8,.16,.95,ro,.08); box(x,y,.35,.8,.5,.16,ro,.06)
            if j==1 and i in(0,1): continue
            if r.random()<.74: omino(x,y,.42,180+r.uniform(-12,12),s=.86,vest=r.choice(V),vest2='#2a2a32',cap=r.choice(['corti','caschetto','corti','nonno','chignon']),capk=r.choice(CK),bimbo=0,occhi=1 if verso else 0,bocca=r.choice('sno'))
    a=P('paolo',.49,-2.45,.72,180,s=1.05,bocca='o',testa=(8,0)); b=omino(1.47,-2.45,.42,176,s=.9,vest='#6a5a3a',vest2='#3a3430',baffi=1,capk='#2a1a12',cappello='coppola',braccia=((-.33,-.3,.75),(.22,-.46,1.12))); sigaretta(.18,-.5,1.16,(60,0,20),1.5,b)
nuovo(); sala(0); scatti([('cine_a',(-.2,-7.7,3.0),(0,6,2.3),32,6)])
nuovo(); sala(1); spot(0,-8,4.4,(0,8,3),500,30,'#dfe8ff',.05); scatti([('cine_b',(.35,1.6,2.35),(.55,-3,1.55),34,4),('cine_c',(1.25,-.3,1.6),(.75,-2.45,1.5),42,2.4)])
# classe
nuovo(); cielo('#e8eef0',.5); stanza('#d8cba0',w=8,d=7,k2='#8a5a34',zocc='#6b7a5a'); box(0,3.4,1.3,3.9,.1,1.9,mat('#6b3d22',.5,legno=1),.02); quadro_tex('tx/lavagna.png',0,3.33,2.25,3.6,1.7,(90,0,0)); tavolo(-1.5,2.0,1.5,.7,.95,'#6b3d22'); m=omino(-.35,2.0,.12,8,vest='#5a4a5a',vest2='#3a3440',cap='nonno',capk='#6a5a4a',cravatta='#2f5a4a',baffi=1,braccia=((-.34,-.05,.5),(.38,-.34,1.18))); sigaretta(.35,-.4,1.2,(50,0,20),1.6,m); box(-.35,2.0,0,2.2,1.4,.12,mat('#7a5230',.5,legno=1),.02)
for j in range(3):
    for i in range(-2,2):
        x=i*1.5+.75; y=.3-j*1.35; tavolo(x,y+.42,1.0,.5,.62,'#a8743e'); r=random.Random(i*7+j); omino(x,y-.12,.28,180,bimbo=1,vest='#22304a',vest2='#22304a',capk=r.choice(['#2a1a12','#8a5226','#d2a24a','#5a3218']),cap=r.choice(['corti','caschetto','corti']),occhi=0,braccia=((-.42,-.3,.75),(.42,-.3,.75)))
for i in range(3): box(3.98,-2+i*2.1,1.5,.05,1.2,1.7,mat('#eaf4ff',.4,em=2.2),.01); area(3.8,-2+i*2.1,2.4,(0,i-1,.6),1.4,80,'#eaf2ff')
area(-1,-4,3.6,(0,2,1),3,110,'#fff0d8'); scatti([('classe',(1.0,-4.3,2.0),(-.25,1.9,1.3),36,3.2)])
# posacenere al bar
nuovo(); cielo('#ffe9cc',.3); box(0,0,-.1,8,5,.1,mat('#d8cfc0',.12,coat=1),0); box(0,3.2,-1,9,.1,6,mat('#4a5f52',.9),0); ve=mat('#c9803a',.05,coat=1); cil(0,0,0,.6,.2,ve,.72,.05); cil(0,0,.12,.52,.09,mat('#8a4a1e',.2,coat=1)); r=random.Random(2)
for i in range(6): a=i*1.05; p=vuoto(.28*math.cos(a),.28*math.sin(a),.24); p.rotation_euler=(math.radians(80),r.uniform(-.4,.4),a); cil(0,0,-.1,.035,.2,mat('#d9a05a' if i%2 else '#f0ece0',.8),par=p)
p=vuoto(.3,-.5,.24); p.rotation_euler=(math.radians(78),0,math.radians(-28)); p.scale=(3.2,3.2,3.2); sigaretta(0,0,0,par=p); cil(-1.3,.5,0,.45,.03,mat('#f4f0e6',.15,coat=1),.5,.01); cil(-1.3,.5,.03,.2,.32,mat('#f4f0e6',.15,coat=1),.28,.02); cil(-1.3,.5,.32,.25,.01,mat('#3a1f12',.1,coat=1)); spot(-2.5,-2.5,4,(0,0,0),420,40,'#ffe2b8',.4); area(3,-3,2.5,(0,0,0),2,70,'#ffd0a0'); scatti([('cenere',(-.3,-2.9,1.6),(-.1,0,.25),46,2.6)])
