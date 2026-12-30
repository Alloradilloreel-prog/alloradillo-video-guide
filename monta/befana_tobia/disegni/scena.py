"""LE TRE BEFANE – teatrino di carta in Blender (Cycles). python3 scena.py foto O|V t1 t2 … | python3 scena.py rendi O|V K N CARTELLA"""
import bpy,bmesh,sys,json,math,os,random,time,numpy as np,cv2
from mathutils import Vector
QUI=os.path.dirname(os.path.abspath(__file__));T=lambda n:os.path.join(QUI,'t',n+'.png')
J=json.load(open(os.path.join(QUI,'tempi.json')));BT,BC=J['battute'],J['bocche'];FPS=24
MODO,F=sys.argv[1],sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
cl=lambda x,a=0,b=1:min(b,max(a,x));mix=lambda a,b,k:a+(b-a)*k
def es(x):x=cl(x);return x*x*(3-2*x)
def rimb(x):  # arrivo elastico
    return 0 if x<=0 else 1+math.exp(-6*x)*math.sin(14*x-1.57) if x<1.2 else 1
# ---------- materiali
MAT={}
def mat(nome,col=(.8,.8,.8),img=None,rug=.82,bump=.10,emis=None,ef=0,metal=0,carta=True):
    k=(nome,img,emis)
    if k in MAT:return MAT[k]
    m=bpy.data.materials.new(nome);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=rug;b.inputs['Metallic'].default_value=metal;b.inputs['Base Color'].default_value=(*col,1);b.inputs['Specular IOR Level'].default_value=.25
    if img:
        i=n.new('ShaderNodeTexImage');i.name='IMG';i.image=bpy.data.images.load(T(img),check_existing=True);i.extension='EXTEND'
        x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(.90,.885,.84,1);l.new(i.outputs['Alpha'],x.inputs[0]);l.new(i.outputs['Color'],x.inputs[7]);l.new(x.outputs[2],b.inputs['Base Color'])
        if emis:
            e=n.new('ShaderNodeTexImage');e.image=bpy.data.images.load(T(emis),check_existing=True);e.extension='EXTEND';l.new(e.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=ef
        elif ef:l.new(x.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=ef
    if carta:
        c=n.new('ShaderNodeTexCoord');z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=60;z.inputs['Detail'].default_value=7;l.new(c.outputs['Object'],z.inputs['Vector']);u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.012;l.new(z.outputs['Fac'],u.inputs['Height']);l.new(u.outputs['Normal'],b.inputs['Normal'])
    MAT[k]=m;return m
bianco=mat('bordo',(.86,.84,.79))
COL=None
def coll(n):
    global COL;COL=bpy.data.collections.new(n);sc.collection.children.link(COL);return COL
def ogg(nome,me,mm):
    o=bpy.data.objects.new(nome,me);COL.objects.link(o)
    for m in mm:me.materials.append(m)
    return o
def vuoto(loc=(0,0,0),pad=None):
    o=bpy.data.objects.new('v',None);COL.objects.link(o);o.location=loc;o.parent=pad;return o
MC={}
def ritaglio(img,alt,bordo=.022,sp=.022,pad=None,loc=(0,0,0),emis=None,ef=0,lisc=5,tieni=None):
    """cartoncino sagomato, base in basso al centro, disegno verso -Y"""
    k=(img,alt,bordo,sp)
    if k in MC:me=MC[k]
    else:
        i=cv2.imread(T(img),-1);h,w=i.shape[:2];s=alt/h;r=max(1,int(bordo/s));pd=r+4
        if i.shape[2]==3:i=np.dstack([i,np.full(i.shape[:2],255,np.uint8)])
        a=cv2.copyMakeBorder(i[...,3],pd,pd,pd,pd,cv2.BORDER_CONSTANT);kk=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2);d=(cv2.dilate(a,kk)>100).astype(np.uint8)
        cs,_=cv2.findContours(d,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);cu=bpy.data.curves.new(img,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=sp/2
        for c in cs:
            if cv2.contourArea(c)<160:continue
            c=c[:,0].astype(np.float32);m=lisc//2
            q=np.stack([np.convolve(np.r_[c[-m:,j],c[:,j],c[:m,j]],np.ones(lisc)/lisc,'valid') for j in(0,1)],1);q=cv2.approxPolyDP(q[:,None].astype(np.float32),.8,True)[:,0]
            if len(q)<4:continue
            S=cu.splines.new('POLY');S.points.add(len(q)-1);S.use_cyclic_u=True
            for p,(x,y) in zip(S.points,q):p.co=((x-pd-w/2)*s,(h+pd-y)*s,0,1)
        t=bpy.data.objects.new('_',cu);sc.collection.objects.link(t);me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(t)
        uv=me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='u')
        for p in me.polygons:
            for q in p.loop_indices:
                v=me.vertices[me.loops[q].vertex_index].co;uv.data[q].uv=(v.x/(w*s)+.5,v.y/(h*s))
            p.material_index=0 if p.normal.z>.9 else 1;p.use_smooth=False
        for v in me.vertices:v.co=(v.co.x,-v.co.z,v.co.y)
        me.materials.clear();MC[k]=me
    me=me.copy();me.materials.clear();o=ogg(img,me,[mat(img,img=img,emis=emis,ef=ef),bianco]);o.parent=pad;o.location=loc;return o
def unico(o):  # materiale proprio (per cambiare bocca)
    m=o.data.materials[0].copy();o.data.materials[0]=m;return m.node_tree.nodes['IMG']
def scambia(nodo,img):
    i=bpy.data.images.load(T(img),check_existing=True)
    if nodo.image is not i:nodo.image=i
def scatola(x0,x1,y0,y1,z0,z1,m):
    me=bpy.data.meshes.new('b');v=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)];me.from_pydata(v,[],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)]);return ogg('b',me,[m])
