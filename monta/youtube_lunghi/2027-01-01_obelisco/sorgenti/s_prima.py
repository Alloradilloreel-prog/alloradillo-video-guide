from roma import *
def prato(): box(0,0,-.2,90,90,.2,mat('#a8a05a',.95,tess=18),0)
if __name__=='__main__':
    nuovo(); luce(); terra(); obelisco(0,0,1.0,palla=1); base(h=1.0); basilica(-11,9,-12); rotonda(5.8,5,-15); case_intorno(24,8,-6); casa(10.5,1,4.5,5,'#d9a45a',-35,2); casa(-8.5,0,4.,4.2,'#cf8a56',40,3)
    for i,(x,y,a) in enumerate(((-2.2,-3,150),(2.6,-2.2,-140),(3.5,-4,-20),(-4,-4.5,30))): operaio(x,y,a,i*3+1,gonna=i%2)
    cavallo(-3.4,-1.8,80)
    scatti([('prima_a',(3.2,-17,3.6),(0,0,5.3),32,8),('prima_b',(-3.0,-8.5,1.2),(0,0,6.6),22,8),('prima_c',(2.6,-3.6,12.2),(0,0,11.0),42,3)])
    # caduti
    nuovo(); luce('sera'); prato(); r=R_(4)
    def rotto(x,y,rot,l=10):
        g=vuoto(x,y,.45,rot); m=mat(GR,.6,tess=26); a=piram(0,0,0,1.1,.98,3.2,m,g); a.rotation_euler=(math.radians(88),0,0); b=piram(.25,-4.0,-.05,.96,.84,2.6,m,g); b.rotation_euler=(math.radians(92),0,math.radians(7)); c=piram(-.2,-7.4,-.1,.82,.74,1.5,m,g); c.rotation_euler=(math.radians(91),0,math.radians(-9)); d=piram(-.36,-8.9,-.1,.74,.04,.9,m,g); d.rotation_euler=(math.radians(91),0,math.radians(-9))
    rotto(-3.2,3,62); rotto(4.5,8,-50); rotto(-6,13,95)
    for x,y,h in((-7,6,3.4),(-5.4,7,2.1),(7.5,13,4.2),(9.3,13.3,3.),(2,17,5)): cil(x,y,0,.42,h,mat('#dccdae',.85,tess=30),.38); box(x,y,0,1.2,1.2,.25,mat('#dccdae',.85),.04)
    for x,y in((1.6,-.6),(3.4,1.4),(-.6,1.6)): g=vuoto(x,y,0,r.uniform(0,360)); sfera(0,0,.5,.34,mat('#efe6d2',.95,rum=8),(1,1.4,.95),g); sfera(0,-.55,.62,.16,mat('#3a3029',.7),(1,1.3,1),g); [cil(a*.16,b*.25,0,.045,.3,mat('#3a3029',.7),par=g) for a in(-1,1) for b in(-1,1)]
    operaio(2.6,-1.2,20,8); tubo([(3.,-1.4,0),(3.0,-1.4,1.7)],.03,LEG2); obelisco(1.5,24,0,palla=1,s=1.0)
    scatti([('caduti',(2.0,-9.5,2.6),(0,5,1.5),30,5)])
    # automobili: duecento, una accanto all'altra
    nuovo(); luce(); terra('#c9b48a'); obelisco(-5.2,5,0); n=0; K=['#b8452e','#e9dfc8','#3f6f9a','#d9a22e','#7f8f7a','#c9c9c9','#2f4a5a']; r=R_(1)
    def mini(x,y,k):
        g=vuoto(x,y,0,0,.5); m=mat(k,.25,coat=.8); box(0,0,.25,1.5,3.1,.55,m,.16,None,g); box(0,.15,.75,1.3,1.6,.55,mat('#26343a',.1,coat=1),.2,None,g); box(0,.15,1.2,1.2,1.3,.12,m,.06,None,g)
        for a in(-.7,.7):
            for b in(-.95,.95): o=cil(0,0,0,.28,.2,mat('#1b1b1d',.7),par=g,rot=(0,90,0)); o.location=(a,b,.28)
    for j in range(13):
        for i in range(16): mini(-1.9+i*1.0,-3.2+j*1.95,K[r.randrange(7)]); n+=1
    scatti([('auto200',(-2.5,-17,9.0),(1.2,4,3.4),32,9)])
