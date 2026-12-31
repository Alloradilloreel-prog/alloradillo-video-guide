from s_casa import *
import s_corso
def salotto(tvon=1,paolo='seduto',acc=1,fr=0,mano=0,tst=0):
    stanza('#8a5a4a',w=8,d=7,parato='#9f6c58'); cielo('#4a5470',.12); tavolo(.1,2.7,2.1,.8,.62,'#5a3420'); tv(.1,2.5,.62,0,1.35,mat('#a8c4dc',.3,em=2.6) if tvon else mat('#0c0f12',.08,coat=1))
    if tvon: area(-.15,1.95,1.4,(-.1,-2,1),1.3,150,'#b4cff2')
    if acc: cil(2.7,2.7,0,.2,.05,'#5a3420'); cil(2.7,2.7,0,.03,1.6,'#5a3420'); cil(2.7,2.7,1.55,.42,.5,mat('#e8b060',.6,em=2.2),.28,.02); punto(2.7,2.55,1.7,150,'#ffb868',.15)
    area(-2,-3.6,3.9,(0,1,.8),3,75 if acc else 22,'#ffc890' if acc else '#7f9bd8')
    s=mat('#7a3a2a',.95,rum=30); box(-.1,-.6,.1,3.0,1.0,.4,s,.12); box(-.1,-1.05,.3,3.0,.25,.8,s,.1); [box(-.1+q*1.5,-.6,.15,.25,1.0,.6,s,.1) for q in(-1,1)]
    P('aldo',-1.12,-.55,.34,180 if not fr else 176,s=.9); P('rosa',-.1+.0,-.55,.34,180,grem=None,s=.86); P('carla',.92,-.55,.34,180,s=.88)
    if paolo=='seduto': P('paolo',1.25,.9,0,155)
    if paolo=='tv': P('paolo',.98,1.75,0,170,braccia=((-.62+mano,-.42,1.3+mano),(.42,-.05,.6)),testa=(0,tst),s=1.1)
    quadretto(-2.4,3.42,1.9,1.1,.8); box(-3.2,3.0,0,1.0,.6,2.0,mat('#5a3420',.4,legno=1.2,coat=.4),.04); cil(0,1.0,0,1.7,.02,mat('#a87a3a',.95,rum=40),bev=0)
