from cose import *
def interno(gente=1,braccio=0,vuota=0,fr=None):
    b=(1. if braccio else 0.) if fr is None else fr
    auto(0,0,0,'#c9b88a',aperta=1); sk=mat('#8a4a2e',.6,coat=.2)
    box(0,1.02,.9,1.3,.5,.05,sk,.03)
    for q in(-1,1): box(q*.34,.12,.55,.52,.5,.2,sk,.08); box(q*.34,.36,.7,.5,.14,.52,sk,.07,(-8,0,0))
    box(0,.82,.55,1.2,.4,.2,sk,.08); box(0,1.02,.7,1.2,.14,.5,sk,.07,(-8,0,0)); box(0,-.52,.82,1.3,.24,.14,mat('#2b2622',.5),.05); toro(.34,-.3,1.0,.17,.02,'#1a1816',(62,0,0)); tubo([(.34,-.32,.98),(.34,-.5,.86)],.02,'#1a1816')
    if gente:
        P('aldo',.34,.1,.28,0,s=.72,braccia=((-.2,-.5,1.0),(.2,-.5,1.0)),cappello=None,bocca='o' if b>.3 else 's'); P('rosa',-.34,.1,.28,6+34*b,s=.72,braccia=((-.25,-.2,.5),(.25+.18*b,-.3+.12*b,.6+.4*b)),bocca='o' if b>.3 else 's',grem=None)
        P('carla',-.58,.86,.42,-4,s=.68); area(0,-2.6,1.5,(0,.5,1.15),1.0,38,'#ffe8cc'); P('paolo',.03,.52-.12*b,.56,0,bocca='s' if b<.3 else 'o',s=.86,braccia=(None,None))
def cortile():
    box(0,4,-.1,24,24,.1,mat('#a59a88',.9,tess=40),0); palazzo(-1,4.6,9,7,'#d8a868',0,seme=2); palazzo(-5.6,0,9,7,'#c8714a',90,seme=4); cielo('#cfe0ea',.95)
    for x,y in((3.1,3.6),(3.9,3.3),(3.4,2.7)): cil(x,y,0,.28,.45,mat('#b5653a',.9),.36,.03); [sfera(x+math.cos(a)*.18,y+math.sin(a)*.18,.72+.1*math.sin(a*3),.24,mat('#5d7a42',.9,rum=12)) for a in range(6)]
    tubo([(-4.6,4.2,3.4),(-1,3.6,3.1),(3.4,4.3,3.4)],.012,'#e8e0d0')
    for i,(x,k) in enumerate(((-3.4,'#f0ebe0'),(-2.5,'#c9503a'),(-1.6,'#f0ebe0'),(-.6,'#3f6f9a'),(.4,'#e8c46a'))): box(x,3.75+.06*i-.1,2.35,.7,.02,.8,mat(k,.9),.005)
    sole((50,0,-28),4.2,'#ffe2b4',2.5); area(4,-6,5,(0,0,.8),5,260,'#d8e6f2')
if __name__=='__main__':
  nuovo(); cortile(); auto(0,0,-32,'#c9b88a');
  scatti([('auto_a',(-.6,-6.2,1.7),(.1,.6,.85),42,3.2)])
  nuovo(); cortile(); interno(0); scatti([('auto_b',(-.25,-2.5,1.55),(.05,.6,.98),34,3)])
  nuovo(); corso(); cielo('#c4d8e6',1.); sole((56,0,16),4.6,'#ffe2b4',2.5); area(0,-6,3,(0,0,1),4,220,'#ffe8cc'); interno(1)
  scatti([('auto_c',(.0,-3.6,1.45),(0,.4,1.12),40,2.8),('auto_d',(-.25,-2.2,1.72),(.0,.5,1.26),40,2.2)])
  nuovo(); corso(); cielo('#c4d8e6',1.); sole((56,0,16),4.6,'#ffe2b4',2.5); area(0,-6,3,(0,0,1),4,220,'#ffe8cc'); interno(1,1)
  scatti([('auto_e',(.7,-2.3,1.85),(-.05,.35,1.18),42,2.4)])
