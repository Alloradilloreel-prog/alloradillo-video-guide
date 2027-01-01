from s_nuovo import *
def sfondo(ang=24,x=0,s=1.,z=2.2,cielo_='#4fa3e0'):
    nuovo(); cielo(cielo_,1.0); sole((52,8,-38),4.8,'#ffe2b0',1.6); terra('#d9b277'); p=obelisco(x,0,z,s=s,k='#c8705a'); p.rotation_euler=(0,math.radians(ang),0)
    f=mat(FERRO,.35,metal=.9)
    for zz in(2.0,4.6,7.0):
        l=lato(zz)+.1
        for a in range(4): q=vuoto(0,0,0,a*90); q.parent=p; box(0,-l/2,zz,l+.06,.08,.24,f,.015,None,q)
    a=math.radians(ang)
    for zz in(4.6,7.0):
        for e in(-1,1): X=x+s*zz*math.sin(a); Z=z+s*zz*math.cos(a); corda((X+e*.35,-.5,Z),(x+2.2*s+e*1.1,-.3,z+15),0,.075)
    case_intorno(24,9,-20)
def occhioni(p): [sfera(q*.1,-.255,1.36,.066,mat('#fdfbf5',.2,coat=1),(1,.5,1.15),p) for q in(-1,1)]; [sfera(q*.1+.012,-.288,1.375,.034,mat('#17110d',.15),(1,.5,1.1),p) for q in(-1,1)]
if __name__=='__main__':
    sfondo(24,1.3,.92,2.1); p=marinaio(-2.35,-8.0,z=-1.1,rot=10,s=3.3,bocca='n',occhi=0,braccia=((-.09,-.4,1.2),(.09,-.42,1.16))); occhioni(p); [operaio(x,y,rot=r,i=i,nocap=1,bocca='n') for i,(x,y,r) in enumerate(((1.4,-5.2,-6),(2.9,-5.8,-12),(4.3,-5.0,-15),(5.5,-5.9,-18)))]
    area(-4,-14,5,(-2,-8,2.8),3,420,'#fff0d8'); scatti([('cop1',(.4,-17.5,2.5),(.5,-4,4.4),36,7,None)],40)
    sfondo(0,.55,1.,1.); base(.55,0,h=1.0); p=omino(-1.5,-8.4,0,12,2.1,vest='#e0a82a',vest2='#3f6a5a',capk='#5a3218',bocca='n',occhi=0,braccia=((-.34,-.05,.5),(.1,-.42,1.16))); occhioni(p); [sfera(q*.18,-.18,1.26,.14,mat('#e0705a',.45),(1,.8,1),p) for q in(-1,1)]
    guardia(2.0,-8.0,rot=-55,s=2.1,bocca='t'); area(-4,-14,5,(-1,-8,2.8),3,420,'#fff0d8'); scatti([('cop2',(.3,-16.2,3.0),(.35,-8,2.75),38,5,None)],40)
    sfondo(38,-2.2,1.,2.6); [operaio(x,y,rot=r,i=i*3+1,nocap=1,bocca='o',testa=(-16,0),braccia=((-.42,-.1,1.5),(.42,-.1,1.5))) for i,(x,y,r) in enumerate(((.2,-3.0,20),(1.6,-3.6,10),(3.0,-3.0,-5),(4.3,-3.7,-14),(-1.2,-3.8,25)))]
    scatti([('cop3',(.8,-17.5,1.5),(.9,0,5.2),32,8,None)],40)