def luce(tipo,loc,mira,col,energia,**k):
    d=bpy.data.lights.new('l',tipo);d.color=col;d.energy=energia
    for a,b in k.items():setattr(d,a,b)
    o=bpy.data.objects.new('l',d);COL.objects.link(o);o.location=loc;o.rotation_euler=(Vector(mira)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def suolo(x0,x1,y0,y1,seme=1):
    nx,ny=110,70;rng=np.random.default_rng(seme);g=cv2.GaussianBlur(rng.normal(size=(ny,nx)).astype(np.float32),(0,0),5);g/=np.abs(g).max();g2=cv2.GaussianBlur(rng.normal(size=(ny,nx)).astype(np.float32),(0,0),1.2);g2/=np.abs(g2).max()
    v=[(mix(x0,x1,i/(nx-1)),mix(y0,y1,j/(ny-1)),.045*g[j,i]+.012*g2[j,i]) for j in range(ny) for i in range(nx)];f=[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)]
    me=bpy.data.meshes.new('neve');me.from_pydata(v,[],f)
    for p in me.polygons:p.use_smooth=True
    return ogg('neve',me,[mat('neve',(.80,.85,.95),rug=.9,bump=.35)])
def fiocchi(n,box,seme,r=.018):
    random.seed(seme);L=[];m=mat('fiocco',(.95,.96,1),rug=.7,carta=False)
    b=bmesh.new();bmesh.ops.create_circle(b,cap_ends=True,segments=8,radius=1);me=bpy.data.meshes.new('f');b.to_mesh(me);b.free();me.materials.append(m)
    for _ in range(n):
        o=bpy.data.objects.new('f',me);COL.objects.link(o);q=r*random.uniform(.6,1.5);o.scale=(q,q,q);L.append((o,random.uniform(box[0],box[1]),random.uniform(box[2],box[3]),random.uniform(0,box[5]-box[4]),random.uniform(.35,.75),random.uniform(0,6.28)))
    def muovi(t):
        t=math.floor(t*12)/12;H=box[5]-box[4]
        for o,x,y,z,v,f in L:o.location=(x+.12*math.sin(t*1.3+f),y,box[4]+(z-t*v)%H);o.rotation_euler=(t*2.1+f,t*1.7+f*2,f)
    return muovi
def cielo(y,colA=(.012,.022,.085),colB=(.05,.09,.24),z0=-3,z1=16,X=30):
    me=bpy.data.meshes.new('c');me.from_pydata([(-X,y,z0),(X,y,z0),(X,y,z1),(-X,y,z1)],[],[(0,1,2,3)]);m=mat(f'cielo{y}',colA,rug=1);n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');l.new(g.outputs['Position'],s.inputs[0]);r=n.new('ShaderNodeMapRange');r.inputs[1].default_value=0;r.inputs[2].default_value=9;l.new(s.outputs['Z'],r.inputs[0]);x=n.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[6].default_value=(*colB,1);x.inputs[7].default_value=(*colA,1);l.new(r.outputs[0],x.inputs[0]);l.new(x.outputs[2],b.inputs['Base Color']);l.new(x.outputs[2],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.55
    return ogg('cielo',me,[m])
filo_m=mat('filo',(.55,.55,.6),carta=False)
def filo(x,y,z0,z1):return scatola(x-.004,x+.004,y-.004,y+.004,z0,z1,filo_m)
def astri(y,n,seme,zmin=4.2,zmax=9,X=9):
    random.seed(seme)
    for _ in range(n):
        x,z,a=random.uniform(-X,X),random.uniform(zmin,zmax),random.uniform(.14,.3);ritaglio('stella',a,bordo=.01,sp=.015,loc=(x,y,z),ef=1.6);filo(x,y,z+a,zmax+6)
def borgo(dy=0,luna=(3.1,2.6)):
    """paese sul mare, a strati di cartone"""
    cielo(13+dy);astri(12+dy,26,3)
    o=ritaglio('luna',2.0,bordo=.02,loc=(luna[0],12.4+dy,luna[1]+2.2),ef=1.25)
    ritaglio('paese',5.7,sp=.05,bordo=.03,loc=(1.0,7.6+dy,-1.15),ef=.62)
    ritaglio('dosso2',.8,loc=(0,6.4+dy,-.2));ritaglio('dosso1',.6,loc=(.6,5.2+dy,-.14))
