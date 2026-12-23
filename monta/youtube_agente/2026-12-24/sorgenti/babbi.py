"""«Quattro Babbi Natale»: enigma visivo con UNA sola stranezza (le impronte che partono dalla porta del museo). VOCI=... python3 babbi.py s|r"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','posti_impossibili'))
from serie import *
V=VOCI+'/babbi/'; MUTO=VOCI+'/muto.flac'
vo=Racconto([
 (V+'a.flac',[(.0,3.34,"Uno di questi quattro ha appena rubato un quadro dal museo."),(3.76,4.18,"Quale?")]),
 (V+'b.flac',[(.25,1.93,"Giurano tutti la stessa cosa:"),(2.08,3.90,"«Siamo appena arrivati dalla strada!»")]),
 (V+'b.flac',[(4.36,5.31,"Ma uno mente."),(5.64,6.78,"E la prova è già"),(6.80,7.41,"davanti a te."),(7.96,9.0,"Hai sei secondi.")]),
 (MUTO,[(0,6.6,"")]),
 (V+'c.flac',[(.29,1.57,"È il numero tre!"),(1.93,3.03,"Guarda la neve:"),(3.38,6.22,"le sue impronte partono dalla porta del museo.")]),
 (V+'c.flac',[(6.96,8.15,"E nel sacco…"),(8.55,9.72,"ecco il quadro.")]),
 (V+'d.flac',[(.17,1.55,"«Oh! Oh! Oh!…"),(2.22,3.42,"No.»")])],v=1.10,gap=.16,coda=.7)
vo.v=1.10; S=vo.seg; T=vo.T
XS=[150,392,634,872]; PD=1400; Z=.40
def bez(ps,n=60):
    """curva morbida (Catmull-Rom) per i punti dati, poi passo costante"""
    P=[ps[0]]+ps+[ps[-1]]; q=[]
    for i in range(1,len(P)-2):
        a,b,c_,d=P[i-1:i+3]
        for k in range(n):
            u=k/n; q.append(tuple(.5*(2*b[j]+(c_[j]-a[j])*u+(2*a[j]-5*b[j]+4*c_[j]-d[j])*u*u+(-a[j]+3*b[j]-3*c_[j]+d[j])*u**3) for j in(0,1)))
    q.append(ps[-1]); r=[]; acc=0; st_=36; nx=8
    for a,b in zip(q,q[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1])
        while L>0 and acc+L>=nx: u=(nx-acc)/L; r.append((lerp(a[0],b[0],u),lerp(a[1],b[1],u),math.atan2(b[1]-a[1],b[0]-a[0]))); nx+=st_
        acc+=L
    return r
TR=[bez([(-30,950),(50,955),(120,1010),(150,1120),(150,1385)]),
    bez([(1110,965),(940,955),(770,922),(630,930),(500,985),(415,1060),(392,1385)]),
    bez([(540,792),(525,832),(440,868),(310,890),(262,945),(330,985),(450,975),(560,985),(625,1060),(634,1385)]),
    bez([(-30,862),(130,850),(330,838),(520,872),(680,868),(790,950),(860,1050),(872,1385)])]
def orma(c,x,y,a,n,k,al=1.,s=1.):
    c.save(); c.translate(x,y); c.scale(1,.82); c.rotate(a); c.translate(0,(9 if n%2 else -9)*s); c.scale(s,s)
    c.save(); c.scale(1.3,.74); c.arc(5,0,9.5,0,7); c.restore(); c.new_sub_path(); rr(c,-17,-5.5,9,11,3.5); col(c,k,al); c.fill(); c.restore()
def quadretto(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-90,-68,180,136,8); col(c,'#e0a83a'); c.fill_preserve(); st(c,9); c.rectangle(-68,-46,136,92); c.save(); c.clip(); col(c,'#8fcbe8'); c.paint(); col(c,'#fff0a8'); c.arc(34,-18,15,0,7); c.fill(); col(c,'#4f9a6a'); c.arc(-20,80,76,0,7); c.fill(); col(c,'#3a7f58'); c.arc(70,86,62,0,7); c.fill(); c.restore(); c.rectangle(-68,-46,136,92); st(c,6); c.restore()
def museo(c,t):
    # edificio
    col(c,'#c9b48f'); c.rectangle(170,500,740,285); c.fill_preserve(); st(c,9)
    c.move_to(140,500); c.line_to(540,368); c.line_to(940,500); c.close_path(); col(c,'#dcc9a3'); c.fill_preserve(); st(c,10)
    c.move_to(128,492); c.curve_to(300,420,480,366,540,352); c.curve_to(620,366,800,420,952,492); c.line_to(930,500); c.line_to(540,378); c.line_to(150,500); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); st(c,7)
    rr(c,380,508,320,58,10); col(c,'#f4e8c8'); c.fill_preserve(); st(c,7); txt(c,'MUSEO',540,552,46,'#6b3d26')
    for x in(210,300,390,650,740,830):
        if x in(390,650): pass
        c.rectangle(x,585,40,185); col(c,'#ece0c2'); c.fill_preserve(); st(c,7); c.rectangle(x-8,575,56,16); col(c,'#ece0c2'); c.fill_preserve(); st(c,6)
    for x in(265,355,705,795):
        c.rectangle(x-8,610,26,90); col(c,'#ffd98a'); c.fill_preserve(); st(c,5)
    # porta
    c.rectangle(470,600,140,185); col(c,'#ffc861'); c.fill_preserve(); st(c,9); c.save(); c.translate(470,0); c.scale(.42,1); c.rectangle(0,600,140,185); col(c,'#7a4a2b'); c.fill_preserve(); st(c,8); c.restore()
    c.rectangle(440,783,200,14); col(c,'#b7a27c'); c.fill_preserve(); st(c,6)
    c.move_to(530,797); c.line_to(610,797); c.line_to(680,900); c.line_to(480,900); c.close_path(); col(c,'#ffd98a',.22); c.fill()
def lampione(c,x,y,t):
    g=C.RadialGradient(x,y-215,5,x,y-215,150); g.add_color_stop_rgba(0,1,.88,.5,.6); g.add_color_stop_rgba(1,1,.88,.5,0); c.set_source(g); c.arc(x,y-215,150,0,7); c.fill()
    c.move_to(x,y); c.line_to(x,y-190); st(c,18); c.move_to(x,y); c.line_to(x,y-190); st(c,7,'#4a5170'); rr(c,x-20,y-245,40,56,8); col(c,'#ffe9a8'); c.fill_preserve(); st(c,7)
def scena(c,t,buio=0,luce=0.):
    grad(c,0,790,('#0f1a3d','#24356b','#4b5f9b'))
    for n in range(26): c.new_sub_path(); c.arc((n*197)%1080,(n*83)%470,2+(n%3),0,7)
    col(c,'#ffffff',.7); c.fill()
    for x,h in((60,330),(1020,300)):
        c.move_to(x-85,790); c.line_to(x,790-h); c.line_to(x+85,790); c.close_path(); col(c,'#24594b'); c.fill_preserve(); st(c,8); c.move_to(x-34,790-h*.62); c.line_to(x,790-h); c.line_to(x+34,790-h*.62); c.curve_to(x+10,790-h*.56,x-10,790-h*.68,x-34,790-h*.62); col(c,'#ffffff'); c.fill_preserve(); st(c,6)
    grad(c,785,1920,('#cfdcf2','#e6eefb','#f4f8ff'))
    c.move_to(-20,785); c.line_to(1100,785); st(c,8)
    museo(c,t); lampione(c,110,870,t); lampione(c,985,880,t)
    if buio: col(c,'#0b1230',.62*buio); c.rectangle(-900,-900,3000,3800); c.fill()
    for k,tr in enumerate(TR):
        for n,(x,y,a) in enumerate(tr):
            if k==2 and luce>0 and n<=luce*len(tr): orma(c,x,y,a,n,'#1b1a26',1,1.75); orma(c,x,y,a,n,'#ffd23c',1,1.42)
            else: orma(c,x,y,a,n,'#4f6ca6',1-.75*buio,1.22)
def sac(c): c.move_to(-50,0); c.curve_to(-76,-70,-36,-118,-20,-124); c.line_to(24,-124); c.curve_to(42,-116,78,-66,52,0); c.close_path(); col(c,'#a9743f'); c.fill_preserve(); st(c,8); c.move_to(-24,-120); c.line_to(28,-120); st(c,14); c.move_to(-24,-120); c.line_to(28,-120); st(c,6,'#f3dfb2')
def babbo(c,k,t,occhi='n',gx=0,gy=0,bocca=0,barba=0.,sacco=0.,br=(.05,.05),num=1):
    x=XS[k]; s=Z; pd=PD
    c.save(); c.scale(1,1); c.save(); c.translate(x,pd-2); c.scale(1,.2); c.arc(0,0,92,0,7); c.restore(); col(c,'#8fa5cf',.8); c.fill()
    # sacco a terra, uguale per tutti
    sx=x+88; c.save(); c.translate(sx,pd-6); 
    sac(c); c.restore()
    persona(c,x,pd,s,t+k,'#d3322f',br,cap=False,occhi=occhi,gx=gx,gy=gy,bocca=bocca)
    c.save(); c.translate(x,pd-640*s); c.scale(s,s)
    for q in(-1,1): c.move_to(q*52,340); c.line_to(q*54,560); st(c,46,'#b32724')
    for q in(-1,1): rr(c,q*56-34,500,68,84,14); col(c,'#2a2430'); c.fill_preserve(); st(c,8)
    if barba>0:
        for q in(-1,1): c.save(); c.translate(q*106,-150); c.scale(.6,1); c.arc(0,-20,40,0,7); c.restore(); col(c,'#5a3420'); c.fill_preserve(); st(c,8)
    # abito
    rr(c,-128,318,256,52,24); col(c,'#ffffff'); c.fill_preserve(); st(c,9); c.move_to(-126,226); c.line_to(126,226); st(c,44); c.move_to(-122,226); c.line_to(122,226); st(c,30,'#2a2430'); rr(c,-34,200,68,54,8); col(c,'#f7c948'); c.fill_preserve(); st(c,8)
    # barba
    c.save(); c.translate(0,-150+4*math.sin((t+k)*3)+230*barba); c.rotate(.5*barba)
    c.move_to(-120,-4); c.curve_to(-150,110,-70,205,0,214); c.curve_to(70,205,150,110,120,-4); c.curve_to(96,44,50,40,0,36); c.curve_to(-50,40,-96,44,-120,-4); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); st(c,10)
    c.move_to(0,46); c.curve_to(-26,26,-64,34,-72,62); c.curve_to(-40,74,-14,70,0,54); c.curve_to(14,70,40,74,72,62); c.curve_to(64,34,26,26,0,46); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
    if bocca>0 and barba<.1: c.save(); c.translate(0,92); c.scale(1.2,1); c.arc(0,0,8+22*bocca,0,7); c.restore(); col(c,'#7a1f2b'); c.fill_preserve(); st(c,7)
    c.restore()
    c.translate(0,-150+4*math.sin((t+k)*3)); c.move_to(-122,-66); c.curve_to(-100,-200,-10,-250,70,-214); c.curve_to(140,-190,170,-120,166,-72); c.curve_to(140,-112,122,-114,118,-66); c.close_path(); col(c,'#d3322f'); c.fill_preserve(); st(c,10); rr(c,-138,-92,276,54,27); col(c,'#ffffff'); c.fill_preserve(); st(c,10); c.arc(166,-58,30,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,9)
    c.restore()
    if sacco:
        c.save(); c.translate(x+92,pd-6); quadretto(c,0,-100-96*sacco,.80,.06*math.sin(t*5)); sac(c); c.restore()
    if num: c.arc(x,pd-640*s+112*s,27,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,7); txt(c,str(k+1),x,pd-640*s+112*s+15,40,INK)
    c.restore()
def fiocchi(c,t):
    for n in range(34):
        x=(n*173+30*math.sin(t*.9+n))%1120-20; y=(n*211+t*(90+n%5*22))%1960-20; c.new_sub_path(); c.arc(x,y,4+n%4,0,7)
    col(c,'#ffffff',.85); c.fill()
def draw(c,t):
    i=max(j for j in range(7) if t>=S[j][0]-(.08 if j else 1)); e=t-S[i][0]
    global LOGO; LOGO=i<5
    if i<4:
        q=.05*ease(t/S[3][0]); c.save(); c.translate(520,1000); c.scale(1+q,1+q); c.translate(-520,-1000)
        scena(c,t)
        for k in range(4):
            parla=i==1 and t>T(1,1); w=.55+.25*math.sin(t*10+k*1.7) if parla else .05
            babbo(c,k,t,gx=math.sin(t*1.9+k*1.4)*.9,bocca=.5*abs(math.sin(t*13+k)) if parla else 0,br=(.05,w))
        c.restore()
        if i==0:
            txt(c,'UNO DI LORO HA',520,236,72,st=INK,sw=25); txt(c,'RUBATO UN QUADRO',520,326,72,'#ffe08a',st=INK,sw=25)
        if i==3:
            r=6-int(e/(6.0/1.0/ (1.0))*6) if 0 else max(1,6-int(e/1.0)); f=(e%1.0); p=1+.18*(1-out(f/.3)); c.save(); c.translate(540,232); c.scale(p,p); c.arc(0,0,92,0,7); col(c,INK); c.fill(); c.arc(0,0,78,-math.pi/2,-math.pi/2+2*math.pi*(1-cl(e/6.0))); c.set_line_width(14); col(c,'#ffe27a'); c.stroke(); txt(c,str(r),0,36,104); c.restore()
            if e>3.0: p=back((e-3)/.25); c.save(); c.translate(520,1500); c.scale(p,p); txt(c,'aiuto: guarda per terra',0,0,64,'#ffe08a',st=INK,sw=20); c.restore()
    else:
        lu=ease((t-T(4,1,.2))/(T(4,2,.55)-T(4,1,.2))); bu=ease((e+.05)/.3) if i==4 else 1-ease((e+.08)/.35) if i==5 else 0
        z=ease((e+.05)/.45) if i==5 else 1 if i==6 else 0; z2=ease((t-T(6,1)+.05)/.12) if i==6 else 0
        k_=1.05+.67*z; c.save(); c.translate(lerp(520,540,z),lerp(1000,900,z)); c.scale(k_,k_); c.translate(-lerp(520,650,z),-lerp(1000,1150,z)); c.translate(3*math.sin(t*60)*(z2 and t-T(6,1)<.25),0)
        scena(c,t,bu,lu)
        for k in(0,1,3):
            c.push_group(); babbo(c,k,t,gx=(1 if k<2 else -1) if i>4 or t>T(4,0) else 0,occhi='g' if i>=5 else 'n'); g_=c.pop_group(); c.set_source(g_); c.paint()
            if bu: col(c,'#0b1230',.62*bu); c.mask(g_)
        sq=back((t-T(5,1)+.05)/.3) if t>T(5,1)-.05 else 0
        bb=ease((t-T(6,1)+.1)/.5) if i==6 else 0; riso=.7*abs(math.sin(cl((t-T(6,0))/(T(6,1)-T(6,0)-.35))*3*math.pi)) if i==6 and t<T(6,1)-.35 else 0
        babbo(c,2,t,occhi='f' if i==6 and t<T(6,1)-.3 else 'g' if i>=5 or t>T(4,2) else 'n',gx=0 if i==6 else (.9 if i==5 and sq else -.8),gy=.5 if sq and i==5 else 0,bocca=riso if i==6 and t<T(6,1)-.3 else -2 if 0 else 0,barba=bb,sacco=sq,br=(.1,.1) if i<6 else (.1+.7*riso,.1),num=bb<=0)
        if i==4:
            p=back(e/.25); c.save(); c.translate(XS[2],PD-700*Z-190); c.translate(0,14*math.sin(t*8)); c.scale(p,p); c.move_to(-30,-70); c.line_to(30,-70); c.line_to(30,-10); c.line_to(62,-10); c.line_to(0,56); c.line_to(-62,-10); c.line_to(-30,-10); c.close_path(); col(c,'#ffd23c'); c.fill_preserve(); st(c,10); c.restore()
            if lu>0 : c.rectangle(529,605,76,178); col(c,'#ffc861'); c.fill(); c.save(); c.translate(540,690); c.scale(1,1.15); c.arc(0,0,118*back((t-T(4,1,.2))/.3),0,7); c.restore(); st(c,14,'#ffd23c')
        c.restore()
    fiocchi(c,t)
eff=[(0,'pop'),(T(0,1),'tick'),(S[1][0],'pop'),(S[2][0],'thud')]+[(S[3][0]+k,'tick') for k in range(6)]+[(S[3][0]+3,'pop'),(S[4][0],'ding'),(T(4,1),'whoosh')]+[(T(4,1,.2)+k*.33,'pop') for k in range(6)]+[(S[5][0],'whoosh'),(T(5,1),'ding'),(T(6,1),'thud'),(T(6,1)+.25,'boing')]
KS={'uno','quadro','quale','strada','mente','prova','tre','neve','porta','sacco','impronte','sei'}
import serie; _f=serie.firma; LOGO=1
serie.firma=lambda *a: _f(*a) if LOGO else None
if __name__=='__main__':
    monta('babbi',draw,vo,eff,'Evil Bodega',6,[0.02,T(0,1,.5),T(1,1,.5),T(2,0,.6),S[3][0]+1.5,S[3][0]+4.5,T(4,0,.6),T(4,2,.2),T(4,2,.9),T(5,1,.7),T(6,0,.5),vo.dur-.2],KS)
