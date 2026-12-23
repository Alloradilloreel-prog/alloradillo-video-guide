"""Libro pop-up di Tobia in Blender (Cycles). python3 scena.py foto t1 t2 … | python3 scena.py giro DA A CARTELLA"""
import bpy,bmesh,sys,json,math,os,numpy as np,cv2
from mathutils import Vector,Euler
QUI=os.path.dirname(os.path.abspath(__file__));T=lambda n:os.path.join(QUI,'t',n)
S=json.load(open(os.path.join(QUI,'tempi.json')));FPS=30
W,H=5.4,8.64;P=240
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
cl=lambda x,a=0,b=1:min(b,max(a,x));es=lambda x:(lambda x:x*x*(3-2*x))(cl(x));mix=lambda a,b,k:a+(b-a)*k
def apri(s):
    # apertura del cartone: parte piano, arriva svelta e si assesta con un piccolo tremito (s = secondi dall'inizio)
    D=1.75
    return 0 if s<=0 else es(s/D) if s<D else 1+.03*math.exp(-4.5*(s-D))*math.sin(13*(s-D))
# ---------- materiali
def mat(nome,col=(.8,.8,.8),img=None,rug=.8,metal=0,carta=True,bump=.12,emis=0,alfa=False):
    m=bpy.data.materials.new(nome);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=rug;b.inputs['Metallic'].default_value=metal;b.inputs['Base Color'].default_value=(*col,1)
    if img:
        i=n.new('ShaderNodeTexImage');i.image=bpy.data.images.load(T(img),check_existing=True);i.extension='EXTEND'
        mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(.93,.91,.86,1);l.new(i.outputs['Alpha'],mx.inputs[0]);l.new(i.outputs['Color'],mx.inputs[7]);l.new(mx.outputs[2],b.inputs['Base Color'])
        if emis:l.new(mx.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emis
    if carta:
        z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=38;z.inputs['Detail'].default_value=6;c=n.new('ShaderNodeTexCoord');l.new(c.outputs['Object'],z.inputs['Vector']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;l.new(z.outputs['Fac'],u.inputs['Height']);l.new(u.outputs['Normal'],b.inputs['Normal'])
    return m
bianco=mat('bordo',(.9,.87,.8))
def ogg(nome,me,mm):
    o=bpy.data.objects.new(nome,me);sc.collection.objects.link(o)
    for m in mm:me.materials.append(m)
    return o
def vuoto(nome,loc=(0,0,0),pad=None):
    o=bpy.data.objects.new(nome,None);sc.collection.objects.link(o);o.location=loc;o.parent=pad;return o
def ritaglio(nome,png,alt,bordo=.045,sp=.035,pad=None,piega=True):
    """cartoncino sagomato: origine in basso al centro, disegno nel piano XZ rivolto a -Y"""
    i=cv2.imread(T(png),-1);h,w=i.shape[:2];s=alt/h;pd=int(bordo/s)+4
    a=cv2.copyMakeBorder(i[...,3],pd,pd,pd,pd,cv2.BORDER_CONSTANT);r=max(1,int(bordo/s));k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2);d=(cv2.dilate(a,k)>100).astype(np.uint8)
    if piega:d[h+pd:]=0
    cs,ge=cv2.findContours(d,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cu=bpy.data.curves.new(nome,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=sp/2;cu.bevel_depth=0
    for c in cs:
        if cv2.contourArea(c)<150:continue
        c=c[:,0].astype(np.float32)
        q=np.stack([np.convolve(np.r_[c[-3:,j],c[:,j],c[:3,j]],np.ones(7)/7,'valid') for j in(0,1)],1);q=cv2.approxPolyDP(q[:,None].astype(np.float32),.7,True)[:,0]
        if len(q)<4:continue
        sp_=cu.splines.new('POLY');sp_.points.add(len(q)-1);sp_.use_cyclic_u=True
        for p,(x,y) in zip(sp_.points,q):p.co=((x-pd-w/2)*s,(h+pd-y)*s,0,1)
    t=bpy.data.objects.new('_',cu);sc.collection.objects.link(t);dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(t.evaluated_get(dg));bpy.data.objects.remove(t)
    uv=me.uv_layers.new(name='u') if not me.uv_layers else me.uv_layers[0]
    for p in me.polygons:
        for q in p.loop_indices:
            v=me.vertices[me.loops[q].vertex_index].co;uv.data[q].uv=(v.x/(w*s)+.5,v.y/(h*s))
        p.material_index=0 if p.normal.z>.9 else 1;p.use_smooth=False
    me.materials.clear();o=ogg(nome,me,[mat(nome,img=png),bianco])
    for v in me.vertices:v.co=(v.co.x,-v.co.z,v.co.y)
    o.parent=pad;return o
def scatola(nome,x0,x1,y0,y1,z0,z1,mm,uvz=None):
    me=bpy.data.meshes.new(nome);v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)];me.from_pydata(v,[],f);o=ogg(nome,me,mm);uv=me.uv_layers.new(name='u')
    for p in me.polygons:
        for q in p.loop_indices:
            c=me.vertices[me.loops[q].vertex_index].co;uv.data[q].uv=((c.x-x0)/(x1-x0),(c.y-y0)/(y1-y0))
    return o
# ---------- libro. Cerniera: y=0,z=0. Pavimento verso -Y. Parete: cartone che da chiuso sta sopra il pavimento.
leg=mat('pag',img='pavimento.png',rug=.7);bl=mat('taglio',(.86,.81,.7),rug=.95)
n=bl.node_tree.nodes;l=bl.node_tree.links;w_=n.new('ShaderNodeTexWave');w_.bands_direction='Z';w_.inputs['Scale'].default_value=26;w_.inputs['Distortion'].default_value=.6;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],w_.inputs['Vector']);rp=n.new('ShaderNodeMapRange');rp.inputs[3].default_value=.45;rp.inputs[4].default_value=.86;l.new(w_.outputs['Fac'],rp.inputs[0]);mm=n.new('ShaderNodeMix');mm.data_type='RGBA';mm.inputs[6].default_value=(.42,.35,.26,1);mm.inputs[7].default_value=(.9,.85,.74,1);l.new(rp.outputs[0],mm.inputs[0]);l.new(mm.outputs[2],n['Principled BSDF'].inputs['Base Color'])
pagine=scatola('pagine',-W/2,W/2,-H,0,-.55,0,[bl,leg]);pagine.data.polygons[1].material_index=1
tela=mat('tela',(.055,.13,.115),rug=.75);scatola('sotto',-W/2-.1,W/2+.1,-H-.1,.12,-.67,-.55,[tela]);scatola('dorso',-W/2-.1,W/2+.1,.0,.14,-.67,.02,[tela])
cer=vuoto('cerniera');SP=.13
cop=scatola('coperta',-W/2-.1,W/2+.1,-H-.1,.02,.03,.03+SP,[tela,mat('cop',img='copertina.jpg',rug=.42,bump=.04)]);cop.data.polygons[1].material_index=1;cop.parent=cer
# parete interna: nel sistema del cartone chiuso guarda in giù (z=0.03). La costruisco nel piano XZ, poi la giro.
par=vuoto('par',(0,0,.02),cer);par.rotation_euler=(math.radians(90),0,0)  # da chiuso: XZ -> sdraiato verso -Y con la faccia in giù
me=bpy.data.meshes.new('parete');me.from_pydata([(-W/2,0,0),(W/2,0,0),(W/2,0,H),(-W/2,0,H)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='u')
for q,c in zip(range(4),((0,0),(1,0),(1,1),(0,1))):uv.data[q].uv=c
o=ogg('parete',me,[mat('parete',img='parete.png')]);o.parent=par
def app(png,alt,x,z,d,**k):
    o=ritaglio(png[:-4],png,alt,pad=par,piega=False,**k);o.location=(x,-d,z);return o
QX,QZ=.14,4.95
imp=ogg('impronta',bpy.data.meshes.new('i'),[mat('imp',(.86,.72,.47))]);imp.data.from_pydata([(-1.22,0,0),(1.22,0,0),(1.22,0,1.94),(-1.22,0,1.94)],[],[(0,1,2,3)]);imp.parent=par;imp.location=(QX,-.004,QZ+.08)
quadro=app('quadro.png',2.09,QX,QZ,.05,bordo=.02,sp=.07)
FX,FZ=-1.86,4.72
vano=app('vano.png',2.0,FX,FZ,.03,bordo=.03);vano.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.0
ante=[]
for s in(-1,1):
    e=vuoto('a',(FX+s*.56,-.075,FZ+.12),par);a=ritaglio('anta','anta.png',1.76,bordo=.0,sp=.03,pad=e,piega=False);a.location=(-s*.28,0,0);ante.append((e,s))
gan=app('gancio.png',.5,2.05,5.95,.03,bordo=.025);chi=app('chiave.png',1.35,2.05,4.98,.075,bordo=.03,sp=.03)
# ---------- sagome incernierate al pavimento
piedi=[]
def sag(png,alt,x,d):
    e=vuoto('p',(x,-d,.02));o=ritaglio(png[:-4],png,alt,pad=e);piedi.append(e);return e
sag('pianta.png',2.2,2.1,.6);sag('ada.png',3.75,-1.6,1.6);sag('blanka.png',3.6,1.45,1.7);sag('tobia.png',4.05,-.1,2.7)
sag('sgabello.png',1.6,-1.6,5.7);sag('spacco.png',2.15,1.35,5.9)
pan=ritaglio('panino','panino.png',.6,pad=piedi[4],piega=False);pan.location=(0,-.05,1.33)
# ---------- tavolo e intorno
tv=mat('tavolo',(.1,.05,.03),rug=.38,carta=False);n=tv.node_tree.nodes;l=tv.node_tree.links;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.12,1.6,1);l.new(tc.outputs['Object'],mp.inputs['Vector']);z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=2.2;z.inputs['Detail'].default_value=9;z.inputs['Distortion'].default_value=.7;l.new(mp.outputs[0],z.inputs['Vector']);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[0].color=(.035,.014,.007,1);r.color_ramp.elements[1].position=.72;r.color_ramp.elements[1].color=(.2,.088,.035,1);l.new(z.outputs['Fac'],r.inputs[0]);l.new(r.outputs[0],n['Principled BSDF'].inputs['Base Color']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.15;l.new(z.outputs['Fac'],u.inputs['Height']);l.new(u.outputs[0],n['Principled BSDF'].inputs['Normal'])
scatola('tavolo',-40,40,-24,30.5,-1.2,-.67,[tv])
def prim(f,nome,m,**k):
    b=bmesh.new();f(b,**k);me=bpy.data.meshes.new(nome);b.to_mesh(me);b.free();o=ogg(nome,me,[m]);[setattr(p,'use_smooth',True) for p in me.polygons];return o
ott=mat('ottone',(.83,.55,.2),rug=.22,metal=1,carta=False);man=mat('manico',(.05,.022,.012),rug=.25,carta=False)
vt=bpy.data.materials.new('vetro');vt.use_nodes=True;b=vt.node_tree.nodes['Principled BSDF'];b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.0;b.inputs['IOR'].default_value=1.12
# lente d'ingrandimento
bpy.ops.mesh.primitive_torus_add(major_radius=1.05,minor_radius=.09,major_segments=96,minor_segments=20,location=(3.95,-6.9,-.58));an=bpy.context.object;an.data.materials.append(ott);[setattr(p,'use_smooth',True) for p in an.data.polygons]
v=prim(bmesh.ops.create_cone,'lente',vt,cap_ends=True,segments=96,radius1=1.0,radius2=1.0,depth=.05);v.location=(3.95,-6.9,-.58)
m=prim(bmesh.ops.create_cone,'manico',man,cap_ends=True,segments=40,radius1=.15,radius2=.11,depth=2.3);m.rotation_euler=(math.radians(90),0,math.radians(28));dd=Vector((math.sin(math.radians(28)),-math.cos(math.radians(28)),0));m.location=Vector((3.95,-6.9,-.52))+dd*2.35
m=prim(bmesh.ops.create_cone,'gh',ott,cap_ends=True,segments=40,radius1=.13,radius2=.13,depth=.35);m.rotation_euler=(math.radians(90),0,math.radians(28));m.location=Vector((3.95,-6.9,-.55))+dd*1.18
# matita
mt=mat('mat',(.85,.55,.05),rug=.4,carta=False);m=prim(bmesh.ops.create_cone,'matita',mt,cap_ends=True,segments=6,radius1=.11,radius2=.11,depth=4.2);m.rotation_euler=(math.radians(90),0,math.radians(-14));m.location=(-3.9,-7.0,-.57)
m=prim(bmesh.ops.create_cone,'punta',mat('pt',(.8,.6,.38),carta=False),cap_ends=True,segments=24,radius1=.11,radius2=.015,depth=.4);m.rotation_euler=(math.radians(90),0,math.radians(-14));dd=Vector((math.sin(math.radians(-14)),-math.cos(math.radians(-14)),0));m.location=Vector((-3.9,-7.0,-.57))+dd*2.3
# fondo: stanza buia con luci sfocate
import random;random.seed(4);bk=[]
for k in range(34):
    c=random.choice(((1,.5,.16),(1,.68,.32),(1,.36,.1),(.4,.65,1)));m=bpy.data.materials.new('b');m.use_nodes=True;e=m.node_tree.nodes['Principled BSDF'];e.inputs['Base Color'].default_value=(0,0,0,1);e.inputs['Emission Color'].default_value=(*c,1);f=3+random.random()*9;e.inputs['Emission Strength'].default_value=f;bk.append((e,f));o=prim(bmesh.ops.create_icosphere,'bk',m,subdivisions=2,radius=.12+random.random()*.12);o.location=((random.random()-.5)*26,14+random.random()*9,-1+random.random()*13)
scatola('fondo',-60,60,30,31,-5,40,[mat('f',(.03,.018,.014),carta=False)])
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wb=wd.node_tree.nodes['Background'];wb.inputs[0].default_value=(.5,.42,.38,1)
def luce(tipo,loc,mira,col,**k):
    d=bpy.data.lights.new('l',tipo);d.color=col
    for a,b in k.items():setattr(d,a,b)
    o=bpy.data.objects.new('l',d);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
key=luce('AREA',(-6.5,-11,11.5),(0,-2.5,2.5),(1,.9,.74),size=2.0,energy=1);fill=luce('AREA',(8,-9,7),(0,-2,3),(1,.85,.7),size=7,energy=1);contro=luce('AREA',(4,8,11),(0,-2,2),(1,.6,.32),size=3,energy=1)
luna=luce('AREA',(-7,-3,11),(0,-2,3),(.32,.5,1),size=3,energy=1);torcia=luce('SPOT',(-2.6,-9,5.5),(0,0,5),(1,.93,.75),energy=1,spot_size=math.radians(20),spot_blend=.35,shadow_soft_size=.05)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.lens=50;cd.dof.use_dof=True;cd.dof.aperture_fstop=.26
# ---------- regia: tutto dipende da t
B0,B1,FINE=S['buio'],S['luce'],S['fine'];CH=S['chiudi']
def chiave_cam(t):
    # posizione, mira, fuoco(mm)
    A=(0,(1.6,-22.5,21.5),(0,-4.3,.1),80);C=lambda t,x=.0,z=9.6:(t,(x,-29.8,z),(0,-1.6,3.85),80)
    K=[A,(.45,(1.5,-22.8,20.8),(0,-4.2,.3),80),C(2.6,.9,10.2),C(B0,-.7,9.2),C(B1,-.7,9.2),(S['z1'],(.3,-15.5,7.2),(QX,0,5.75),80),(S['z2'],(.35,-15.0,7.2),(QX,0,5.75),80),C(S['z2']+1.1,.8,9.5),C(CH,-.4,9.2),(FINE,)+A[1:]]
    for a,b in zip(K,K[1:]):
        if t<=b[0]:break
    k=es((t-a[0])/(b[0]-a[0]));return [Vector(a[i]).lerp(Vector(b[i]),k) for i in(1,2)]+[mix(a[3],b[3],k)]
def stato(t):
    ap=apri(t-.3) if t<CH else 1-es((t-CH-.1)/(FINE-CH-.25));th=math.radians(90)*ap
    dopo=t>=mix(B0,B1,.66) and t<FINE-.35;buio=B0<=t<B1
    cer.rotation_euler=(-th,0,0)
    for k,e in enumerate(piedi):
        q=apri(t-.3-.05*k) if t<CH else ap
        e.rotation_euler=(math.radians(90)*(1-min(q,ap+.12)) ,0,0)
    quadro.hide_render=chi.hide_render=pan.hide_render=dopo
    for e,s in ante:e.rotation_euler=(0,0,s*math.radians(118) if dopo and t<CH+.2 else 0)
    chi.rotation_euler=(0,math.radians(2.2)*math.sin(t*2.3),0)
    g=1.0
    if B0<=t<B1:g=.0
    elif B1<=t<B1+.22:g=.35 if int((t-B1)*FPS)%4<2 else 1
    if B0-.32<t<B0:g=.45 if int((t-B0)*FPS)%5<2 else 1
    key.data.energy=2600*g;fill.data.energy=620*g;contro.data.energy=900*g+50;luna.data.energy=0 if g>0 else 46;wb.inputs[1].default_value=.17*g+.012
    for e,f in bk:e.inputs['Emission Strength'].default_value=f*(1 if g>0 else .16)
    u=(t-B0)/(B1-B0)
    torcia.data.energy=9000 if buio and .18<u<.62 else 0
    if buio:
        x=mix(-2.6,QX,es((u-.18)/.3))+.05*math.sin(t*31);z=mix(3.2,QZ+1.05,es((u-.18)/.3))+.06*math.cos(t*27);torcia.rotation_euler=(Vector((x,0,z))-torcia.location).to_track_quat('-Z','Y').to_euler()
    p,m,f=chiave_cam(t);p=p+Vector((.05*math.sin(t*.9),0,.04*math.sin(t*1.3)));cam.location=p;cam.rotation_euler=(m-p).to_track_quat('-Z','Y').to_euler();cd.lens=f
    fu=Vector((0,-2.2 if ap>.6 else -4,2.5 if ap>.6 else 0));cd.dof.focus_distance=(fu-p).dot((m-p).normalized()) if not S['z1']-.6<t<S['z2']+.4 else (m-p).length
r=sc.render;r.engine='CYCLES';cy=sc.cycles;cy.samples=int(os.environ.get('CAMP',48));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=5;cy.diffuse_bounces=3;cy.glossy_bounces=2;cy.transmission_bounces=4;cy.sample_clamp_indirect=4;cy.caustics_reflective=cy.caustics_refractive=False
r.use_persistent_data=True;s_=float(os.environ.get('SC',1));r.resolution_x=int(1080*s_);r.resolution_y=int(1920*s_);r.image_settings.file_format='JPEG';r.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast';sc.view_settings.exposure=.2
import time
def fai(t,f):
    q=time.time();stato(t);r.filepath=f;bpy.ops.render.render(write_still=True);print(f,round(time.time()-q,1),'s',flush=True)
if __name__=='__main__':
    if sys.argv[1]=='foto':
        for t in map(float,sys.argv[2:]):fai(t,f'{QUI}/s_{t:05.2f}.jpg')
    elif sys.argv[1]=='passo':
        k,passo,D=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];os.makedirs(D,exist_ok=True)
        for n in range(k,int(FINE*FPS),passo):fai(n/FPS,f'{D}/{n:05d}.jpg')
    else:
        a,b,D=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];os.makedirs(D,exist_ok=True)
        for n in range(a,min(b,int(FINE*FPS))):
            if not os.path.exists(f'{D}/{n:05d}.jpg'):fai(n/FPS,f'{D}/{n:05d}.jpg')