TS=('chiusa','media','aperta');VR=F=='V';SX=.80 if VR else 1.12
class Befana:
    """figura intera di Andrea (Gemini 30/12): corpo unico con tre bocche, scarpe a parte"""
    def __init__(s,x,y,piedi):
        s.b=vuoto((x,y,0));s.c=vuoto((0,0,0),s.b);s.o=ritaglio('bf_corpo_0',1.74,pad=s.c,loc=(-.12,0,-.035),bordo=.018);s.n=unico(s.o);s.piedi=ritaglio(piedi,.37,pad=s.b,bordo=.010,loc=(.0,.035,0));s.x=x;s.y=y;s.f=x*3.7
    def posa(s,t,bocca=0,salto=0,occhi=None,ang=0,testa=0):
        scambia(s.n,f'bf_corpo_{bocca}');s.c.rotation_euler=(0,math.radians(1.0*math.sin(t*2.1+s.f)+ang+testa*.35),0);s.b.location.z=salto;s.c.scale=(1,1,1+.010*math.sin(t*2.6+s.f))
class Busto:
    def __init__(s,base,alt,loc,var=True):
        s.o=ritaglio(base+'_0' if var else base,alt,loc=loc,bordo=.014,sp=.02);s.n=unico(s.o);s.base=base;s.var=var;s.l=loc
    def posa(s,t,bocca=0,ang=0,dz=0,faccia=None):
        scambia(s.n,faccia or (f'{s.base}_{bocca}' if s.var else s.base));s.o.rotation_euler=(0,math.radians(.9*math.sin(t*1.9)+ang),0);s.o.location=(s.l[0],s.l[1],s.l[2]+dz+.008*math.sin(t*2.4)+.012*(bocca>0))
def bocca(k,t):
    a,b=BT[k]
    if not a<=t<b:return 0
    q=BC[k];return q[min(len(q)-1,int((t-a)*12))]
