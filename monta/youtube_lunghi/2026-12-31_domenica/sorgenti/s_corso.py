from cose import *
def gente():
    cavallo(-.75,1.4,24,passo=1); omino(-.77,1.4,1.06,24,vest='#5a6a4a',vest2='#4a3a2e',cappello='coppola',baffi=1,braccia=((-.15,-.5,.62),(.15,-.5,.62)))
    for x,y,k,c,h,r in((1.35,3.9,'#c9503a','caschetto','#a86a2c',10),(2.05,4.9,'#3f6f9a','lunghi','#4a2a18',-8)): p=omino(x,y,.27,r,vest=k,vest2=k,gonna=1,cap=c,capk=h,braccia=((-.62,-.1,1.0),(.62,-.1,1.05)),bocca='s'); pattini(p)
def luce(): 
    cielo('#c4d8e6',1.); sole((56,0,16),4.6,'#ffe2b4',2.5); area(0,-9,7,(0,4,0),7,300,'#cfe0f0')
def moto(x,y,rot,par=None):
    p=vuoto(x,y,0,rot); n=mat('#1c1c1e',.7); c=mat('#d8d8d8',.12,metal=1); r=mat('#1f5a6a',.25,coat=1)
    for yy in(-.82,.78): toro(0,yy,.4,.32,.085,n,(0,90,0),p); toro(0,yy,.4,.26,.03,c,(0,90,0),p); cil(0,0,0,.08,.14,c,par=p,rot=(0,90,0)).location=(0,yy,.4); [tubo([(0,yy,.4),(0,yy+math.cos(a*math.pi/5)*.27,.4+math.sin(a*math.pi/5)*.27)],.008,c,p) for a in range(10)]
    sfera(0,-.2,.92,.22,r,(.75,1.6,.75),p); box(0,.38,.82,.26,.75,.1,mat('#2a1a14',.6),.05,None,p); cil(0,0,.38,.17,.34,c,.15,.03,None,p); box(0,.05,.42,.3,.4,.2,c,.05,None,p)
    for q in(-1,1): tubo([(q*.09,-.82,.4),(q*.09,-.58,1.0),(q*.09,-.5,1.18)],.03,c,p); tubo([(q*.14,0,.45),(q*.17,.3,.32),(q*.17,.95,.36)],.05,c,p); tubo([(0,-.5,1.2),(q*.22,-.48,1.24),(q*.4,-.34,1.18)],.022,c,p); cil(0,0,0,.035,.12,n,par=p,rot=(0,90,0)).location=(q*.43,-.32,1.17)
    cil(0,0,0,.12,.1,c,par=p,rot=(90,0,0)).location=(0,-.68,1.05); cil(0,0,0,.1,.02,mat('#fff3cf',.2,em=1),par=p,rot=(90,0,0)).location=(0,-.74,1.05); tubo([(0,.75,.75),(0,.95,.78),(0,1.1,.6)],.05,r,p); return p
def casco(x,y,z,k='#c9402e',s=1.): p=vuoto(x,y,z,0,s); sfera(0,0,.25,.31,mat(k,.15,coat=1),(1,1.08,1),p); box(0,-.27,.12,.42,.16,.2,mat('#14181c',.05,coat=1),.08,None,p); toro(0,0,.04,.24,.03,'#1a1a1a',None,p); box(0,0,.3,.13,.66,.27,mat('#f4efe2',.3),.06,None,p); return p
def carrozza(t_=0):
  nuovo(); corso(); luce(); d=(18-t_)*.075; ps=math.sin(t_*.85) if t_ else 1; V0=set(bpy.context.scene.objects); cavallo(.0,-1.2,0,k='#3a2a22',passo=ps)
  # carrozza
  p=vuoto(0,1.2,0); n=mat('#1f2a3a',.2,coat=1); box(0,.3,.55,1.2,1.7,.16,n,.05,None,p); estruso([(-.55,.6),(-.62,1.25),(.0,1.0),(.6,1.0),(.62,.6)],1.2,n,0,.45,0,(0,0,90),.06,p); box(0,.55,.98,1.0,.7,.12,mat('#8c2f2a',.7),.05,None,p); box(0,-.55,.9,.9,.4,.1,mat('#8c2f2a',.7),.04,None,p)
  for q in(-1,1):
      for yy,r in((-.5,.38),(.95,.5)):
          toro(q*.72,yy,r,r-.03,.035,mat('#c9a24a',.3,metal=.7),(0,90,0),p); cil(0,0,0,.07,.08,'#c9a24a',par=p,rot=(0,90,0)).location=(q*.72,yy,r)
          for a in range(8): tubo([(q*.72,yy,r),(q*.72,yy+math.cos(a*math.pi/4+t_*.17)*(r-.04),r+math.sin(a*math.pi/4+t_*.17)*(r-.04))],.013,'#c9a24a',p)
      tubo([(q*.3,-.5,.6),(q*.45,-1.6,.85),(q*.4,-2.6,1.0)],.03,'#2a1a12',p)
  omino(0,.65,1.0,0,vest='#22222a',vest2='#22222a',braccia=((-.2,-.5,.7),(.2,-.5,.7))); cil(0,.65,1.0+1.5,.2,.3,mat('#17161a',.3),.2,.02); cil(0,.65,1.0+1.49,.33,.03,mat('#17161a',.3));
  omino(-.02,1.75,.86,0,vest='#2a2c34',vest2='#2a2c34',cap='nonno',capk='#8d857a',cravatta='#5a1f24',occhi=1)
  for o_ in [o for o in bpy.context.scene.objects if o not in V0 and not o.parent]: o_.location.y+=d if t_ else 0
  for q in(-1,1):
      for i,c in enumerate(('#2f7a4a','#f2efe6','#c0322a')): box(q*3.0-.3+i*.3,2.2,2.2,.3,.02,.6,mat(c,.8),0)
