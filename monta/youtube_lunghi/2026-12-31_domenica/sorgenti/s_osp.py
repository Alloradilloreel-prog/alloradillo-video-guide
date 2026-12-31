from cose import *
nuovo(); cielo('#dfeaea',.5); stanza('#b9d0c4','#8fa398',w=9,d=16,h=4.4,zocc='#7fa090'); box(0,7.9,0,1.6,.1,2.6,mat('#e8efe8',.5),.03)
def letto(x,y,rot,k='#e8e2d2',chi=None):
    p=vuoto(x,y,0,rot); f=mat('#eef0ec',.3,coat=.5)
    for yy,h in((-1.15,.85),(1.15,1.2)):
        tubo([(-.55,yy,0),(-.55,yy,h),(0,yy,h+.12),(.55,yy,h),(.55,yy,0)],.035,f,p); [tubo([(a*.18,yy,.45),(a*.18,yy,h+.06)],.018,f,p) for a in range(-2,3)]
    box(0,0,.45,1.08,2.2,.2,mat('#f2efe6',.9),.06,None,p); box(0,-.25,.6,1.14,1.7,.16,mat(k,.95,rum=20),.07,None,p); box(0,.85,.64,.7,.42,.16,mat('#ffffff',.9),.07,None,p); return p
K=['#c9a08a','#a8bcc8','#c9a08a','#a8bcc8']
for i in range(4):
    for q in(-1,1): letto(q*2.75,-4.5+i*3.1,90 if q>0 else -90,K[(i+(q>0))%4]); box(q*4.2,-4.5+i*3.1+1.15,0,.5,.5,.8,mat('#f2f2ea',.5),.04)
for i in range(4):
    for q in(-1,1): z=mat('#eaf4ff',.4,em=2.2); box(q*4.46,-4.5+i*3.1,1.9,.06,1.1,1.6,z,.01); box(q*4.42,-4.5+i*3.1,1.9,.06,.06,1.6,'#e8efe8',0); area(q*4.3,-4.5+i*3.1,2.7,(0,-4.5+i*3.1,.6),1.4,38,'#eaf2ff')
def malato(x,y,q,capk,b='n',baffi=0): o=omino(x,y,.62,0,vest='#9fb8c8',vest2='#9fb8c8',cap='nonno',capk=capk,baffi=baffi,bocca=b); o.rotation_euler=(math.radians(-38),0,math.radians(-90*q)); o.location=(x,y,.42); return o
malato(3.2,-1.4,1,'#b8b0a4','n'); malato(3.2,1.7,1,'#8a8078'); malato(-3.2,-1.4,-1,'#d8d2c8','n',1); malato(-3.2,1.7,-1,'#6a5a4a')
v=omino(1.45,-2.25,0,50,vest='#4a5a4a',vest2='#3a3430',baffi=1,capk='#3a2418',braccia=((-.34,-.05,.5),(.28,-.42,1.12)),cappello=None,testa=(0,0)); sigaretta(.23,-.47,1.16,(52,0,30),1.5,v)
o=omino(-.9,1.2,0,-10,vest='#f4f2ec',vest2='#f4f2ec',cap='chignon',capk='#5a3218',gonna=1); omino(.4,4.5,0,0,vest='#f4f2ec',vest2='#f4f2ec',cap='nonno',capk='#8a8078')
area(0,-7,3.5,(0,0,1),4,150,'#fff2dc')
scatti([('osp_a',(-.6,-7.0,1.7),(.35,0,.95),32,4),('osp_b',(-.4,-4.9,1.35),(1.75,-2.0,1.12),46,2.4),('osp_c',(-1.7,-3.6,1.5),(2.2,-1.8,1.0),36,2.6)])
