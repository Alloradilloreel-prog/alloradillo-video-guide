import sys,os; from studio import *; import math
FP=10; D=20.0
nuovo(432,768,10); amb(.012)
mu=mat('muro',.42,.9); pa=mat('pav',(.16,.16,.16),.35); zo=mat('zoc',.12); oro=mat('oro',.55,.35); ner=mat('ner',.03,.5); leg=mat('leg',.12,.5); cor=mat('corda',.2)
box('muro',-4,4,0,.2,0,4,mu); box('pav',-4,4,-6,0,-.1,0,pa); box('zoc',-4,4,-.03,0,0,.16,zo); box('muroS',-2.1,-1.9,-6,0,0,4,mu); 
box('porta',1.55,2.5,-.04,0,0,2.2,leg); cornice('pc',2.02,0,1.1,.95,2.2,.08,mu,.07)
Q=telo('urlo',.28,-.02,1.72,.98*1.05,1.24*1.05,'/home/claude/lavoro/tv/tex/giu.png'); C=cornice('cu',.28,0,1.72,1.03,1.30,.11,oro,.08)
box('targa',.12,.44,-.015,0,.82,.9,mat('tg',.75))
for i,x in enumerate((-.35,.95)):
    solido('pal%d'%i,[('c',(x,-.75,.02),(x,-.75,.85),.022,.022),('e',(x,-.75,.88),(.035,.035,.035),None),('e',(x,-.75,.015),(.14,.14,.02),None)],oro,.01,.012)
solido('corda',[('c',(-.35+1.3*i/8,-.75,.82-.16*math.sin(math.pi*i/8)),(-.35+1.3*(i+1)/8,-.75,.82-.16*math.sin(math.pi*(i+1)/8)),.018,.018) for i in range(8)],cor,.01,.01)
# sedia
sx,sy=-1.02,-.6
box('sed',sx-.25,sx+.25,sy-.24,sy+.24,.42,.47,leg); box('sch',sx-.25,sx+.25,sy+.2,sy+.25,.47,.98,leg)
for i,(a,b) in enumerate(((-.23,-.22),(.23,-.22),(-.23,.22),(.23,.22))): box('g%d'%i,sx+a-.02,sx+a+.02,sy+b-.02,sy+b+.02,0,.42,leg)
st=dict(g=mat('giub',.055,.8),p=mat('pant',.035,.8),s=mat('sca',.02,.3),v=mat('pelle',.62,.6),n=mat('nero',.015,.5),c=mat('capp',.05,.7))
POS=(.75,-4.9,3.05); V=(-.33,-.2,1.36)
luce('ir','SPOT',(.75,-4.9,3.2),600,V,.05,80); luce('luna','AREA',(-1.2,-4,3.8),14,(-.5,0,0),1.5)
tor=luce('torcia','SPOT',(0,-1,1),0,(0,0,1),.02,24)
fas=lambda t,a,b: max(0,min(1,(t-a)/(b-a))); S=lambda x:x*x*(3-2*x)
def russa(t):  # 0..1 respiro: periodo 2.2
    return .5-.5*math.cos(2*math.pi*((t-.3)%2.2)/2.2)
def quadro(t):
    if t<2.6: return 'giu_c' if .9<t<1.05 else 'giu'
    if t<4.3: return 'giu_g'
    if t<4.7: return 'giu'
    if t<6.4: return 'giu_c' if 5.3<t<5.45 else 'giu_g'
    if t<6.6: return 'm1'
    if t<6.8: return 'm2'
    if t<8.2: return 'su_g'
    if t<13.0: return 'su'
    if t<14.2: return 'su_g'
    if t<18.9: return 'su'
    if t<19.1: return 'm2'
    if t<19.3: return 'm1'
    return 'giu'
def scena(t):
    r=russa(t); sv=S(fas(t,10.6,11.0))*(1-S(fas(t,13.3,13.9)))   # sveglio
    j=.12*math.exp(-((t-10.75)/.12)**2)
    te=(.28*(1-sv)+sv*(.85), .42*(1-sv)+.0*sv-.55*r*(1-sv)*.55)
    bu=-.10-.05*r*(1-sv)+.16*sv
    alza=sv
    m1=(-.17,-.34,.60); m2=(.17,-.34,.60)
    if sv>0: m2=tuple(a+(b-a)*alza for a,b in zip(m2,(.36,-.50,1.02)))
    if not (6.0<=t<10.4): persona('gu',(sx,sy+.03),.12,(m1,m2),((-.13,-.50,0),(.13,-.46,0)),.53+j,bu,te,st,1.06,True,'k',False,-.0+(1-sv)*(.35+.9*r))
    # palpebre chiuse quando dorme: occhi piccoli
    for s in(-1,1): bpy.data.objects['guo%d'%s].hide_render=sv<.5
    if sv>.6:
        a=fas(t,11.2,11.9); tx=-.5+.8*S(a)+.1*math.sin(t*5); tor.data.energy=170*sv
        p=(sx+.55,sy-.55,1.12); tor.location=p; tor.rotation_euler=(Vector((tx,0,1.72+.06*math.sin(t*4)))-Vector(p)).to_track_quat('-Z','Y').to_euler()
    else: tor.data.energy=0
    q=quadro(t); cambia(Q,f'/home/claude/lavoro/tv/tex/{q}.png')
    scossa=(.02*math.sin(t*47) if (4.9<t<6.3 or 16<t<18) and r>.45 else 0)
    for o in C+[Q]: o.rotation_euler=(0,0,0); o.location=(0,0,0); o.location.x=scossa*.6
    if 6.0<=t<10.4 or 2.6<=t<4.35: cam(POS,(.31,0,1.56),140)
    elif 12.4<=t<13.6: cam(POS,(.31,0,1.56),140)
    else: cam(POS,V,34)
os.makedirs('fr_a',exist_ok=True)
if sys.argv[1]=='s': T=[float(x) for x in sys.argv[2:]]; 
else: T=[i/FP for i in range(int(D*FP))]
import time; z=time.time()
for t in T:
    p=f'/home/claude/lavoro/tv/fr_a/{int(round(t*FP)):04d}.png'
    if sys.argv[1]!='s' and os.path.exists(p): continue
    scena(t); scatta(p)
print('sec/fot',(time.time()-z)/max(1,len(T)))
