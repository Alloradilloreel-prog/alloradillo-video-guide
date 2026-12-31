"""Diorama in miniatura: mattoni comuni (31/12/2026). bpy 5.2. Unita': 1 = altezza di un omino adulto circa 1.7"""
import bpy,math,random,os,sys
from mathutils import Vector
import numpy as np
import time; T0=time.time(); CONTA=[0]
OUT=os.environ.get('USCITA','/home/claude/lavoro/r3/'); os.makedirs(OUT,exist_ok=True)
def srgb(h):
    h=h.lstrip('#'); f=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4); return tuple(f(int(h[i:i+2],16)/255) for i in(0,2,4))+(1,)
def nuovo():
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); _C.clear()
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transmission_bounces=4; c.volume_bounces=0; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.sample_clamp_indirect=4; c.caustics_reflective=c.caustics_refractive=False
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.render.use_persistent_data=True; sc.view_settings.exposure=.45
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; return sc
def cielo(k,f=1.):
    b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=srgb(k); b.inputs[1].default_value=f
M={}
def mat(k,r=.55,metal=0,em=0,nome=None,legno=0,tess=0,alpha=1,coat=0,rum=0):
    key=(k,r,metal,em,legno,tess,alpha,coat,rum)
    if key in M: return M[key]
    m=bpy.data.materials.new(str(key)); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=srgb(k); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal
    if coat: b.inputs['Coat Weight'].default_value=coat
    if em: b.inputs['Emission Color'].default_value=srgb(k); b.inputs['Emission Strength'].default_value=em
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    tc=nt.nodes.new('ShaderNodeTexCoord')
    if legno:
        mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(legno*6,legno*.7,legno*6) if legno>0 else (-legno*.7,-legno*6,-legno*6); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=5; n.inputs['Distortion'].default_value=.6
        r_=nt.nodes.new('ShaderNodeValToRGB'); a=srgb(k); r_.color_ramp.elements[0].color=tuple(x*.45 for x in a[:3])+(1,); r_.color_ramp.elements[1].color=tuple(min(1,x*1.18) for x in a[:3])+(1,); r_.color_ramp.elements[0].position=.25; r_.color_ramp.elements[1].position=.62
        nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n.inputs['Vector']); nt.links.new(n.outputs[0],r_.inputs[0]); nt.links.new(r_.outputs[0],b.inputs['Base Color'])
    if tess or rum:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=tess or rum; n.inputs['Detail'].default_value=4; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35 if tess else .15; bp.inputs['Distance'].default_value=.02; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
        if tess:
            mx=nt.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.35; mx.inputs[1].default_value=srgb(k); n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=max(1.2,tess*.08); nt.links.new(tc.outputs['Object'],n2.inputs['Vector']); nt.links.new(n2.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],b.inputs['Base Color'])
    M[key]=m; return m
def img_mat(path,em=0,r=.6):
    m=bpy.data.materials.new(path); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(path)); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=r
    if em: nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    return m
def _fin(o,m,bev=0,seg=3,liscio=1,rot=None,par=None):
    o=o or bpy.context.object
    if m: o.data.materials.append(m if not isinstance(m,str) else mat(m))
    if rot: o.rotation_euler=[math.radians(a) for a in rot]
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='ANGLE'
    if liscio: 
        for p in o.data.polygons: p.use_smooth=True
        if bev: o.modifiers.new('n','WEIGHTED_NORMAL')
    if par: o.parent=par
    return o
import bmesh
_C={}
def _mesh(key,f):
    if key not in _C: bm=bmesh.new(); f(bm); me=bpy.data.meshes.new(str(key)); bm.to_mesh(me); bm.free(); _C[key]=me
    return _C[key].copy()
def _ob(me,loc):
    o=bpy.data.objects.new('o',me); o.location=loc; bpy.context.scene.collection.objects.link(o); return o
def _toro(bm,R,r,A=48,B=14):
    V=[[bm.verts.new(((R+r*math.cos(2*math.pi*j/B))*math.cos(2*math.pi*i/A),(R+r*math.cos(2*math.pi*j/B))*math.sin(2*math.pi*i/A),r*math.sin(2*math.pi*j/B))) for j in range(B)] for i in range(A)]
    for i in range(A):
        for j in range(B): bm.faces.new((V[i][j],V[(i+1)%A][j],V[(i+1)%A][(j+1)%B],V[i][(j+1)%B]))