def parla(t,*ks):return max(bocca(k,t) for k in ks)
SCENE={}
# =============== SET A: fuori dalla porta, tre Befane davanti al paese
A=coll('A');borgo();suolo(-9,9,-7,8,2)
ritaglio('lampione',2.7,loc=(-2.05,1.5,-.05),emis='lampione_l',ef=5)
BEF=[Befana(-SX,-.14 if VR else 0,'piedi_nuovi_a'),Befana(0,-.05,'piedi_rotti'),Befana(SX,.05 if VR else 0,'piedi_nuovi_a')]
ritaglio('cartellino',.125,pad=BEF[2].b,bordo=.008,sp=.012,loc=(.30,-.03,.05))
dossoA=ritaglio('dosso3',.58,loc=(-.9,-.62,-.075));dossoB=ritaglio('dosso1',.5,loc=(.7,2.6,-.08))
sacco=ritaglio('sacco',.62,loc=(1.7,-.35,0));DOL=[ritaglio(('car_0','car_1','car_2','car_3','bastoncino')[i%5],.13 if i%5<4 else .3,bordo=.008,sp=.018) for i in range(16)]
STI=ritaglio('stipite_'+F,1.0,sp=.03,bordo=.0,loc=(0,-9,0));spA=ritaglio('spacco_sed',.78,loc=(0,-.5,0));nevA=fiocchi(230,(-4.5,4.5,-2.6,6,0,5.2),5)
luce('AREA',(3.4,7.5,6.2),(0,0,.8),(.42,.58,1),520,size=3.2);luce('AREA',(-1.4,-4.6,2.7),(0,0,.8),(1,.70,.40),105,size=1.3);luce('AREA',(5,-4,4.5),(0,0,1),(.45,.58,1),70,size=4);luce('POINT',(-2.05,1.3,2.25),(0,0,0),(1,.72,.38),34,shadow_soft_size=.12)
# =============== SET B: la porta di casa
B=coll('B');cielo(6);FA=ritaglio('facciata',4.67,bordo=.01,sp=.09,loc=(0.1,1.2,0),emis='facciata_l',ef=1.3);ritaglio('neve_tetto',1.07,loc=(.1,.98,3.92),sp=.12)
I=ritaglio('interno',2.9,bordo=.0,loc=(.1,3.1,0));scatola(-2,2.2,1.25,3.2,-.06,-.01,mat('pavint',(.42,.22,.10)))
porta=vuoto((-.47+.1-.0+.0,1.26,0));PO=ritaglio('porta',2.42,bordo=.0,sp=.05,pad=porta,loc=(.58,0,0))
suolo(-7,7,-4,1.15,7);ritaglio('dosso3',.42,loc=(-1.0,.55,-.12))
adaB=ritaglio('ada_fr',1.62,loc=(.12,1.0,.02));tobB=ritaglio('tobia_fr',1.78,loc=(-1.05,.35,.0));blaB=ritaglio('blanka_tq',1.72,loc=(1.35,.4,.0));spB=ritaglio('spacco_tq',.78,loc=(.62,-.15,0))
nevB=fiocchi(150,(-3.6,3.6,-2.6,.9,0,4.6),9)
luce('AREA',(.1,2.7,2.3),(.1,1,1.1),(1,.62,.28),120,size=1.0);luce('AREA',(-3.2,-3.6,4.6),(0,.8,1.2),(.45,.60,1),190,size=2.6);luce('AREA',(3.2,-3.4,2.4),(0,1,1),(1,.72,.46),66,size=1.6);luce('POINT',(.1,.75,2.72),(0,0,0),(1,.70,.34),22,shadow_soft_size=.1)
# =============== SET C: primi piani (busti) davanti alla facciata o al paese
C=coll('C');borgo(1.5);suolo(-9,9,-3,9,4);ritaglio('lampione',2.9,loc=(-1.25,2.6,-.4),emis='lampione_l',ef=5)
tob=Busto('tobia_v1',1.18,(0,0,0));bla=Busto('blanka_v1',.98,(0,0,0));bla2=Busto('blanka_v2',.98,(0,0,0),False);tobs=Busto('tobia_v4',1.18,(0,0,0),False)
bf=[Busto('vi',1.16,(q*.92,.02*abs(q),-.10)) for q in(-1,0,1)];bfs=Busto('vi',1.16,(0,0,-.10));bfr=Busto('bfv3',1.0,(0,0,0));TUTTI=[tob.o,bla.o,bla2.o,tobs.o,bfs.o,bfr.o]+[q.o for q in bf]
nevC=fiocchi(150,(-2.4,2.4,-1.2,5,-.4,2.6),12,.012)
luce('AREA',(2.6,3.2,3.2),(0,0,.6),(.42,.58,1),160,size=1.8);luce('AREA',(-1.5,-2.8,1.5),(0,0,.55),(1,.74,.46),46,size=1.1);luce('AREA',(2.4,-2.6,1.8),(0,0,.6),(.50,.62,1),18,size=2)
# =============== SET D: Ada sulla soglia, primo piano
D=coll('D');ritaglio('interno',3.0,bordo=0,loc=(.2,2.0,-1.0));ritaglio('facciata',4.67,bordo=.01,sp=.09,loc=(0.02,.55,-1.02),emis='facciata_l',ef=1.2)
ada=Busto('ada_v2',.92,(0,0,.12));ada4=Busto('ada_v4',.92,(0,0,.12));tobD=ritaglio('tobia_v1_0',1.10,loc=(.60,.12,-.14),bordo=.014);adaD=Busto('ada_v2',.92,(-.42,0,-.12))
nevD=fiocchi(90,(-2,2,-1.4,.4,-.3,2.2),21,.011)
luce('AREA',(.2,1.5,1.9),(0,0,.6),(1,.60,.27),70,size=.8);luce('AREA',(-1.8,-2.6,1.9),(0,0,.6),(1,.80,.60),52,size=1.4);luce('AREA',(2.2,-2.2,2.2),(0,0,.6),(.45,.6,1),42,size=1.8)
# =============== SET E: la pasticceria svuotata
E=coll('E');cielo(9);astri(8.5,16,8,zmin=3.8);ritaglio('luna',1.7,bordo=.02,loc=(2.6,8.7,5.0),ef=1.25);ritaglio('paese',6.6,sp=.05,bordo=.03,loc=(-1.0,5.4,-1.3),ef=.62)
ritaglio('pasticceria',3.0,sp=.10,loc=(0,1.6,0),emis='pasticceria_l',ef=.45);suolo(-8,8,-4,4,11);ritaglio('dosso3',.42,loc=(1.2,-1.35,-.16));ritaglio('lampione',2.6,loc=(2.05,.9,-.03),emis='lampione_l',ef=5)
bE=[Befana(0,-.35,'piedi_nuovi_a'),Befana(0,-.15,'piedi_nuovi_a')]
nevE=fiocchi(210,(-4,4,-2.6,4,0,5.6),17)
luce('AREA',(-3.5,5.5,6.5),(0,1,1),(.42,.58,1),420,size=3);luce('AREA',(0,.4,1.5),(0,-3,0),(1,.72,.38),60,size=1.6);luce('AREA',(3.5,-4.2,3.6),(0,1,1.2),(.62,.70,1),150,size=3);luce('POINT',(2.05,.7,2.15),(0,0,0),(1,.72,.38),30,shadow_soft_size=.12)
# =============== SET F: cielo, luna gigante, volo
Fc=coll('F');cielo(9,colA=(.008,.014,.06),colB=(.06,.11,.30),z0=-4,z1=14);astri(8,30,5,zmin=.6,zmax=7.5,X=8);LU=ritaglio('luna',5.0,bordo=.03,loc=(.4,7,.55),ef=1.0)
NU=[(ritaglio('nuv1',.95,loc=(-2.4,5.2,1.1)),-2.4,.10),(ritaglio('nuv2',.8,loc=(2.6,5.8,2.9)),2.6,-.07),(ritaglio('nuv1',.75,loc=(2.5,1.4,.55)),2.5,.16),(ritaglio('nuv2',.9,loc=(-2.5,1.8,2.6)),-2.5,.12)]
ritaglio('paese',5.6,sp=.05,bordo=.02,loc=(-.2,4.6,-4.55),ef=.62)
vo=vuoto((0,0,0));VB=ritaglio('bf_volo',1.5,pad=vo,loc=(0,0,-.80),bordo=.018)
nevF=fiocchi(170,(-4,4,-1.5,6,-2,5),33)
luce('AREA',(1.2,5.5,4.6),(0,0,.6),(.60,.72,1),260,size=3);luce('AREA',(-2.6,-4.4,2.6),(0,0,.6),(1,.80,.58),150,size=2.2);luce('AREA',(3,-3,-1.5),(0,0,.4),(1,.65,.36),30,size=2)
# =============== SET G: la scarpa nuova, vicinissima
G=coll('G');cielo(9.1,colA=(.008,.014,.06),colB=(.06,.11,.30),z0=-4,z1=14);ritaglio('luna',4.2,bordo=.03,loc=(.1,6,-1.35),ef=.9);astri(7,14,15,zmin=-1.5,zmax=4,X=5);G1=ritaglio('scarpa_fin_a',1.0,loc=(0,0,0),bordo=.02,sp=.05);G2=ritaglio('scarpa_mix',1.0,loc=(0,0,0),bordo=.02,sp=.05)
random.seed(9);SCH=[(scatola(-.02,.02,-.004,.004,-.014,.014,mat('scheggia',(.62,.33,.06))),random.uniform(-1,1),random.uniform(.2,1.4),random.uniform(-.8,.2)) for _ in range(12)]
nevG=fiocchi(80,(-2,2,-.6,4,-1.2,2.4),41,.012)
luce('AREA',(-1.7,-2.6,2.2),(0,0,.4),(1,.82,.6),62,size=1.2);luce('AREA',(1.6,2.4,2.4),(0,0,.4),(.5,.65,1),90,size=1.4)
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;wb=wd.node_tree.nodes['Background'];wb.inputs[0].default_value=(.16,.22,.42,1);wb.inputs[1].default_value=.42
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);sc.collection.objects.link(cam);sc.camera=cam;cd.sensor_width=36;cd.lens=50;cd.dof.use_dof=True;cd.clip_end=100
def riprendi(mira,O,V,az=0,el=4,fuoco=None,fs=.42):
    """O = larghezza inquadrata nel formato orizzontale, V = altezza inquadrata nel verticale. az/el in gradi."""
    d=(O if F=='O' else V)*cd.lens/36;a,e=math.radians(az),math.radians(el);m=Vector(mira);p=m+Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*d
    p.z=max(p.z,.12) if mostra not in('F','G') else p.z
    cam.location=p;cam.rotation_euler=(m-p).to_track_quat('-Z','Y').to_euler();cd.dof.focus_distance=((Vector(fuoco) if fuoco else m)-p).dot((m-p).normalized());cd.dof.aperture_fstop=fs*(d/3)**.6
