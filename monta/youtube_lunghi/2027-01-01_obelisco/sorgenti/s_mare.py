from roma import *
from d3 import _mesh,_ob,_C
def mare(t=0,k='#2f7f8a'):
    import numpy as np
    n=90; V=[];F=[]; L=60
    for j in range(n):
        for i in range(n): x,y=-L/2+L*i/(n-1),-L/3+L*j/(n-1); V.append((x,y,.28*math.sin(x*.55+t)+.2*math.sin(y*.8-t*.8+x*.25)+.1*math.sin(x*1.7-y*1.2+t*1.6)))
    for j in range(n-1):
        for i in range(n-1): F.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('m',me); bpy.context.scene.collection.objects.link(o); _fin_(o,mat(k,.18,coat=.6))
def _fin_(o,m):
    o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
def nave(t=0,ob=1):
    g=vuoto(0,0,.25+.14*math.sin(t*1.)); g.rotation_euler=(math.radians(1.6*math.sin(t*.9)),math.radians(1.3*math.sin(t*1.1+1)),0); m=legno('#9a6232',.7); m2=legno(LEG2,1.)
    P=[(-8.6,2.4),(-7.9,.9),(-6.2,-.3),(0,-.7),(6.,-.3),(7.6,1.0),(8.3,2.9),(7.4,2.3),(0,1.5),(-7.4,2.1)]; estruso(P,3.0,m,0,0,0,None,.35,g)
    for z,y in((.35,1.56),(1.0,1.56)): [tubo([(-7.4,s*y,z+.45),(0,s*y,z-.05),(7.2,s*y,z+.5)],.06,mat('#c9983a',.5),g) for s in(-1,1)]
    tubo([(-8.5,0,2.3),(-9.0,0,3.2),(-8.5,0,3.8),(-7.9,0,3.6)],.16,mat('#c9983a',.4),g)
    if ob: p=obelisco(0,0,0); q=p.parent; q.parent=g; q.location=(5.4,0,2.15); q.rotation_euler=(0,math.radians(-90),0); [box(x,0,1.35,.35,2.,.5,m2,.03,None,g) for x in(-3.4,-.6,2.2,4.6)]; [corda((x,-1.45,1.4),(x+.05,0,2.9),-.12,.04,g) or corda((x,1.45,1.4),(x+.05,0,2.9),-.12,.04,g) for x in(-3,-.2,2.4,4.4)]
    cil(-.5,.95,1.,.2,8.4,m2,.13,par=g); trave((-4.6,.95,8.2),(3.6,.95,8.2),.16,m2,g); 
    V=[];F=[];n=16
    for j in range(n):
        for i in range(n): u,v=i/(n-1),j/(n-1); V.append((-4.4+7.8*u,.95-1.3*math.sin(math.pi*v)*(.6+.4*math.sin(math.pi*u))-.1*math.sin(t*1.3+u*5),8.1-4.9*v))
    for j in range(n-1):
        for i in range(n-1): F.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
    me=bpy.data.meshes.new('v'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('v',me); bpy.context.scene.collection.objects.link(o); _fin_(o,mat('#f2e6c8',.9)); o.parent=g
    for i,x in enumerate((-6.3,-5.2,6.3)): romano(x,-.9,1.75+.15*abs(x)/6,-10+i*14,g,i)
def romano(x,y,z,rot,par=None,i=0,**k): p=omino(x,y,z,rot,.8,vest=['#f4efe2','#c9983a','#a8432e'][i%3],vest2='#f4efe2',capk=CAP_[i%5],**k); p.parent=par; return p
def scena_nave(t=0): nuovo(); cielo('#bcdcea',1.05); sole((52,6,-40),4.2,'#ffe9c4',1.6); mare(t); nave(t); [sfera(x,26+i%3*3,-1.6,5,mat('#9fb48a',.95),(2.2,1,.55+.1*i)) for i,x in enumerate((-22,-10,16,27))]
if __name__=='__main__':
    scena_nave(0); scatti([('nave_a',(3,-21,4.4),(-.2,0,3.1),36,8),('nave_b',(12.5,-9,4.2),(0,0,2.4),36,6)])
    # lenticchie nella stiva
    nuovo(); cielo('#6a5038',.55); m=legno('#8a5a30',.8); box(0,0,-.1,14,10,.1,m,0); box(0,3.4,0,14,.2,7,m,.02); [trave((x,3.2,0),(x*1.06,3.2,6.5),.34,legno(LEG2)) for x in(-4.5,-1.5,1.5,4.5)]; [trave((-7,3.25,z),(7,3.25,z),.16,legno(LEG2)) for z in(1.4,3.)]; trave((-7,1.5,5.0),(7,1.5,5.0),.4,legno(LEG2))
    r=R_(2); M=[mat(k,.45,coat=.2) for k in('#a8743a','#8f5f2c','#bd8a4a','#7f6a34')]; n=0
    sfera(0,1.2,-1.1,3.9,mat('#7f5528',.9),(1.25,.72,.72))
    me=[_mesh(('len',i),lambda bm:bmesh.ops.create_uvsphere(bm,u_segments=12,v_segments=8,radius=.13)) for i in range(1)][0]; L=[]
    for k in M: q=me.copy(); q.materials.clear(); q.materials.append(k); [setattr(p,'use_smooth',True) for p in q.polygons]; L.append(q)
    while n<5200:
        x,y=r.uniform(-5.2,5.2),r.uniform(-3.4,2.6); d=(x/4.85)**2+((y-1.2)/2.78)**2
        z=-1.1+2.8*math.sqrt(max(0,1-d)) if d<1 else -1
        if z<0: z=0 
        if z==0 and r.random()<.55: n+=1; continue
        o=bpy.data.objects.new('l',L[r.randrange(4)]); o.location=(x,y,z+r.uniform(.0,.1)); o.scale=(1,1,.42); o.rotation_euler=(r.uniform(-.6,.6),r.uniform(-.6,.6),0); bpy.context.scene.collection.objects.link(o); n+=1
    romano(-.15,.7,1.02,4,None,1,braccia=((-.42,-.1,1.5),(.42,-.1,1.5)),bocca='o'); p=romano(3.6,-1.4,0,-40,None,0,braccia=((-.16,-.42,.8),(.2,-.45,.9))); tubo([(3.5,-1.9,1.9),(3.1,-2.1,.25)],.035,LEG2)
    spot(-3,-4.5,8.5,(0,.5,1),1500,46,'#ffe2b0',.4); area(4,-5,4,(0,0,1),3,160,'#ffc98a'); scatti([('lentic',(.3,-8.6,2.9),(.1,.4,1.35),36,4)])