def box(x,y,z,sx,sy,sz,m,bev=.02,rot=None,par=None):
    """centro x,y, base z"""
    sx,sy,sz=max(sx,1e-4),max(sy,1e-4),max(sz,1e-4); from mathutils import Matrix; o=_ob(_mesh(('b',round(sx,4),round(sy,4),round(sz,4)),lambda bm:bmesh.ops.create_cube(bm,size=1,matrix=Matrix.Diagonal((sx,sy,sz,1)))),(x,y,z+sz/2)); return _fin(o,m,min(bev,sx*.45,sy*.45,sz*.45),3,1,rot,par)
def cil(x,y,z,r,h,m,r2=None,bev=.01,rot=None,par=None,v=40):
    r2=r if r2 is None else r2; o=_ob(_mesh(('c',v,r,r2,h),lambda bm:bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=r,radius2=r2,depth=h)),(x,y,z+h/2)); return _fin(o,m,bev,2,1,rot,par)
def sfera(x,y,z,r,m,sc=(1,1,1),par=None,rot=None):
    o=_ob(_mesh(('s',r),lambda bm:bmesh.ops.create_uvsphere(bm,u_segments=32,v_segments=18,radius=r)),(x,y,z)); o.scale=sc; return _fin(o,m,0,0,1,rot,par)
def toro(x,y,z,R,r,m,rot=None,par=None): return _fin(_ob(_mesh(('t',R,r),lambda bm:_toro(bm,R,r)),(x,y,z)),m,0,0,1,rot,par)
def tornito(prof,x,y,z,m,par=None,n=40,rot=None):
    """solido di rotazione da [(r,z),...]"""
    V=[];F=[]
    for r,h in prof:
        for i in range(n): a=2*math.pi*i/n; V.append((r*math.cos(a),r*math.sin(a),h))
    for j in range(len(prof)-1):
        for i in range(n): F.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); me.update(); o=bpy.data.objects.new('t',me); bpy.context.scene.collection.objects.link(o); o.location=(x,y,z); return _fin(o,m,0,0,1,rot,par)
def tubo(P,r,m,par=None,ciclo=False,xyz=(0,0,0)):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=5; cu.use_fill_caps=True; s=cu.splines.new('BEZIER'); s.bezier_points.add(len(P)-1)
    for q,p in zip(s.bezier_points,P): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
    s.use_cyclic_u=ciclo; o=bpy.data.objects.new('c',cu); o.location=xyz; bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(m) if isinstance(m,str) else m)
    if par: o.parent=par
    return o
def estruso(P,sp,m,x=0,y=0,z=0,rot=None,bev=.02,par=None):
    """profilo nel piano xz [(x,z)], spessore lungo y"""
    n=len(P); V=[(a,-sp/2,b) for a,b in P]+[(a,sp/2,b) for a,b in P]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('e'); me.from_pydata(V,[],F); me.update(); 
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('e',me); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o); return _fin(o,m,bev,3,1,rot,par)
def scritta3(t,x,y,z,s,m,rot=(90,0,0),sp=.01,font=None,par=None,al='CENTER'):
    cu=bpy.data.curves.new('f','FONT'); cu.body=t; cu.size=s; cu.extrude=sp; cu.align_x=al; cu.align_y='CENTER'
    if font: cu.font=bpy.data.fonts.load(font)
    o=bpy.data.objects.new('f',cu); o.location=(x,y,z); o.rotation_euler=[math.radians(a) for a in rot]; bpy.context.scene.collection.objects.link(o); cu.materials.append(mat(m) if isinstance(m,str) else m)
    if par: o.parent=par
    return o