VR=F=='V'
def nascondi(L,si):
    for o in L:o.hide_render=si
def vedi(n):
    global mostra;mostra=n
    for c in(A,B,C,D,E,Fc,G):c.hide_render=c.name!=n
    wb.inputs[1].default_value={'A':.34,'B':.40,'C':.34,'D':.34,'E':.42,'F':.42,'G':.45}[n]
mostra='A'
TAGLI=[0,6.8,10.5,17.0,18.95,21.5,23.0,24.3,26.1,32.75,34.9,43.9,46.7,48.0,50.3,52.4,56.2,58.8,61.2,63.7,72.7,75.2]
def presa(tt):
    """riprese nuove, chieste dal giudice: 80-83.4 apertura vista dalla porta; 84-86.2 Tobia guarda giù"""
    t=math.floor(tt*12+1e-6)/12
    if tt<83.5:
        vedi('A');nevA(tt-80);s=tt-80;u=cl(s/3.4);nascondi([sacco,spA,*DOL],True);STI.hide_render=False;dossoA.hide_render=False;q=.56 if VR else 1.0
        for i,b in enumerate(BEF):
            b.b.location.x=(i-1)*q;b.b.location.y=(-.16,0,.14)[i];b.posa(t,salto=.03*max(0,math.sin((s*1.1+i*.9)*3.1))*(s>.9))
        riprendi((-.05 if VR else -.08,0,mix(1.04,1.10,es(u)) if VR else mix(1.20,1.16,es(u))),mix(3.45,3.1,es(u)),mix(3.15,2.90,es(u)),az=0,el=0,fs=.62)
        # lo stipite sta sempre ai bordi dell'inquadratura, a un metro e mezzo dalla macchina
        p=cam.location;k=1.5;w,h=(k*36/cd.lens,k*36/cd.lens*9/16) if F=='O' else (k*36/cd.lens*9/16,k*36/cd.lens);H2=(1080 if F=='O' else 1920);z=h*(H2+120)/H2;STI.scale=(z,1,z);STI.location=(p.x,p.y+k,p.z-z/2)
    else:
        vedi('C');nevC(tt-84);nascondi(TUTTI,True);tob.o.hide_render=False;s=tt-84;u=cl(s/2.2);g=es(cl((s-.75)/.35));tob.posa(t,faccia='tobia_v1_giu' if s>.85 else 'tobia_v1_0',ang=3.5*g,dz=-.07*g);riprendi((0,0,.75 if not VR else mix(.82,.74,g)),mix(1.7,1.42,es(u)),mix(1.55,1.38,es(u)),az=2,el=0,fs=.5)
