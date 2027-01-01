from roma import *
POS=[(q*(6.6+1.3*(i%2)),-6.4+i*4.7) for q in(-1,1) for i in range(4)]
def appeso(z0,zt=11.7,n=4,top=7.6):
    for xx in(-.95,-.35,.35,.95)[:n]:
        for s in(-1,1): corda((xx,s*1.5,zt),(xx*.62,s*.72,z0+top),0,.04)
def cantiere(ora='giorno',z0=1.0,giro=0,passo=0,vest=1,rotto=-1,c_ang=0,tromba=0,foll=1,citta=1,palla=0,argani=8,cas=1,nuovo_=1):
    if nuovo_: nuovo(); luce(ora); terra()
    if cas: castello(camp=1,c_ang=c_ang); appeso(z0)
    obelisco(0,0,z0,vest=vest,rotto=rotto,palla=palla); base(h=1.0)
    for i,(x,y) in enumerate(POS[:argani]): q=1 if x>0 else -1; argano(x,y,ang=i*31+giro,i=i,passo=passo,corda_a=(q*1.9,(-1.4 if y<2 else 1.4),.7),num=[7,3,12,21,15,4,30,18][i])
    if citta: basilica(-15,18); rotonda(11,13,-20,varco=1); case_intorno(24,8,-6)
def pubblico(n=46):
    folla(-11,11,-14.5,-11.2,n,guarda=(0,0)); transenna(-12,12,-10.3); [guardia(x,-9.7,rot=180) for x in(-6.5,-2.2,2.2,6.5)]
def trombettiere(x,y,z=0,rot=0,su=1.,s=1.,i=1):
    p=omino(x,y,z,rot,s,vest='#a8231a',vest2='#d9a22e',capk='#3a2418',braccia=((-.1,-.48,1.05+.18*su),(.14,-.62,1.1+.3*su)),bocca='o',testa=(-8*su,0)); berretto(p,'#a8231a',1); m=mat('#d2a93e',.18,metal=1)
    a=Vector((0,-.3,1.24)); d=Vector((0,-1,.12+.5*su)).normalized(); b=a+d*1.15; tubo([tuple(a),tuple((a+b)/2),tuple(b)],.03,m,p); o=tornito([(.03,0),(.045,.12),(.09,.24),(.2,.34),(.19,.35)],*b,m,p); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); q=a+d*.55; o=box(0,0,0,.02,.5,.55,mat('#c9302a',.8),.01,None,p); o.location=q+Vector((0,0,-.33)); return p
def bandit(x,y,z=0,rot=0):
    p=omino(x,y,z,rot,vest='#2f4d6b',vest2='#a8432e',capk='#5a3218',baffi=1,bocca='o',braccia=((-.34,-.42,.95),(.34,-.42,.95))); berretto(p,'#a8231a',1); pergamena(0,-.5,.56,.6,.38,(-30,0,0),par=p); [box(0,-.515-.0+(j*.0),.0,.001,.001,.001,'#000000',0,None,p) for j in range(0)]; return p
