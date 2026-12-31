from s_casa import *
import s_corso
# traffico che torna
def coda(n=0):
  nuovo(); corso(); s_corso.luce()
  K=['#b8452e','#c9b88a','#3f6f8a','#e8e2d2','#5a7a4a','#d9a22e','#8a3a4a']
  for i in range(7):
    auto(-1.45,-1.6+i*3.6-n*.045,0,K[i%7]); auto(1.45,-3.2+i*3.6+n*.06,180,K[(i+2)%7])
  P('paolo',2.78,-2.9,.13,-16,bocca='t',braccia=((-.2,-.36,.75),(.2,-.36,.75))); palla(2.70,-3.27,.53,.17)
if __name__=='__main__':
 coda(12); scatti([('traffico',(1.0,-7.8,1.7),(.95,0,.95),36,3.4)])
# orologio
if __name__=="__main__":
  nuovo(); cielo('#ffe9cc',.35); box(0,.3,-3,12,.1,9,mat('#c98a3e',.9,rum=40),0); o=cil(0,0,0,1.25,.22,mat('#6b3d22',.35,legno=1.2,coat=.6),rot=(90,0,0),bev=.08); o.location=(0,.13,0); o=cil(0,0,0,1.08,.03,mat('#f6f0de',.5),rot=(90,0,0)); o.location=(0,0,0)
  for i in range(12): a=math.radians(90-30*i); scritta3(str(i or 12),.85*math.cos(a),-.02,.85*math.sin(a),.26,'#2a1a12',sp=.004)
  spot(-2.5,-3.5,3.5,(0,0,0),420,40,'#ffe8c8',.4); area(3,-3,1,(0,0,0),2,60,'#ffc890'); scatti([('orologio',(0,-5.6,.1),(0,0,0),50,8)])
# tramonto: il cavallo se ne va
def tramonto(n=0):
  import math as m
  nuovo(); corso(luce=.12); cielo('#e6bd98',.8); sole((78,0,8),4.2,'#ffbf80',2); area(0,-9,5,(0,4,0),7,260,'#9fb0e0')
  hy=.8+n*.05; ps=m.sin(n*1.25) if n else 1; cavallo(-.5,hy,168,passo=ps); omino(-.48,hy,1.06+.03*abs(m.cos(n*1.25)),168,vest='#5a6a4a',vest2='#4a3a2e',cappello='coppola',occhi=0,braccia=((-.15,-.5,.62),(.15,-.5,.62))); P('paolo',1.15,-1.6,0,150,braccia=((-.42,-.1,.5),(.5+.12*m.sin(n*.9),-.1,1.35))); palla(.55,-1.75,0)
if __name__=='__main__':
  tramonto(); scatti([('tramonto_a',(.15,-6.4,1.3),(.1,2,1.3),38,4),('tramonto_b',(2.3,-5.2,1.3),(.35,-.2,1.35),38,2.8)])