def stato(tt):
    if tt>=79:return presa(tt)
    n=max(i for i,q in enumerate(TAGLI) if tt>=q);t0,t1=TAGLI[n],TAGLI[min(n+1,len(TAGLI)-1)];u=cl((tt-t0)/(t1-t0));t=math.floor(tt*12+1e-6)/12;s=tt-t0
    if n in(0,3+1,5,6,7,10,12,13,14,15,16):
        vedi('A');nevA(tt);nascondi([sacco,spA,*DOL],n!=15);dossoA.hide_render=n in(10,15);STI.hide_render=True;[b.posa(t) for b in BEF]
        for b in BEF:b.b.location.x=b.x;b.b.location.y=b.y;b.b.rotation_euler=(0,0,0)
    if n==0:
        for i,b in enumerate(BEF):b.posa(t,testa=3*math.sin(t*1.3+i*2))
        riprendi((-.10,0,mix(1.12,1.08,es(u)) if not VR else mix(1.55,1.45,es(u))),mix(3.55,3.2,es(u)),mix(4.9,4.5,es(u)),az=mix(-5,3,u),el=1.5)
    elif n==1:
        vedi('D');nevD(tt);nascondi([ada4.o,tobD,adaD.o],True);ada.o.hide_render=False;ada.posa(t,parla(t,'ada1'),ang=1.5*math.sin(t));k=rimb(s*1.6);ada.o.location.x=mix(-.55,0,k)
        riprendi((0,0,.68 if not VR else .86),mix(1.75,1.5,es(u)),mix(1.5,1.42,es(u)),az=mix(6,1,u),el=0,fs=.5)
    elif n==2:
        vedi('E');nevE(tt)
        for i,b in enumerate(bE):
            x=-3.6+(t-(12.9+i*.55))*2.3;b.b.location.x=x;b.posa(t,ang=7+5*math.sin(t*9+i),salto=.10*abs(math.sin(t*9+i)))
        k=es(cl(s/2.3));riprendi((mix(-.6,0,k),1.2,mix(4.0 if not VR else 4.6,1.45,k)),mix(5.0,4.3,k),mix(6.0,4.9,k),az=mix(-7,4,u),el=mix(-2,3,k),fuoco=(0,1.5,1.4),fs=.6)
    elif n==3:
        vedi('C');nevC(tt);nascondi(TUTTI,True);bla.o.hide_render=False;bla.posa(t,parla(t,'bla1'),ang=2*math.sin(t*2.2));riprendi((0,0,.63 if not VR else .76),mix(1.62,1.5,u),mix(1.5,1.42,u),az=mix(-4,2,u),el=0,fs=.5)
    elif n==4:
        vedi('C');nevC(tt);nascondi(TUTTI,True);nascondi([q.o for q in bf],False);x=0
        for b,k,e in((bf[1],'io1',0),(bf[0],'io2',-.92),(bf[2],'io3',.92)):
            a=BT[k][0];on=a-.04<=t<a+.55;b.posa(t+e*3,faccia='vi_2' if on else 'vi_0',dz=.11*max(0,math.sin(cl((t-a)/.40)*math.pi)));x=e if tt>=a-.04 else x
        if VR:riprendi((x,0,.72),1,1.5,az=0,el=0,fs=.45)
        else:riprendi((0,0,.60),mix(2.95,2.8,u),1,az=mix(2,-2,u),el=0,fs=.6)
    elif n==5:riprendi((.04,-.1,.86),mix(1.55,1.3,u),mix(1.45,1.25,u),az=mix(-12,-5,u),el=2,fs=.5)
    elif n==6:riprendi((mix(-.38,-.44,u),-.12,mix(1.20,.56,es(u*1.3))),mix(1.2,1.1,u),mix(1.25,1.15,u),az=6,el=2,fs=.5)
    elif n==7:
        vedi('C');nevC(tt);nascondi(TUTTI,True);nascondi([q.o for q in bf],False);[q.posa(t+i) for i,q in enumerate(bf)]
        x=mix(-.92,.92,es(cl(s/1.35)));riprendi((x,0,.60 if not VR else .70),mix(1.45,1.38,u),mix(1.5,1.42,u),az=0,el=0,fs=.45)
    elif n==8:
        vedi('D');nevD(tt);nascondi([ada4.o,ada.o],True);nascondi([tobD,adaD.o],False);adaD.posa(t,parla(t,'ada2'),ang=1.6*math.sin(t*1.7));tobD.rotation_euler=(0,math.radians(1.2*math.sin(t*1.1)),0)
        if VR:riprendi((mix(-.42,.60,es(cl((s-4.0)/1.5))),0,mix(.62,.60,u)),1,mix(1.5,1.42,u),az=mix(4,-2,u),el=0,fs=.6)
        else:riprendi((.10,0,.54),mix(2.05,1.85,es(u)),1,az=mix(4,-3,u),el=0,fs=.6)
    elif n==9:
        vedi('C');nevC(tt);nascondi(TUTTI,True);tobs.o.hide_render=False;k=es(cl((s-.7)/.8));tobs.posa(t,ang=mix(0,9,k),dz=-.05*k);riprendi((mix(0,.02,k),0,mix(.74,.68,k) if not VR else mix(.84,.76,k)),mix(1.75,1.45,es(u)),mix(1.6,1.4,es(u)),az=-3,el=0,fs=.5)
    elif n==10:
        k=es(cl((s-.45)/3.35));x=mix(-SX,SX+(.12 if VR else 0),k);FU=lambda:(x,mix(BEF[0].y,BEF[2].y,k)-.02,.15) if q<.5 else None;q=es(cl((s-3.95)/1.0))
        # i piedi pestano la neve, uno alla volta
        for i,b in enumerate(BEF):b.piedi.rotation_euler=(0,math.radians(2.5*math.sin(t*5+i*2)) if q<.5 else math.radians(1.2*math.sin(t*3+i)),0)
        riprendi((mix(x,0,q),-.1,mix(.17,.20 if not VR else .62,q)),mix(1.15,3.05,q),mix(1.05 if VR else 1,5.35*.62,q),az=mix(mix(-7,5,k),0,q),el=mix(5,3,q),fuoco=FU(),fs=mix(.6,1.1,q))
        if VR and q>0:riprendi((mix(x,-.06,q),-.1,mix(.20,.80,q)),1,mix(1.12,4.3,q),az=mix(mix(-6,5,k),0,q),el=mix(5,3,q),fuoco=FU(),fs=mix(.6,1.2,q))
    elif n==11:
        vedi('C');nevC(tt);nascondi(TUTTI,True);tob.o.hide_render=False;tob.posa(t,parla(t,'tob1'),ang=1.2*math.sin(t*1.5));riprendi((0,0,.75 if not VR else .80),mix(1.65,1.5,u),mix(1.5,1.4,u),az=mix(3,0,u),el=0,fs=.5)
    elif n==12:
        vedi('C');nevC(tt);nascondi(TUTTI,True);q=bfs if s<.62 else bfr;q.o.hide_render=False;q.posa(t,0,faccia='vi_3' if s<.62 else None,dz=.05*max(0,math.sin(cl(s/.35)*math.pi)));riprendi((0,0,.62 if not VR else .72),mix(1.75,1.4,es(u*1.4)),mix(1.6,1.42,es(u*1.4)),az=0,el=0,fs=.45)
    elif n==13:
        for i in(0,2):BEF[i].posa(t,occhi='sorpresa' if s>.9 else None,testa=(8 if i==0 else -8)*es(cl((s-1.5)/.4)))
        riprendi((-.06,0,1.0 if not VR else 1.5),mix(3.1,2.95,u),mix(4.6,4.5,u),az=0,el=1.5)
    elif n==14:
        if s<.62:BEF[2].piedi.rotation_euler=(0,math.radians(3*math.sin(t*16)),0);riprendi((SX+(.17 if VR else .08),0,.20),mix(.95,.88,u),mix(1.15,1.08,u),az=4,el=4,fs=.5);dossoA.hide_render=True
        else:vedi('C');nevC(tt);nascondi(TUTTI,True);bfs.o.hide_render=False;bfs.posa(t,faccia='vi_3' if t<BT['lad1'][0] or t>BT['lad1'][1] else ('vi_1','vi_1','vi_3')[parla(t,'lad1')],ang=2.5*math.sin(t*3));riprendi((0,0,.62 if not VR else .72),mix(1.6,1.45,u),mix(1.55,1.45,u),az=4,el=0,fs=.5)
    elif n==15:
        for i,v in((0,-1),(2,1)):
            b=BEF[i];q=max(0,t-t0-.15-.1*i);b.b.location.x=b.x+v*(2.9*q*q*.9);b.posa(t,2,occhi='sorpresa',ang=v*14*cl(q*3),salto=.15*abs(math.sin(q*11)))
        q=max(0,t-t0-.65);z=max(0,.62-4.9*q*q) if q<.356 else .07*max(0,math.sin(cl((q-.356)/.3)*math.pi));sacco.location=(.80 if not VR else .66,-.5,z);sacco.hide_render=q<=0 and t-t0<.65;sacco.scale=(1,1,1);sacco.rotation_euler=(0,math.radians(78*es(cl((q-.356)/.3))),0)
        random.seed(2)
        for i,o in enumerate(DOL):
            a,r,g=random.uniform(-.5,2.6),random.uniform(.5,1.5),random.uniform(-40,40);w=max(0,q-.5-i*.03);h=max(0,1.7*w-3.4*w*w);k=cl(w/.62);o.hide_render=w<=0;o.location=((.95 if not VR else .72)+math.cos(a)*r*k*(.75 if not VR else .5)-.35*k,-.55-abs(math.sin(a))*r*.45*k,.035+h);o.rotation_euler=(math.radians(-70*k if h<=0 else 0),math.radians(g+300*k*(1-k)),0)
        w=max(0,t-t0-2.0);spA.hide_render=w<=0;spA.location=(mix(-2.6,.55,rimb(w*1.25)) if w<1.2 else .55,-.72,.09*abs(math.sin(w*13))*(w<.75));BEF[1].posa(t,1 if s>2.6 else 0)
        riprendi((.15 if not VR else .22,-.2,mix(.98,.86,es(u)) if not VR else mix(1.3,.95,es(u))),mix(3.4,3.05,es(u)),mix(4.0,3.4,es(u)),az=0,el=mix(2,6,es(u)),fs=.7)
    elif n==16:
        vedi('C');nevC(tt);nascondi(TUTTI,True);bfr.o.hide_render=False;bfr.posa(t,parla(t,'bef1'),ang=-4*es(cl((s-1.9)/.4)),dz=-.03*es(cl((s-1.9)/.4)));riprendi((0,0,.62 if not VR else .72),mix(1.6,1.45,u),mix(1.55,1.45,u),az=mix(-3,2,u),el=0,fs=.45)
    elif n==17:
        vedi('B');nevB(tt);porta.rotation_euler=(0,0,math.radians(100));tobB.rotation_euler=(0,math.radians(.8*math.sin(t*5)*(s>.8)),0);riprendi((-1.05,.35,mix(.62,.16,es(cl(s/.95)))),mix(1.5,.86,es(cl(s/.95))),mix(1.6,.95,es(cl(s/.95))),az=mix(10,4,u),el=mix(1,6,u),fs=.55)
    elif n==18:
        vedi('C');nevC(tt);nascondi(TUTTI,True);tob.o.hide_render=False;tob.posa(t,parla(t,'tob5'),ang=1.2*math.sin(t*1.5)-2*es(cl((s-1.5)/.3)));riprendi((0,0,.75 if not VR else .80),1.5,1.42,az=mix(-3,0,u),el=0,fs=.5)
    elif n==19:
        vedi('F');nevF(tt)
        for o,x,v in NU:o.location.x=x+v*s
        k=cl(s/7.2);x=mix(-3.6 if not VR else -2.7,.30 if not VR else .1,1-(1-k)**2.2);z=.62+.42*math.sin(k*3.1)+.05*math.sin(t*3.1);vo.location=(x,0,z);vo.rotation_euler=(0,math.radians(mix(-9,2,k)+1.6*math.sin(t*2.7)),0)
        q=es(cl((s-3.2)/3.6));riprendi((mix(0,x+.42 if not VR else x+.40,q),0,mix(1.15,z-.20,q) if not VR else mix(1.45,z-.22,q)),mix(4.7,2.6,q),mix(4.9,2.3,q),az=0,el=mix(-4,0,q),fs=.6)
    elif n==20:
        vedi('G');nevG(tt);r=s>=1.0;G1.hide_render=r;G2.hide_render=not r;w=max(0,t-t0-1.0);tr=(.6 if s<1 else 0)*math.sin(t*40)*cl(s-.35);k=rimb(w*2.2) if r else 1
        for o in(G1,G2):o.rotation_euler=(0,math.radians(-24+tr*2.2),0);o.location=(-.05,0,-.42);o.scale=(mix(.9,1,k),1,mix(.9,1,k))
        for o,a,b,c in SCH:o.hide_render=not r or w>.9;o.location=(.62+a*w*1.1,-.1+c*w,.12+b*w*1.5-2.6*w*w);o.rotation_euler=(w*9*a,w*7,w*8*b)
        riprendi((.12 if not VR else .16,0,.08),mix(1.95,1.8,u),mix(2.6,2.4,u),az=mix(4,0,u),el=0,fs=.6)