if __name__=='__main__':
    cantiere(); pubblico(); fontana(-.9,-8.2,rot=170); trombettiere(.8,-8.3,rot=-20)
    scatti([('cant_a',(2.5,-29,7),(0,0,6.3),34,8),('cant_b',(4.4,-9.2,1.3),(0,0,7.4),22,8),('cant_c',(-11.6,-11.6,2.4),(-6.6,-5.5,.8),40,3.2),('cant_d',(9,-16,13),(0,0,4.5),30,8),('cant_e',(-3.5,-3.8,14.6),(0,-1.2,12.9),40,3),('cant_f',(-.2,-10.6,1.6),(.1,-5,4.4),26,4),('cant_g',(0,-6.5,3.2),(0,-13,.9),30,4)])
    cantiere('sera'); pubblico(); fontana(-.9,-8.2,rot=170)
    scatti([('cants_a',(-8,-27,5),(0,0,6.3),33,8),('cants_c',(13,-11,2.6),(5.5,-3,2.4),34,4)])
    # cerchio rotto
    cantiere(rotto=2,foll=0,argani=0,citta=1)
    f=mat(FERRO,.35,metal=.9); l=lato(3.7)+.44; zz=4.7
    for a in(1,2,3): q=vuoto(0,0,0,a*90); box(0,-l/2,zz,l+.04,.07,.17,f,.015,None,q)
    for s in(-1,1): o=box(s*l*.29,-l/2-.10,zz-.05,l*.46,.07,.17,f,.015,(0,s*13,s*-16))
    [sfera(x,-l/2-.3-.1*i,zz-.5-.35*i,.05,f) for i,x in enumerate((.1,-.2,.25))]
    scatti([('cerchio',(1.3,-5.6,4.3),(0,0,4.75),48,3.2)])
    # sollevato
    cantiere(z0=1.62,argani=0,citta=1); box(0,-.1,1.02,1.7,2.9,.16,legno(),.03); [cil(0,0,0,.11,1.5,legno(LEG2),rot=(0,90,0)) .__setattr__('location',(0,y,1.3)) for y in(-.95,-.3,.35,1.)]
    o=operaio(-2.1,-2.6,150,3,braccia=((-.3,-.3,.9),(.3,-.45,1.1))); fontana(1.95,-2.7,rot=-150); trave((1.0,-1.1,1.0),(1.0,-1.1,2.1),.07,mat('#f2e2b0',.6)); [box(1.0,-1.145,1.0+j*.1,.07,.01,.012,'#3a2418',0) for j in range(11)]
    scatti([('sollev',(2.6,-6.8,1.9),(.1,0,1.75),44,3.2),('sollev_b',(.6,-4.2,1.55),(0,0,1.5),50,2.8)])
    # alba e messa
    cantiere('alba',argani=4); box(0,-7.2,0,2.4,1.1,1.,mat('#f2efe6',.8),.03); box(0,-7.0,1.0,.1,.06,.9,mat('#d2a93e',.2,metal=1),.01); box(0,-7.0,1.5,.42,.06,.1,mat('#d2a93e',.2,metal=1),.01)
    for q in(-.9,-.55,.55,.9): cil(q,-7.3,1.,.04,.35,'#f4efe2'); sfera(q,-7.3,1.42,.045,mat('#ffcf7a',.5,em=18),(1,1,1.6)); punto(q,-7.5,1.5,26,'#ffb45a',.08)
    p=omino(0,-8.1,0,0,vest='#f4efe2',vest2='#f4efe2',gonna=1,cap='nonno',capk='#b8b0a4',braccia=((-.42,-.3,1.05),(.42,-.3,1.05))); r=R_(3)
    for j in range(4):
        for i in range(9): operaio(-3.2+i*.8+(j%2)*.3,-10.-j*.85,180+r.uniform(-8,8),i*3+j,nocap=1,braccia=((-.08,-.33,.85),(.08,-.33,.85)),testa=(10,0))
    [punto(x,-10.5,3,60,'#ffb070',.3) for x in(-3,3)]
    scatti([('messa',(3.4,-15.6,2.5),(0,-5.5,2.2),32,4.5),('messa_b',(-2.2,-6.4,1.5),(.6,-10.2,1.0),38,2.8)])
    # pranzo
    cantiere(argani=8); r=R_(8)
    for i in range(6): operaio(-3+i*1.15,-9.2+.3*(i%2),r.uniform(-25,25),i*2+1,nocap=0,braccia=((-.3,-.1,.5),(.16,-.36,1.12)),bocca='o' if i%2 else 's'); sfera(-3+i*1.15+.14,-9.2+.3*(i%2)-.42,1.16,.1,mat('#c98a4a',.8,rum=20),(1.2,.8,.8))
    for x in(-2.4,.4,2.4): tornito([(0,0),(.3,0),(.4,.3),(.37,.3),(.28,.05)],x,-10.1,0,mat('#b98448',.9,rum=60)); [sfera(x+math.cos(a)*.17,-10.1+math.sin(a)*.17,.3,.13,mat('#c98a4a',.8,rum=20),(1.3,.9,.8)) for a in range(0,6,2)]
    cavallo(4.3,-9.2,40,s=.95); tornito([(0,0),(.35,0),(.42,.4),(.38,.4),(.3,.05)],3.5,-10.1,0,legno(LEG2)); sfera(3.5,-10.1,.33,.34,mat('#d9b85a',.95,rum=60),(1,1,.5))
    scatti([('pranzo',(-.3,-14.6,1.9),(.5,-8,1.35),36,3.2)])
