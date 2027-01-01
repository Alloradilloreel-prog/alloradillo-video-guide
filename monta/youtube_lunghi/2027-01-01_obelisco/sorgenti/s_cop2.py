from s_cop import *
nuovo(); cielo('#3b6ea8',.85); sole((58,10,-52),5.2,'#ffd9a0',1.2); terra('#c9a877')
p=obelisco(-6.1,0,4.55,s=1.2,k='#a8857c'); a=math.radians(66); p.rotation_euler=(math.radians(0),a,math.radians(0)); f=mat(FERRO,.35,metal=.9)
for zz in(1.6,4.3,7.0):
    l=lato(zz)+.1
    for b in range(4): q=vuoto(0,0,0,b*90); q.parent=p; box(0,-l/2,zz,l+.06,.08,.24,f,.015,None,q)
    X=-6.1+1.2*zz*math.sin(a); Z=4.55+1.2*zz*math.cos(a); [corda((X+e*.3,-.5,Z+.5),(X+e*.3+1.0,-.3,22),0,.13) for e in(-1,1)]
basilica(8.5,34,0,0,1.15); case_intorno(30,9,-24,2)
p=marinaio(-2.9,-8.0,z=-1.55,rot=10,s=3.1,bocca='n',occhi=0,vest='#2f4d6b',braccia=((-.1,-.43,1.19),(.1,-.45,1.14))); occhioni(p)
[operaio(x,1.6+.3*(i%2),rot=10-6*i,i=i*3+1,nocap=i%2,bocca='n',testa=(-16,0)) for i,x in enumerate((-3.4,-2.5,-1.6))]
area(-5,-15,4,(-2.5,-8,2.4),3,520,'#fff0d8'); scatti([('cop1',(.4,-17.5,2.7),(.4,-4,4.3),36,9,None)],40)