def vuoto(x=0,y=0,z=0,rot=0,s=1.): o=bpy.data.objects.new('v',None); o.location=(x,y,z); o.rotation_euler=(0,0,math.radians(rot)); o.scale=(s,s,s); bpy.context.scene.collection.objects.link(o); return o
def area(x,y,z,verso,dim,W,k='#ffffff'):
    l=bpy.data.lights.new('a','AREA'); l.energy=W; l.size=dim; l.color=srgb(k)[:3]; o=bpy.data.objects.new('a',l); o.location=(x,y,z); o.rotation_euler=(Vector(verso)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def punto(x,y,z,W,k='#ffd9a0',r=.1): l=bpy.data.lights.new('p','POINT'); l.energy=W; l.shadow_soft_size=r; l.color=srgb(k)[:3]; o=bpy.data.objects.new('p',l); o.location=(x,y,z); bpy.context.scene.collection.objects.link(o); return o
def spot(x,y,z,verso,W,ang=40,k='#ffffff',r=.1,sf=.3): l=bpy.data.lights.new('s','SPOT'); l.energy=W; l.spot_size=math.radians(ang); l.spot_blend=sf; l.shadow_soft_size=r; l.color=srgb(k)[:3]; o=bpy.data.objects.new('s',l); o.location=(x,y,z); o.rotation_euler=(Vector(verso)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def sole(rot,f,k='#fff1d6',ang=2): l=bpy.data.lights.new('s','SUN'); l.energy=f; l.angle=math.radians(ang); l.color=srgb(k)[:3]; o=bpy.data.objects.new('s',l); o.rotation_euler=[math.radians(a) for a in rot]; bpy.context.scene.collection.objects.link(o); return o
def camera(da,verso,mm=50,fst=None,fuoco=None):
    sc=bpy.context.scene; c=bpy.data.cameras.new('c'); c.lens=mm; o=bpy.data.objects.new('c',c); o.location=da; o.rotation_euler=(Vector(verso)-Vector(da)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); sc.camera=o
    if fst: c.dof.use_dof=True; c.dof.aperture_fstop=fst; c.dof.focus_distance=(Vector(fuoco or verso)-Vector(da)).length
    return o
# ------------------------------------------------- omini di legno
PELLE='#e2b184'
def omino(x,y,z=0,rot=0,s=1.,vest='#c8553d',vest2=None,cap='corti',capk='#3a2418',gonna=0,occhi=1,braccia=None,seduto=0,bimbo=0,cravatta=None,bocca='s',testa=(0,0),grem=None,baffi=0,cappello=None,ck='#5b4a3a'):
    """omino tornito: corpo a birillo, testa sferica. rot 0 = guarda verso -y. braccia=((x,y,z),(x,y,z)) mani"""
    p=vuoto(x,y,z,rot,s*(.68 if bimbo else 1)); m=mat(vest,.42,rum=30,coat=.25); m2=mat(vest2 or vest,.42,rum=30,coat=.25); sk=mat(PELLE,.42,rum=14,coat=.25)
    H=1.05
    if gonna: prof=[(0,0),(.36,0),(.385,.03),(.34,.3),(.235,.62),(.225,.7)]
    else: prof=[(0,0),(.26,0),(.285,.03),(.28,.25),(.262,.55),(.25,.68)]
    tornito(prof,0,0,0,m2,p); tornito([(prof[-1][0]+.003,.6 if not gonna else .62),(prof[-1][0]+.012,.66),(.24,.8),(.2,.95),(.12,1.03),(0,1.05)],0,0,0,m,p)
    cil(0,0,1.0,.075,.12,sk,par=p,bev=.005)
    h=vuoto(0,0,1.33); h.parent=p; h.rotation_euler=(math.radians(testa[0]),0,math.radians(testa[1])); sfera(0,0,0,.27,sk,(1,.97,1.04),h)
    cm=mat(capk,.5,rum=18,coat=.15)
    def cal(r,z0,sc=(1,1,1),dy=0,rx=0):   # calotta
        o=_ob(_mesh(('S',r),lambda bm:bmesh.ops.create_uvsphere(bm,u_segments=36,v_segments=20,radius=r)),(0,dy,0)); o.scale=sc
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<z0],context='VERTS'); bm.to_mesh(o.data); bm.free(); sl=o.modifiers.new('s','SOLIDIFY'); sl.thickness=.03; _fin(o,cm,0,0,1,(rx,0,0),h)
    if cap=='corti': cal(.29,.03,rx=-22,dy=.012)
    if cap=='nonno': cal(.285,-.02,rx=-58,dy=.02)
    if cap=='caschetto': cal(.3,.05,rx=-10,dy=.01); cal(.305,-.17,(1.0,.93,1),.06,-32)
    if cap=='chignon': cal(.29,.02,rx=-20,dy=.012); sfera(0,.2,.24,.12,cm,par=h)
    if cap=='lunghi': cal(.295,.06,rx=-14,dy=.01); sfera(0,.13,-.12,.25,cm,(1.05,.62,1.15),h)
    if cappello=='coppola': cil(0,-.03,.17,.31,.07,ck,.27,.03,par=h,rot=(8,0,0))
    if cappello=='kepi': cil(0,0,.14,.26,.15,ck,.3,.02,par=h); cil(0,-.12,.13,.24,.025,'#1d1a1a',par=h,rot=(12,0,0))
    if occhi:
        for q in(-1,1): 
            if occhi=='c': tubo([(q*.095-.04,-.257,.01),(q*.095,-.262,-.012),(q*.095+.04,-.257,.01)],.008,'#22160f',h)
            else: sfera(q*.095,-.25,.015,.027,mat('#17110d',.15),(1,.6,1.15),h)
        for q in(-1,1): sfera(q*.155,-.21,-.06,.035,mat('#df8a6d',.6),(1,.35,.8),h)
        c={'s':[(-.05,-.262,-.075),(0,-.264,-.098),(.05,-.262,-.075)],'n':[(-.04,-.262,-.09),(0,-.265,-.09),(.04,-.262,-.09)],'t':[(-.05,-.258,-.105),(0,-.262,-.085),(.05,-.258,-.105)]}
        if bocca=='o': sfera(0,-.255,-.09,.03,mat('#5a2018'),(1,.4,1.2),h)
        else: tubo(c[bocca],.0085,'#5a2018',h)
        sfera(0,-.275,-.03,.028,sk,par=h)
    if baffi: tubo([(-.1,-.258,-.075),(-.04,-.278,-.05),(0,-.278,-.058),(.04,-.278,-.05),(.1,-.258,-.075)],.02,cm,h)
    B=braccia if braccia is not None else ((-.33,-.05,.5),(.33,-.05,.5))
    for q,b in zip((-1,1),B):
        if not b: continue
        s0=(q*.19,0,.9); mid=((s0[0]+b[0])/2+q*.06,(s0[1]+b[1])/2+.03,(s0[2]+b[2])/2-.03); tubo([s0,mid,b],.058,m,p); sfera(*b,.07,sk,par=p)
    if cravatta: estruso([(-.03,0),(.03,0),(.045,-.24),(0,-.3),(-.045,-.24)],.015,cravatta,0,-.222,.98,(-10,0,0),.004,p)
    if grem: tornito([(.392,.06),(.352,.3),(.247,.62),(.262,.68),(.25,.8)],0,0,0,mat(grem,.7),p).scale=(.93,1.04,1)
    return p