if __name__=='__main__':
    nuovo(); salotto(); scatti([('tv_a',(.0,-4.6,3.0),(.0,1.4,1.15),36,3.6),('tv_f',(-.05,-.35,1.35),(.0,2.5,1.3),44,5)])
    nuovo(); salotto(paolo='tv'); scatti([('tv_b',(-1.3,-.1,1.75),(.6,2.1,1.2),36,3)])
    nuovo(); salotto(1,paolo=None); scatti([('tv_c',(1.5,2.1,1.5),(-.15,-.8,1.15),36,3)])
    nuovo(); salotto(0,paolo=None,acc=0); area(-3.7,.6,2.8,(0,1.6,.8),1.2,110,'#8fa9e0'); scatti([('tv_d',(-.05,-.35,1.35),(.0,2.5,1.3),44,5),('tv_e',(.0,-4.6,3.0),(.0,1.4,1.15),36,3.6)])
    # Paolo a letto
    nuovo(); stanza('#3f5a7a',w=6,d=5); cielo('#2a3a6a',.18); m=mat('#7a4a2a',.45,legno=1.2,coat=.3); box(0,.6,.0,1.5,2.5,.35,m,.05); box(0,1.85,0,1.6,.12,1.2,m,.06); box(0,.6,.35,1.4,2.4,.2,mat('#f0ead8',.95),.08); box(0,1.4,.55,.9,.5,.16,mat('#ffffff',.95),.08); o=P('paolo',0,1.35,.5,0,occhi='c',bocca='s'); o.rotation_euler=(math.radians(-68),0,0); o.location=(0,.55,.52); box(0,.1,.52,1.46,1.55,.3,mat('#c9803a',.95,rum=20),.13); palla(1.15,.2,0); box(-1.6,2.4,1.5,1.0,.1,1.2,mat('#1a2a52',.4,em=.5),.01); area(-1.6,2.2,2.2,(0,.5,.4),1.0,190,'#9fbcf4'); punto(1.7,.4,1.8,55,'#ffb060'); scatti([('letto',(1.5,-2.2,2.0),(.05,.75,.72),42,2.6)])
    # strada di notte, un lampione su due
    nuovo(); cielo('#22305a',.35); corso(luce=.28,alterni=1,notte=1); scatti([('notte_a',(.6,-7.2,1.6),(-.1,4,1.8),34,5),('notte_b',(0,-9.5,6.8),(0,6,.4),32,8)])
    # cucina
    nuovo(); stanza('#6a6a58',w=6,d=5,k2='#6b4a34'); cielo('#1a2240',.1); tavolo(0,.4,1.6,1.0,.92,'#6b3d22'); lampada(0,.4,2.5,'#c9803a',55); sedia(-1.2,.4,90); sedia(1.2,.4,-90); area(0,-3,3.4,(0,.4,1),2.5,40,'#ffc48a')
    P('rosa',-1.1,.35,.1,58,braccia=((-.3,-.42,.82),(.3,-.42,.82)),bocca='n',testa=(8,0)); P('carla',1.1,.35,.1,-58,braccia=((-.3,-.42,.82),(.3,-.42,.82)),bocca='n',testa=(12,0)); [ (cil(x,.4,.92,.06,.11,mat('#f4f0e6',.2,coat=1),.08,.01)) for x in(-.35,.35)]; box(-2.2,2.1,0,1.2,.6,1.0,mat('#e8e2d2',.4,coat=.4),.03); box(1.9,2.2,0,.9,.6,1.7,mat('#e8e6de',.25,coat=.6),.1); box(0,2.46,1.5,1.0,.06,1.1,mat('#16224a',.3,em=.4),.01); box(0,2.42,1.5,.05,.05,1.1,'#e8e2d2',0); box(0,2.42,2.02,1.0,.05,.05,'#e8e2d2',0)
    scatti([('cucina_a',(.0,-4.1,1.7),(0,.5,1.15),42,3),('cucina_b',(-1.9,-1.9,1.55),(1.0,.4,1.25),44,2.2),('cucina_c',(1.9,-1.9,1.55),(-1.0,.4,1.25),44,2.2)])
    # codice penale chiuso nel buio
    nuovo(); cielo('#1a2240',.12); box(0,0,-.1,8,6,.1,mat('#5a3420',.4,legno=1.2,coat=.4),0); box(0,3.2,0,9,.1,6,mat('#3a3a3c',.9),0); box(0,0,.03,1.5,2.05,.32,mat('#e8dcc0',.9),.02,(0,0,-14)); co=mat('#2a2a34',.5,coat=.2); box(0,0,.35,1.62,2.15,.05,co,.02,(0,0,-14)); box(0,0,0,1.62,2.15,.04,co,.02,(0,0,-14)); a=math.radians(-14)
    for t,yy,s in(('CODICE',.45,.27),('PENALE',.12,.27)): scritta3(t,-yy*math.sin(a),yy*math.cos(a),.402,s,mat('#c9a24a',.3,metal=1),(0,0,-14),.004)
    spot(-1.6,-1.4,3.6,(0,0,.2),420,34,'#ffe0b8',.3); area(1.5,2.4,2.2,(0,0,.3),2,120,'#cfd8f0'); scatti([('penale',(-.2,-3.0,2.2),(0,.05,.18),44,3.4)])
    # una ragazza verso la luce
    nuovo(); cielo('#20283a',.15); stanza('#4a4a52',w=6,d=6,k2='#5a4a40'); box(0,2.94,0,1.7,.08,2.9,mat('#fff1d0',.5,em=5),.01); area(0,2.7,1.5,(0,-2,.4),1.7,190,'#ffe6b8'); omino(0,1.0,0,180,vest='#e8e2d2',vest2='#e8e2d2',gonna=1,cap='lunghi',capk='#2a1a12',occhi=0)
    scatti([('ragazza',(.0,-4.4,1.4),(0,1.2,1.15),40,4)])