r=sc.render;r.engine='CYCLES';cy=sc.cycles;cy.samples=int(os.environ.get('CAMP',40));cy.use_adaptive_sampling=True;cy.adaptive_threshold=.03;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=1;cy.transmission_bounces=0;cy.sample_clamp_indirect=3;cy.caustics_reflective=cy.caustics_refractive=False
r.use_persistent_data=True;s_=float(os.environ.get('SC',1));r.resolution_x,r.resolution_y=[int(q*s_) for q in((1920,1080) if F=='O' else (1080,1920))];r.image_settings.file_format='JPEG';r.image_settings.quality=95;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.55
def fai(t,f):
    q=time.time();stato(t);r.filepath=f;bpy.ops.render.render(write_still=True);print(os.path.basename(f),round(time.time()-q,1),'s',flush=True)
FINE=TAGLI[-1]
if MODO=='foto':
    for t in map(float,sys.argv[3:]):fai(t,f'/tmp/bf_{F}_{t:05.2f}.jpg')
elif MODO=='rendi':
    # pezzo: numero (su n_ pezzi del film) oppure x0..x2 = un terzo delle riprese nuove
    q0,n_,dove=sys.argv[3],int(sys.argv[4]),sys.argv[5];os.makedirs(dove,exist_ok=True);tot=int(FINE*FPS)
    nuove=[*range(80*24,80*24+82),*range(84*24,84*24+53)]
    elenco=nuove[int(q0[1:])::3] if q0[0]=='x' else range(tot*int(q0)//n_,tot*(int(q0)+1)//n_)
    for q_ in elenco:
        if not os.path.exists(f'{dove}/{q_:05d}.jpg'):fai(q_/FPS,f'{dove}/{q_:05d}.jpg')