# ------------------------------------------------- render
def rendi(nome,sp=48,W=2112,H=1188,prof=True):
    sc=bpy.context.scene; sc.cycles.samples=sp; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=int(os.environ.get('PC','100')); sc.render.image_settings.media_type='IMAGE'; sc.render.image_settings.file_format='PNG'
    if os.environ.get('SP'): sc.cycles.samples=int(os.environ['SP'])
    vl=bpy.context.view_layer; vl.use_pass_z=prof; im=sc.render.image_settings; f=OUT+nome
    im.color_mode='RGBA' if sc.render.film_transparent else 'RGB'
    bpy.ops.render.render(); R=bpy.data.images['Render Result']; R.save_render(f+'.png')
    if prof:
        im.media_type='MULTI_LAYER_IMAGE'; im.file_format='OPEN_EXR_MULTILAYER'; R.save_render(f+'.exr')
        import OpenEXR; e=OpenEXR.File(f+'.exr'); C=e.parts[0].channels if len(e.parts)==1 else {k:v for p in e.parts for k,v in p.channels.items()}
        k=[k for k in C if 'Depth' in k or k.endswith('.Z') or k=='Z'][0]; z=np.minimum(np.array(C[k].pixels),200).astype(np.float32); z=z if z.ndim==2 else z[...,0]; np.save(f+'.npy',__import__('cv2').resize(z,(480,270),interpolation=3).astype(np.float16)); os.remove(f+'.exr'); im.media_type='IMAGE'
    print('fatto',nome,round(__import__('time').time()-T0),flush=True)
def scatti(L,sp=28):
    """L=[(nome,da,verso,mm,fstop,prima)]: rende solo quelli chiesti in SOLO"""
    print('costruita',round(time.time()-T0),len(bpy.data.objects),flush=True)
    solo=os.environ.get('SOLO','').split(',') if os.environ.get('SOLO') else None
    for q in L:
        nome,da,verso,mm,fst=q[:5]; bo=q[6] if len(q)>6 else None; R=bpy.context.scene.render; R.use_border=bool(bo); R.use_crop_to_border=False
        if bo: R.border_min_x,R.border_min_y,R.border_max_x,R.border_max_y=bo
        if len(q)>5 and q[5]: q[5]()
        if solo and nome not in solo: continue
        if not solo and os.path.exists(OUT+nome+'.png') and not os.environ.get('RIFAI'): continue
        CONTA[0]+=1; k_,n_=map(int,os.environ.get('PARTE','0/1').split('/'))
        if (CONTA[0]-1)%n_!=k_: continue
        camera(da,verso,mm,fst); rendi(nome,sp,int(os.environ.get('LW','1920')),int(os.environ.get('LH','1080')),not bo)
