import s_corso
from s_pranzo import *
import s_auto,s_bar,s_sera
def strada(): nuovo(); corso(); cielo('#c4d8e6',1.); sole((56,0,16),4.6,'#ffe2b4',2.5); area(0,-6,3,(0,0,1),4,220,'#ffe8cc')
strada(); s_auto.interno(1); scatti([('auto_c',(.0,-3.6,1.45),(0,.4,1.12),40,2.8),('auto_d',(-.25,-2.2,1.72),(.0,.5,1.26),40,2.2)])
strada(); s_auto.interno(1,1); scatti([('auto_e',(.35,-2.3,1.75),(-.1,.35,1.15),42,2.4)])
nuovo(); pranzo(); scatti([('pranzo_a',(0,-5.2,2.0),(0,.4,1.15),36,3.6),('pranzo_b',(.55,-2.5,1.6),(-1.75,.3,1.2),42,2.4),('pranzo_d',(-1.5,-2.0,1.6),(1.5,.3,1.2),42,2.4)])
nuovo(); pranzo(dict(braccia=((-.36,-.42,.82),(.02,-.93,1.0)),bocca='s')); scatti([('pranzo_c',(1.2,-2.5,1.6),(-1.15,.1,1.12),44,2.6)])
nuovo(); s_bar.bar(); P('paolo',-.45,-.05,.42,176,braccia=((-.4,-.3,1.0),(.4,-.35,1.05))); cil(-.45,-.05,0,.3,.42,mat('#8a4a2e',.5),.27,.03); scatti([('bar_a',(-1.9,-4.4,1.75),(.1,.9,1.25),36,3.2)])
nuovo(); ingresso(0); telefono(0,0,-5); P('paolo',-.6,.6,0,8,braccia=((-.4,-.3,.62),(.42,-.42,.98)),bocca='s',s=1.1)
for i,(k,x,y,z,r) in enumerate((('#c9302a',-.30,.30,.80,20),('#e0a81e',-.24,.33,.855,-30),('#2f7a4a',-.18,.30,.80,60))):
    p=vuoto(x,y,z,r); m=mat(k,.2,coat=1); sfera(0,0,0,.046,m,(1.25,.8,.8),p); [estruso([(q*.05,0),(q*.105,.032),(q*.095,0),(q*.105,-.032)],.012,m,0,0,0,(90,0,0),.002,p) for q in(-1,1)]
scatti([('tre_caramelle',(-.35,-2.0,1.15),(-.42,.6,.85),46,2.4)])
# divano, seconda versione: Aldo si addormenta, Carla ride
_P=s_sera.P
def P2(n,x,y,z=0,rot=0,**k):
    if n=='aldo': k.update(occhi='c',testa=(16,-8),bocca='n')
    if n=='carla': k.update(bocca='o',testa=(-6,-14))
    if n=='rosa': k.update(testa=(0,24))
    return _P(n,x,y,z,rot,**k)
nuovo(); s_sera.P=P2; s_sera.salotto(1,paolo=None); s_sera.P=_P; scatti([('tv_g',(1.5,2.1,1.5),(-.15,-.8,1.15),36,3)])
# letto visto dall'alto
nuovo(); stanza('#3f5a7a',w=6,d=5); cielo('#2a3a6a',.18); m=mat('#7a4a2a',.45,legno=1.2,coat=.3); box(0,.6,.0,1.5,2.5,.35,m,.05); box(0,1.85,0,1.6,.12,1.2,m,.06); box(0,.6,.35,1.4,2.4,.2,mat('#f0ead8',.95),.08); box(0,1.4,.55,.95,.5,.14,mat('#ffffff',.95),.08)
o=P('paolo',0,1.35,.5,0,occhi='c',bocca='s',vest='#dfe8f2',vest2='#dfe8f2',braccia=(None,None)); o.rotation_euler=(math.radians(-82),0,0); o.location=(0,.52,.60)
box(0,.05,.52,1.5,1.66,.40,mat('#c9803a',.95,rum=14),.16); box(0,.9,.70,1.5,.22,.24,mat('#f0ead8',.95,rum=14),.08); palla(1.15,.2,0); area(-1.6,2.0,2.6,(0,.8,.5),1.0,200,'#9fbcf4'); punto(1.7,.4,2.0,60,'#ffb060'); scatti([('letto',(.75,-1.05,2.9),(.05,.95,.6),44,3)])
# alba, strada vuota
nuovo(); corso(); cielo('#e8c8c0',.8); sole((72,0,40),3.4,'#ffc58a',3); area(0,-6,3,(0,0,1),4,120,'#ffe0cc'); palla(.35,-1.6,0); scatti([('alba',(.25,-6.4,1.25),(.1,2,1.3),38,4)])
nuovo(); corso(); s_corso.luce(); auto(.55,.6,-16,'#b8452e'); X=-.745
omino(-1.1,-.9,0,-10,vest='#22304a',vest2='#22304a',cappello='kepi',ck='#f2efe6',braccia=((-.36,-.05,.5),(.42,-.35,1.32)),bocca='t'); cil(X,-1.335,1.28,.022,.38,'#efe6d0'); o=cil(0,0,0,.17,.03,mat('#c0322a',.4),rot=(90,0,0)); o.location=(X,-1.335,1.8); o=cil(0,0,0,.11,.035,mat('#f2efe6',.4),rot=(90,0,0)); o.location=(X,-1.338,1.8)
scatti([('vigile',(-.6,-5.8,1.2),(-.1,0,1.08),40,2.8)])
