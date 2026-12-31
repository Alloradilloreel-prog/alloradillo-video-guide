from cose import *
import sys
def quadro_tex(path,x,y,z,w,h,rot=(0,0,0),em=0):
    me=bpy.data.meshes.new('q'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(); 
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
    o=bpy.data.objects.new('q',me); o.location=(x,y,z); o.rotation_euler=[math.radians(a) for a in rot]; bpy.context.scene.collection.objects.link(o); me.materials.append(img_mat(path,em)); return o
# ------------------------------------------------ telefono: due case
def ingresso(rosa=1,bo='n'):
    stanza('#c98a3e',w=7,d=5,parato='#e0ab5e'); tavolo(.55,1.7,1.1,.6,.95,'#6b3d22'); telefono(.6,1.6,.95,-8,.95,cornetta=0 if rosa else 1); cielo('#ffe9cc',.35); area(-2.5,-4,4,(0,1,1),2.5,170,'#ffe0b4'); punto(2.6,.6,3,40)
    quadretto(-1.6,2.42,1.7,.9,1.1); quadretto(2.0,2.42,2.0,.7,.7,kk='#c8714a'); cil(-2.6,1.8,0,.3,.5,mat('#3f6a5a',.4,coat=.5),.36,.04); [tubo([(-2.6,1.8,.4),(-2.6+.3*math.cos(a),1.8+.3*math.sin(a),1.1),(-2.6+.75*math.cos(a),1.8+.6*math.sin(a),1.3)],.03,'#4a7a42') for a in range(7)]
    if rosa: r=P('rosa',-.35,1.35,0,14,braccia=((-.34,-.05,.5),(.36,-.18,1.22)),bocca=bo); cornetta_(.36,-.12,1.32,r,(0,80,30)); tubo([(.02,1.25,1.15),(.35,1.0,.75),(.45,1.35,1.0)],.02,'#3a3a3c')
def spaccato(bocca='o',g=0,r=0):
    nuovo(); cielo('#ffe9cc',.3); box(0,0,-.1,11,5,.1,mat('#8a5a34',.45,legno=-1),0); w1=mat('#c98a3e',.9); w2=mat('#5f8f86',.9); box(-2.6,2.0,0,5.0,.1,3.6,w1,0); box(2.6,2.0,0,5.0,.1,3.6,w2,0); box(0,.2,0,.22,3.6,3.6,mat('#e8dcc4',.8),.02); box(0,.2,3.6,10.6,3.8,.16,mat('#b5653a',.8),.03)
    tavolo(-1.0,1.4,.8,.6,.95,'#6b3d22'); telefono(-1.0,1.35,.95,0,.85,cornetta=0); ro=P('rosa',-2.1,.9,0,24,braccia=((-.34,-.05,.5),(.36,-.18,1.22)),bocca='t',testa=(0,18*r)); cornetta_(.36,-.12,1.32,ro,(0,80,30))
    tavolo(1.0,1.4,.8,.6,.95,'#6b3d22'); telefono(1.0,1.35,.95,0,.85,cornetta=0); box(2.6,1.1,.0,1.7,.8,.5,mat('#a8432e',.9,rum=30),.12); box(2.6,1.5,.4,1.7,.25,.9,mat('#a8432e',.9,rum=30),.12)
    v=omino(2.35,.75,.22,-14,vest='#7a4a7a',vest2='#7a4a7a',gonna=1,cap='lunghi',capk='#b5502e',braccia=((-.36,-.18,1.22),(.45+.05*g,-.2,1.05+.16*g)),bocca=bocca,testa=(0,10*g)); cornetta_(-.36,-.12,1.32,v,(0,100,-30))
    tubo([(-1.0,1.6,1.0),(-.5,1.75,.7),(-.1,1.8,2.2),(0,1.85,3.3),(.1,1.8,2.2),(.5,1.75,.7),(1.0,1.6,1.0)],.022,'#1a1816'); lampada(-2.1,.6,3.0,'#d98a3a',50); lampada(2.4,.6,3.0,'#e8c46a',50); area(0,-6,3,(0,0,1.2),4,230,'#ffeeda'); quadretto(-3.4,1.92,1.6,.9,.9); quadretto(3.9,1.92,1.6,.8,1.0,kk='#d9a45a')
if __name__=='__main__':
    nuovo(); ingresso(); scatti([('tel_a',(-.1,-3.3,1.55),(.12,1.4,1.1),42,3),('tel_b',(1.4,-1.0,1.6),(.1,1.4,1.2),42,2.4)]); nuovo(); ingresso(bo='o'); scatti([('tel_b2',(1.4,-1.0,1.6),(.1,1.4,1.2),42,2.4,None,(.15,.45,.5,.95))])
    nuovo(); ingresso(0); scatti([('tel_c',(.0,-.2,1.75),(.6,1.6,1.12),50,2.6)])
    spaccato(); scatti([('tel_d',(0,-7.0,1.8),(0,.8,1.62),36,5)])
    nuovo(); cielo('#ffe9cc',.3); box(0,0,-.1,8,8,.1,mat('#6b3d22',.35,legno=1.2,coat=.5),0); box(0,3,0,9,.1,6,mat('#a8522e',.9),0); telefono(0,0,0,-18,1.5,lucch=1); spot(-2.5,-3,4,(0,0,.3),500,40,'#ffe2b8',.3); area(3,-2,2,(0,0,.4),2,50,'#ffb070')
    k=vuoto(1.15,-.75,.03,35,1); g=mat('#d2a93e',.18,metal=1); toro(0,0,0,.12,.028,g,None,k); tubo([(.12,0,0),(.42,0,0)],.024,g,k); [box(.36+.05*i,.05,-.02,.03,.09,.03,g,.004,None,k) for i in range(2)]
    scatti([('lucchetto',(-.6,-2.5,1.75),(.1,-.1,.32),46,2.6),('lucchetto_b',(-.05,-1.7,1.2),(.12,-.25,.4),60,2.2)])
    nuovo(); ingresso(0); P('aldo',-.75,1.2,0,16,braccia=((-.34,-.05,.5),(.4,-.3,1.25)),bocca='s'); k=vuoto(-.28,1.03,1.42,0,.8); g=mat('#d2a93e',.18,metal=1); toro(0,0,0,.1,.024,g,(90,0,0),k); tubo([(0,0,-.1),(0,0,-.36)],.02,g,k); box(.05,0,-.36,.08,.03,.03,g,.004,None,k)
    scatti([('chiave',(-.3,-2.4,1.6),(-.25,1.2,1.2),44,2.4)])
