"""Studio 3D «telecamera di sicurezza»: persone morbide (SDF), stanza, luci, render a scatti."""
import bpy, numpy as np, math, os
from mathutils import Vector
from skimage.measure import marching_cubes
def nuovo(W=432,H=768,camp=12):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=camp; s.cycles.use_denoising=True; s.cycles.max_bounces=3
    s.render.resolution_x=W; s.render.resolution_y=H; s.render.resolution_percentage=100; s.render.use_persistent_data=True
    s.view_settings.view_transform='Standard'; s.render.image_settings.file_format='PNG'; s.render.image_settings.compression=5
    return s
def amb(v): bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(v,v,v,1)
def mat(n,c,ru=.8,em=0):
    m=bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    c=(c,)*3 if not isinstance(c,(tuple,list)) else c
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=ru
    if em: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=em
    return m
def mesh(nome,v,f,m,liscio=False,uv=None):
    o=bpy.data.objects.get(nome); me=bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float,x)) for x in v] if len(v)<100 else v.tolist(),[],f if isinstance(f,list) else f.tolist())
    if liscio: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if uv:
        l=me.uv_layers.new()
        for i,u in enumerate(uv): l.data[i].uv=u
    me.update()
    if o: old=o.data; o.data=me; bpy.data.meshes.remove(old)
    else: o=bpy.data.objects.new(nome,me); bpy.context.collection.objects.link(o)
    o.data.materials.append(m); return o
def box(n,x0,x1,y0,y1,z0,z1,m):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    return mesh(n,v,[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]],m)
def telo(n,cx,y,cz,w,h,img,em=.0,ru=.6):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(img); i.name='img'
    t.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=ru
    return mesh(n,[(cx-w/2,y,cz-h/2),(cx+w/2,y,cz-h/2),(cx+w/2,y,cz+h/2),(cx-w/2,y,cz+h/2)],[[0,1,2,3]],m,uv=[(0,0),(1,0),(1,1),(0,1)])
def cambia(o,img):
    n=o.data.materials[0].node_tree.nodes['img']; n.image=bpy.data.images.load(img,check_existing=True)
def cornice(n,cx,y,cz,w,h,b,m,sp=.05):
    return [box(n+'a',cx-w/2-b,cx+w/2+b,y-sp,y+.01,cz+h/2,cz+h/2+b,m),box(n+'b',cx-w/2-b,cx+w/2+b,y-sp,y+.01,cz-h/2-b,cz-h/2,m),
      box(n+'c',cx-w/2-b,cx-w/2,y-sp,y+.01,cz-h/2,cz+h/2,m),box(n+'d',cx+w/2,cx+w/2+b,y-sp,y+.01,cz-h/2,cz+h/2,m)]
def cam(pos,verso,mm=28):
    s=bpy.context.scene
    if not s.camera: c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); s.camera=o
    o=s.camera; o.location=pos; o.rotation_euler=(Vector(verso)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); o.data.lens=mm