if __name__=="__main__":
  nuovo(); corso(); luce(); gente(); P('paolo',1.3,-1.2,rot=20,bocca='s',braccia=((-.5,-.1,.9),(.5,-.1,.95))); palla(.55,-1.75,0)
  scatti([('corso_a',(.25,-6.4,1.25),(.1,2,1.3),38,4),('corso_b',(2.6,-4.4,1.0),(.9,-.8,.72),46,2.4),('corso_c',(-3.0,-4.6,1.0),(-.2,2.0,1.6),38,3.2),('corso_d',(0,-9.5,6.8),(0,6,0),32,8),('corso_e',(1.0,.4,1.3),(1.75,4.6,.95),40,3)])
  nuovo(); corso(); luce()
  o=omino(-1.35,0,0,6,vest='#f2efe8',vest2='#f2efe8',cap='nonno',capk='#8a8078',braccia=((-.3,-.18,.55),(.36,-.1,.42))); box(-.98,-.12,.12,.34,.2,.26,mat('#5a2f1c',.5),.04)
  omino(-.45,.1,0,2,vest='#2f3338',vest2='#2f3338',cappello='kepi',ck='#b5281e',baffi=1); omino(.45,0,0,-3,vest='#d9a22e',vest2='#4a4038',cappello='coppola',ck='#3a3a3a'); omino(1.35,.05,0,-8,vest='#1c1b1e',vest2='#1c1b1e',gonna=1,cap='nonno',capk='#c9c3b8')
  cil(1.35,.05,1.52*1,.4,.03,mat('#17161a',.6)); cil(1.35,.05,1.54,.24,.14,mat('#17161a',.6),.22,.04); auto(2.75,3.4,14,'#e0a81e',taxi=1)
  scatti([('girano',(0,-5.6,1.35),(.1,0,.92),50,2.6)])
  carrozza(0)
  scatti([('carrozza',(3.1,-5.6,1.6),(.05,.4,1.5),42,3.2)])
  # vigile e multa
  nuovo(); corso(); luce(); auto(.55,.6,-16,'#b8452e');
  omino(-1.1,-.9,0,-10,vest='#22304a',vest2='#22304a',cappello='kepi',ck='#f2efe6',braccia=((-.36,-.05,.5),(.42,-.35,1.32)),bocca='t'); cil(-.63,-1.32,1.36,.022,.3,'#efe6d0'); o=cil(0,0,0,.17,.03,mat('#c0322a',.4),rot=(90,0,0)); o.location=(-.63,-1.32,1.8); o=cil(0,0,0,.11,.035,mat('#f2efe6',.4),rot=(90,0,0)); o.location=(-.63,-1.323,1.8)
  scatti([('vigile',(-.6,-5.8,1.2),(-.1,0,1.08),40,2.8)])
  # moto
  nuovo(); corso(); luce()
  p=moto(0,0,26); q=vuoto(0,0,0); d=dict(FAM['fid']); d.update(cap='corti',capk='#8a4a22'); o=omino(.0,.0,.42,26,braccia=((-.36,-.52,.76),(.36,-.52,.76)),**d)
  for i,(dx,dz) in enumerate(((-.12,.05),(.0,.12),(.12,.03),(.05,-.1),(-.08,-.12))): tubo([(dx,.2,1.42+dz),(dx*1.3,.48,1.46+dz),(dx*1.6,.8,1.4+dz+.05)],.05,mat('#8a4a22',.5),o)
  scatti([('moto',(-1.8,-4.5,1.25),(.0,0,1.12),40,2.6)])
  nuovo(); cielo('#f0d9b0',.5); box(0,2,-.1,14,14,.1,mat('#c98a4a',.6),0); box(0,3,0,14,.1,8,mat('#d9a45a',.9),0); cil(0,0,0,.6,.5,mat('#efe3c8',.7),.6,.03); casco(0,0,.5,s=1.2); spot(-2,-3,4.5,(0,0,.7),900,34,'#fff0d0',.2); area(3,-3,2,(0,0,.6),2,60,'#ffc98a')
  scatti([('casco',(1.0,-3.4,1.3),(0,0,.8),50,3)])
