from s_storia import *
import s_storia
def _corde(ora):
    nuovo(); luce(ora); terra(); castello(camp=1); obelisco(0,0,1.0,10 if ora=='sera' else 0,vest=1); basilica(-15,18); case_intorno(24,8,-6); [corda((xx,-1.5,11.8),(xx*1.15,-2.9,6.5),0,.11) for xx in(-.95,-.35,.35,.95)]
def mar_nuovo(u=0):
    sollevo(26,ora='sera',gente=0); r=R_(11)
    for i in range(20):
        x=-4.5+(i%10)*1.0+r.uniform(-.1,.1); y=-9.4+(i//10)*-1.0+(i%2)*.2
        if abs(x-.3)<.9 and y<-9.7: continue
        operaio(x,y,(20 if x<0 else -20)+r.uniform(-10,10),i*3+2,nocap=i%2,bocca='n' if i<10 else 'o',testa=(0,(18 if x<0 else -18)))
    g=.06*math.sin(u); return marinaio(.25,-10.5,.06*abs(math.sin(u)),0,1.06,bocca='o',braccia=((-.46,-.12,1.45+g),(.46,-.12,1.5-g)),testa=(-8,0))
def secchi_():
    sollevo(26,ora='sera',gente=0); w=mat('#a9dcf0',.05,coat=1,alpha=.75); r=R_(4); corda((-3.6,-7.2,.45),(4.6,-5.3,3.1),.05,.1)
    for i,(x,y,a) in enumerate(((-.5,-8.5,170),(1.0,-8.3,185),(2.6,-7.8,190))):
        p=operaio(x,y,a,i*4+1,braccia=((-.2,-.5,1.35),(.2,-.5,1.35)),bocca='o'); q=vuoto(0,-.62,1.42); q.parent=p; q.rotation_euler=(math.radians(68),0,0); tornito([(0,0),(.17,0),(.22,.36),(.2,.36),(.15,.04)],0,0,0,legno(LEG),q); toro(0,0,.28,.21,.02,FERRO,None,q)
        for j in range(150): t=r.random(); sfera(x+r.uniform(-.16,.16)*(1+t),y+.85+1.3*t,1.5+1.0*t-1.1*t*t+r.uniform(-.12,.12),r.uniform(.012,.05),w)
if __name__=='__main__':
    mar_nuovo(); scatti([('mar_a',(-.3,-14.6,1.5),(.2,-10.3,1.35),42,2.8),('mar_b',(.1,-12.5,1.55),(.25,-10.5,1.3),50,2.4)])
    secchi_(); scatti([('secchi',(.4,-13.2,1.9),(.7,-7.6,1.6),40,3.2)])
    _corde('giorno'); scatti([('corde_g',(2.0,-7.0,10.2),(0,-1.5,11.0),44,3.2)])
    # tramonto largo, pietra a mezz'aria
    sollevo(30,ora='sera'); scatti([('tram_a',(-15.5,21,8.6),(0,1.5,7.2),33,8)])
    # Fontana guarda su
    cantiere(argani=6); p=fontana(0,-9.6,0,16,testa=(-20,0),braccia=((-.34,-.05,.5),(.1,-.44,1.0)),bocca='n'); guardia(1.5,-8.6,rot=-10); operaio(-1.5,-8.5,10,5,bocca='n',testa=(-12,0)); scatti([('font_su',(-.25,-12.6,1.15),(.05,-9.4,1.45),46,2.6)])
    cantiere('sera',argani=0); p=fontana(0,-9.6,0,-14,testa=(-20,0),braccia=((-.1,-.44,1.02),(.1,-.46,.98)),bocca='n'); operaio(1.5,-8.7,-10,6,bocca='n',testa=(-12,0)); operaio(-1.55,-8.5,10,9,bocca='n',testa=(-12,0)); scatti([('font_sera',(.3,-12.4,1.15),(0,-9.4,1.42),48,2.6)])
    # riparano il cerchio
    cantiere(rotto=-1,argani=0)
    for q in(-.3,.3): trave((q-.9,-2.4,0),(q-.55,-1.0,5.4),.1,legno(LEG2)); trave((q+1.1,-2.4,0),(q+.75,-1.0,5.4),.1,legno(LEG2))
    for i in range(14): t=i/14+.04; [trave((e-.32+d*t,-2.4+1.4*t,5.4*t),(e+.32+d*t,-2.4+1.4*t,5.4*t),.07) for e,d in((-.9,.35),(1.1,-.35))]
    for x,a,i in((-.72,172,3),(.92,188,8)): p=operaio(x,-1.75,a,i,z=3.35,nocap=1,braccia=((-.1,-.5,1.2),(.2,-.45,1.5))); trave((.2,-.45,1.5),(.26,-.6,2.0),.05,legno(LEG2),p); o=box(0,0,0,.14,.34,.14,mat(FERRO,.4,metal=.8),.02,None,p); o.location=(.27,-.66,2.0)
    scatti([('ripara',(1.5,-7.4,5.0),(.1,-1.2,4.55),44,3.2)])
    # la chiesetta con il varco
    cantiere(argani=0); scatti([('varco',(6.0,1.2,2.6),(10.6,11.4,1.8),34,6)])
    # il cavallo
    cantiere(argani=8); cavallo(-.2,-9.8,35,s=1.05,sella='#8c6a3a'); operaio(1.1,-9.9,-20,3,braccia=((-.5,-.35,1.1),(.3,-.05,.5))); scatti([('cavallo_v',(-.9,-13.4,1.9),(.1,-9.9,1.45),42,2.8)])