def luce(n,tipo,pos,W,verso=None,dim=.1,ang=30):
    o=bpy.data.objects.get(n)
    if not o: l=bpy.data.lights.new(n,tipo); o=bpy.data.objects.new(n,l); bpy.context.collection.objects.link(o)
    l=o.data; l.energy=W; o.location=pos
    if tipo=='AREA': l.size=dim
    elif tipo!='SUN': l.shadow_soft_size=dim
    if tipo=='SPOT': l.spot_size=math.radians(ang); l.spot_blend=.35
    if verso is not None: o.rotation_euler=(Vector(verso)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    return o
# --- corpi: capsule coniche + ellissoidi con unione morbida
def solido(nome,pz,m,k=.035,passo=.016):
    P=[]
    for p in pz:
        if p[0]=='c': _,a,b,r1,r2=p; P+=[np.array(a)-r1,np.array(a)+r1,np.array(b)-r2,np.array(b)+r2]
        else: _,a,r,_R=p; R=max(r); P+=[np.array(a)-R,np.array(a)+R]
    lo=np.min(P,0)-.06; hi=np.max(P,0)+.06; ax=[np.arange(lo[i],hi[i],passo,dtype=np.float32) for i in range(3)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1); D=None
    for p in pz:
        if p[0]=='c':
            a=np.array(p[1],np.float32); b=np.array(p[2],np.float32); ba=b-a; h=np.clip(((G-a)@ba)/max(1e-6,float(ba@ba)),0,1); d=np.linalg.norm(G-a-h[...,None]*ba,axis=-1)-(p[3]+(p[4]-p[3])*h)
        else:
            q=G-np.array(p[1],np.float32); 
            if p[3] is not None: q=q@np.array(p[3],np.float32)
            r=np.array(p[2],np.float32); k0=np.linalg.norm(q/r,axis=-1); k1=np.linalg.norm(q/(r*r),axis=-1)+1e-6; d=k0*(k0-1)/k1
        if D is None: D=d
        else: h=np.clip(.5+.5*(d-D)/k,0,1); D=d+(D-d)*h-k*h*(1-h)
    v,f,_,_=marching_cubes(D,0.); return mesh(nome,v*passo+lo,f[:,::-1],m,True)
def rotz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def rotx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def roty(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def ik(a,b,l1,l2,piega):
    a,b,piega=map(lambda x:np.array(x,float),(a,b,piega)); d=b-a; L=np.linalg.norm(d); 
    if L>(l1+l2)*.998: b=a+d/L*(l1+l2)*.998; d=b-a; L=np.linalg.norm(d)
    x=(l1*l1-l2*l2+L*L)/(2*L); u=d/L; p=piega-u*(piega@u); p/=np.linalg.norm(p)+1e-9; return a+u*x+p*math.sqrt(max(0,l1*l1-x*x)),b
def persona(n,pos,dirz,mani,piedi,anca=.93,busto=0.,testa=(0,0),st=None,scala=1.,baffi=False,cappello=None,camice=False,bocca=0.):
    """dirz=0 guarda verso -y. mani/piedi in coordinate locali (x destra di chi guarda, y negativo = davanti)."""
    M=rotz(dirz)*scala; O=np.array([pos[0],pos[1],0.]); W=lambda p:tuple(M@np.array(p,float)+O)
    col=st; h=np.array([0,0,anca]); B=rotx(busto); T=lambda p:h+B@np.array(p,float)
    col_=T((0,0,.52)); H=B@rotz(testa[0])@rotx(testa[1]); C=col_+H@np.array([0,-.015,.17]); K=lambda p:C+H@np.array(p,float)
    RH=M/scala@H; g=[]; r=scala
    br=[]
    for s,mn in zip((-1,1),mani):
        sp=T((s*.185,0,.44)); el,po=ik(sp,mn,.29,.27,(s*.6,.5,-.5)); br+= [('c',W(sp),W(el),.062*r,.05*r),('c',W(el),W(po),.05*r,.038*r)]; g.append((el,po))
    tr=[('c',W(T((0,.0,.02))),W(T((0,0,.38))),.145*r,.165*r),('c',W(T((-.14,0,.43))),W(T((.14,0,.43))),.075*r,.075*r)]
    if camice: 
        for s in(-1,1): tr.append(('c',W(T((s*.07,0,.0))),W(np.array([s*.10,0,.42])),.155*r,.205*r))
    solido(n+'g',tr+br,col['g'],.05)
    ga=[];sc=[]
    for s,pi in zip((-1,1),piedi):
        a=h+np.array([s*.085,0,0]); kn,ca=ik(a,(pi[0],pi[1],pi[2]+.08),.44,.43,(s*.1,-1,.15)); ga+=[('c',W(a),W(kn),.092*r,.065*r),('c',W(kn),W(ca),.065*r,.05*r)]
        sc.append(('c',W((ca[0],ca[1]+.02,ca[2]-.03)),W((ca[0]+s*.02,ca[1]-.16,ca[2]-.045)),.05*r,.043*r))
    solido(n+'p',ga,col['p']); solido(n+'s',sc,col['s'],.01)
    vi=[('e',W(K((0,0,.03))),np.array([.078,.095,.108])*r,RH),('e',W(K((0,-.03,-.05))),np.array([.055,.06,.06])*r,RH),('c',W(T((0,0,.47))),W(K((0,.02,-.04))),.052*r,.05*r),
        ('e',W(K((0,-.1,.0))),np.array([.014,.024,.022])*r,RH),('e',W(K((-.08,.0,.0))),np.array([.013,.022,.03])*r,RH),('e',W(K((.08,.0,.0))),np.array([.013,.022,.03])*r,RH)]
    for s,(el,po) in zip((-1,1),g): d=(po-el)/np.linalg.norm(po-el); vi.append(('c',W(po+d*.01),W(po+d*.1),.036*r,.03*r))
    solido(n+'v',vi,col['v'],.018,.0115)
    for s in(-1,1): solido(n+'o%d'%s,[('e',W(K((s*.032,-.088,.03))),np.array([.013,.012,.006 if bocca>=0 else .012])*r,RH)],col['n'],.01,.004)
    solido(n+'b',[('e',W(K((0,-.088,-.055))),np.array([.02,.014,.006+.02*max(0,bocca)])*r,RH)],col['n'],.01,.004)
    if baffi: solido(n+'m',[('c',W(K((0,-.1,-.033))),W(K((s*.045,-.085,-.036))),.012*r,.006*r) for s in(-1,1)],col['n'],.01,.005)
    if cappello=='k': solido(n+'k',[('e',W(K((0,0,.095))),np.array([.098,.11,.055])*r,RH),('e',W(K((0,-.1,.07))),np.array([.07,.055,.012])*r,RH)],col['c'],.015,.009)
    elif cappello=='b': solido(n+'k',[('e',W(K((0,.02,.11))),np.array([.105,.12,.042])*r,RH),('e',W(K((0,-.09,.085))),np.array([.06,.05,.011])*r,RH)],col['c'],.015,.009)
    else: solido(n+'k',[('e',W(K((0,.03,.06))),np.array([.084,.088,.09])*r,RH)],col['n'],.01,.009)
def via(n):
    for o in list(bpy.data.objects):
        if o.name.startswith(n): bpy.data.objects.remove(o)
def scatta(p): bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True)
