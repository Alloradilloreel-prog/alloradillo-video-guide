"""«POV: sei la Gioconda»: il museo visto da dentro il quadro. Muto, ciclo. Uso: BRANI=... python3 pov.py s|r"""
import sys,os
_Q=os.path.dirname(os.path.abspath(__file__))
sys.path[:0]=[os.path.join(_Q,'..','..','2026-12-25','sorgenti')]
import quadri
from kit import *
import cana
from cana import _sc,turista,telefono,lisa,testa
_sc0=scritta
def scritta(c,ls,y,s,p=1.,ks=None): _sc0(c,ls,y,s,p,ks,x=495,maxw=810)
B=[0,3.1,6.6,10.2,13.4,16.4,18.9,21.2]; DUR=23.4; Y='#ffd23f'
_N=None
def stanza(c,t,luce=0.):
    global _N
    if _N is None: _N=quadri.nozze(100)
    lg(c,0,0,0,1150,(0,'#101b33'),(1,'#2c4470')); c.paint()
    for q in(230,540,850): lg(c,q,0,q,900,(0,'#ffe9b03a'),(1,'#ffe9b000')); c.move_to(q-40,0); c.line_to(q+40,0); c.line_to(q+230,1100); c.line_to(q-230,1100); c.close_path(); c.fill()
    lg(c,0,1080,0,1920,(0,'#a87848'),(1,'#4a3019')); c.rectangle(0,1080,1080,840); c.fill()
    for k in range(-7,8): linea(c,[(540+k*70,1084),(540+k*260,1920)],3,'#3a2414',.35)
    c.rectangle(0,1064,1080,20); col(c,'#0d1730'); c.fill()
    x,y,w=190,520,700; h=w*6.77/9.94
    if luce: c.save(); c.translate(540,y+h/2); rg(c,0,0,640,(0,'#ffe9b0'+'%02x'%int(150*luce)),(1,'#ffe9b000')); c.arc(0,0,640,0,7); c.fill(); c.restore()
    for d,k in((26,'#7a5420'),(18,'#e6b850'),(6,'#6b4a1c')): c.rectangle(x-d,y-d,w+2*d,h+2*d); col(c,k); c.fill()
    c.save(); c.translate(x,y); c.scale(w/994,h/677); c.set_source_surface(_N,0,0); c.paint(); c.restore()
    if luce<1: c.rectangle(x,y,w,h); col(c,'#0b1428',.42*(1-luce)); c.fill()
# posto (x,y,scala,tipo)
F=[(90,1010,.72,1),(290,985,.70,3),(500,1000,.72,6),(715,985,.70,5),(935,1005,.74,2),
   (185,1140,.92,0),(410,1130,.90,4),(640,1140,.92,2),(880,1135,.92,6),
   (60,1300,1.12,5),(310,1310,1.14,2),(560,1320,1.16,3),(800,1310,1.14,1),(1030,1300,1.12,0)]
def folla(c,t,alza=1.,apri=0.,giu=0.,facce=0.,fl=1,guarda=0):
    for n,(x,y,s,k) in enumerate(F):
        r=0 if n<5 else 1 if n<9 else 2
        x+= (1 if x>540 else -1)*apri*(420 if r else 330); yy=y+giu*(620 if r else 430)
        if apri or giu:
            for q in(-1,1): linea(c,[(x+q*46*s,yy+300*s),(x+q*48*s,yy+520*s)],62*s,'#20283c'); ell(c,x+q*58*s,yy+552*s,50*s,20*s,'#12161f')
        turista(c,x,yy,s,k,t+n,True,facce<.5,facce>=.5)
        px=x+(-1)**n*(8+46*(1-alza)); py=yy+lerp(150,6-10*(n%2),alza)*s+5*math.sin(t*2.6+n*1.7)
        if alza>.02:
            for q in(-1,1): linea(c,[(x+q*84*s,yy+230*s),(x+q*104*s,yy+140*s),(px+q*74*s,py+90*s),(px+q*52*s,py+46*s)],30*s,_sc(cana.VK[k%7],1.35))
        f=(t*1.35+n*.37)%2.1; telefono(c,px,py,s*.93,.05*(-1)**n,True,max(0,1-f/.16) if fl and f<.16 else 0)
        for q in(-1,1): ell(c,px+q*54*s,py+44*s,15*s,20*s,['#e8b48e','#8a5a3c','#f0c8a6','#b9825a','#e2a87e','#6f452c','#edc09a'][k%7])
def mani(c,t,su=0.,w=0.):
    """le TUE mani dipinte, viste dall'alto, appoggiate sul bracciolo; su = la destra si alza"""
    lg(c,0,1560,0,1920,(0,'#5a4a2a'),(1,'#241b10')); c.move_to(-40,1920); c.line_to(-40,1720); c.curve_to(240,1610,800,1600,1120,1700); c.line_to(1120,1920); c.close_path(); c.fill()
    def manica(ps,k1,k2):
        linea(c,ps,190,_sc(k1,.55)); linea(c,ps,170,k1)
        for j in range(5): u=(j+.5)/5; a,b=ps[0],ps[-1]; x,y=lerp(a[0],b[0],u),lerp(a[1],b[1],u); linea(c,[(x-30,y-70),(x+10,y-10),(x-6,y+40),(x+20,y+78)],7,k2,.7)
    def mano(x,y,r,q=1,apr=0.):
        c.save(); c.translate(x,y); c.scale(q,1); c.rotate(r)
        P=[(-58,-150-10,-.16),(-20,-178,-.05),(20,-172,.06),(56,-146,.18)]
        for j,(dx,L,a) in enumerate(P):
            a=a*(1+1.5*apr); p0=(dx*.86,-30); p1=(dx*.86+math.sin(a)*-L,-30+math.cos(a)*(L+30)); linea(c,[p0,p1],43,'#9a6a3c'); linea(c,[p0,p1],36,'#e9c08c'); linea(c,[(p1[0],p1[1]-2),(p1[0],p1[1]+16)],15,'#f6d9ae',.8)
        th=(-104-40*apr,-34-30*apr); linea(c,[(-46,46),th],46,'#9a6a3c'); linea(c,[(-46,46),th],39,'#e4b983')
        ell(c,0,30,80,84); lg(c,-70,-50,70,110,(0,'#f2d0a0'),(1,'#c99459')); c.fill()
        for dx in(-34,2,36): ell(c,dx,-26,9,6,'#c99459',.5)
        c.restore()
    manica([(1140,1960),(760,1800)],'#6f5a2e','#c9a653'); mano(640,1786,-1.32,1)
    if su<=0: manica([(-60,1980),(300,1830)],'#7d6633','#d6b25c'); mano(452,1764,-1.22,-1)
    else:
        x,y=lerp(440,262,su),lerp(1764,1400,su); manica([(-60,1980),(lerp(300,214,su),lerp(1830,1590,su))],'#7d6633','#d6b25c'); linea(c,[(lerp(330,232,su),lerp(1820,1560,su)),(x,y+40*su)],96,'#dcae78'); mano(x,y,-lerp(1.22,0,su)+w,-1,su)
def bordo(c,t):
    """la cornice vista da dentro e il vetro"""
    c.save(); lg(c,0,0,1080,1920,(0,'#ffffff16'),(.32,'#ffffff00'),(.36,'#ffffff20'),(.44,'#ffffff20'),(.46,'#ffffff00'),(1,'#ffffff0a')); c.paint(); c.restore()
    for d,a,b in((34,'#3d2912','#6b4a22'),(20,'#8a6126','#e6b850'),(8,'#4a3216','#7a5420')):
        c.new_path(); c.rectangle(-5,-5,1090,1930); c.new_sub_path(); c.rectangle(d,d,1080-2*d,1920-2*d); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); lg(c,0,0,1080,1920,(0,b),(.5,a),(1,b)); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
def bimba(c,t,z,um='n',ciao=0.,gy=0):
    c.save(); c.translate(560,1230); c.scale(z,z); c.translate(0,14*(1-1)); sk='#f2c49c'; hk='#8a4a22'
    c.move_to(-128,420); c.curve_to(-134,190,-80,130,-26,122); c.line_to(26,122); c.curve_to(80,130,134,190,128,420); c.close_path(); lg(c,-100,120,120,420,(0,'#ffd65a'),(1,'#d9902c')); c.fill()
    for k in range(3): ell(c,0,190+k*66,9,9,'#fff6da')
    if ciao: 
        a=math.sin(t*12)*.3*ciao; linea(c,[(98,190),(180,210),(190,150),(172+40*a,60)],52,'#e8a83a'); c.save(); c.translate(172+40*a,30); c.rotate(a); 
        for q in(-.55,-.18,.18,.55): linea(c,[(q*30,0),(q*62,-52)],17,sk)
        linea(c,[(-16,8),(-46,-10)],17,sk); ell(c,0,6,32,32,sk); c.restore()
    rr(c,-24,80,48,60,18); col(c,'#d79a70'); c.fill()
    for q in(-1,1):
        c.save(); c.translate(q*112,-6); c.rotate(q*(.25+.05*math.sin(t*3))); ell(c,q*24,46,34,66,hk); ell(c,q*2,-6,17,17,'#e0435c'); c.restore()
    ell(c,0,-6,112,116,hk); ell(c,0,10,98,104); lg(c,-90,-90,90,100,(0,'#fbd9b6'),(1,'#e2a67c')); c.fill()
    c.move_to(-102,6); c.curve_to(-100,-128,100,-128,102,6); c.curve_to(70,-46,20,-56,-10,-54); c.curve_to(-50,-50,-84,-36,-102,6); c.close_path(); col(c,hk); c.fill()
    bl=(t%2.4)<.1 and um!='o'; R=30 if um=='o' else 25
    for q in(-1,1):
        if bl: linea(c,[(q*42-18,16),(q*42+18,16)],7,INK); continue
        ell(c,q*42,14,R,R*1.12,'#ffffff'); ell(c,q*42,14+gy,R*.62,R*.68,'#5a3a1c'); ell(c,q*42,14+gy,R*.36,R*.42,INK); ell(c,q*42+7,6+gy,6,7,'#ffffff')
        linea(c,[(q*24,-30-(10 if um=='o' else 0)),(q*64,-20-(10 if um=='o' else 0))],7,'#6a3520')
        ell(c,q*68,50,17,11,'#ef8f7a',.55)
    linea(c,[(-5,40),(5,40)],6,'#c98260')
    if um=='o': ell(c,0,74,17,21,'#7a1f2b')
    elif um=='g': c.new_path(); c.arc(0,54,34,.12,math.pi-.12); c.close_path(); col(c,'#7a1f2b'); c.fill(); rr(c,-20,58,40,10,4); col(c,'#ffffff'); c.fill()
    else: linea(c,[(-16,68),(-6,74),(6,74),(16,68)],6,'#9a3a34')
    c.restore()
def selfie(c,t,e):
    p=out(e/.4); y=1330+500*(1-p); s=1.75
    turista(c,430,y,s,3,t,False)
    # braccio e telefono che mostra lui e te dietro
    X,Y_=800,905+500*(1-p); linea(c,[(570,y+330),(790,y+240),(840,y+40),(X+10,Y_+150)],80,_sc(cana.VK[3],1.4))
    def sch():
        lg(c,0,-100,0,100,(0,'#2c4470'),(1,'#a87848')); c.paint(); c.rectangle(-46,-84,44,60); col(c,'#e6b850'); c.fill(); lisa(c,-24,-54,.31,t)
        c.save(); c.translate(14,40); c.scale(.62,.62); turista(c,0,0,1.,3,t,True,True); c.restore()
    telefono(c,X,Y_,1.75,.06,False,0,sch); ell(c,X-86,Y_+120,26,34,'#b9825a')
def scena(c,t):
    i=max(j for j,s in enumerate(B) if t>=s-1e-6); e=t-B[i]
    c.save()
    z,cx,cy=1.,540,1000
    if i==0: z=1.0+.05*ease(e/3.1)
    if i==1: z=1.05+.05*ease(e/3.4)
    if i==3: z=1+.09*ease(e/3.2); cy=760
    if i in(4,5,6): z=1.06
    if i==7: z=1.06-.06*ease(e/2.0)
    c.translate(cx,cy); c.scale(z,z); c.translate(-cx,-cy)
    giu=0
    if i==3: giu=ease(e/.6)*(1-ease((e-2.8)/.4))
    stanza(c,t,ease((e-.2)/.6)*(1-ease((e-2.7)/.4)) if i==3 else 0.)
    apri=ease(e/.8) if i==4 else 1 if i in(5,6) else 1-ease(e/.45) if i==7 else 0
    if i==7: 
        if e<.6: bimba(c,t,1.30,'g')
    folla(c,t,1.,apri,giu,0,1 if i not in(4,5,6) else 0)
    if i==4: bimba(c,t,lerp(.86,1.30,ease((e-.3)/1.4)),'n',0,-4)
    if i==5: bimba(c,t,1.30,'g',1,-2)
    if i==6: bimba(c,t,1.30,'n' if e<.7 else 'o',0,lerp(0,4,cl(e/.5)))
    if i==2: selfie(c,t,e)
    c.restore()
    su=0;w=0
    if i==6: su=back((e-.35)/.45)*(e>.35); su=min(su,1.04) if e>.35 else 0; w=.28*math.sin((e-.8)*13)*(e>.8)
    if i==7: su=1-ease(e/.18)
    mani(c,t,su,w); bordo(c,t); return i,e
def orologio(c,x,y,tx,p=1):
    c.save(); c.translate(x,y); c.scale(p,p); rr(c,-92,-46,184,92,20); col(c,INK); c.fill_preserve(); c.set_line_width(5); col(c,'#ffd23f'); c.stroke(); txt(c,tx,0,23,64,'#ffd23f'); c.restore()
def draw(c,t,W,H):
    i,e=scena(c,t); p=back(e/.22)
    firma(c,W,70,96)
    if i==0: scritta(c,['POV:','SEI LA GIOCONDA'],262,104,1,['#ffffff',Y]); orologio(c,838,205,'9:01')
    if i==1:
        if e<1.55: scritta(c,['TANTI TELEFONI.','OCCHI: ZERO.'],290,100,p,['#ffffff',Y])
        else: scritta(c,['IN MEDIA TI GUARDANO','MENO DI UN MINUTO'],290,88,back((e-1.55)/.22),['#ffffff',Y])
    if i==2: scritta(c,['QUALCUNO','TI DÀ LE SPALLE'],290,100,p,['#ffffff',Y])
    if i==3: scritta(c,['DI FRONTE A TE: IL QUADRO','PIÙ GRANDE DEL LOUVRE'],290,80,p,['#ffffff',Y]); 
    if i==3 and e>1.3: fumetto(c,['Ehi… noi siamo qui!'],560,1120,(560,900),back((e-1.3)/.25),58)
    if i==4: scritta(c,['POI ARRIVA LEI.'] if e<1.5 else ['SENZA TELEFONO.'],290,108,p if e<1.5 else back((e-1.5)/.22),[Y if e>=1.5 else '#ffffff'])
    if i==5: fumetto(c,['Ciao!'],330,840,(470,1040),back((e-.15)/.22),96); scritta(c,['TI GUARDA DAVVERO.'],290,96,p,['#ffffff'])
    if i==6 and e<.4: scritta(c,['TI GUARDA DAVVERO.'],290,96,1,['#ffffff'])
    if i==7 and e<1.75: fumetto(c,['SI È MOSSA?!'],510,560,(600,830),back(e/.2),94,ks=['#c3172d'])
    if i==7:
        for t0 in(.45,1.15): col(c,'#ffffff',.28*max(0,1-abs(e-t0)/.09)); c.paint()
        if e>1.7: col(c,'#ffffff',.45*cl((e-1.7)/.25)*(1-cl((e-1.95)/.25))); c.paint()
def vol(t):
    v=np.ones_like(t); v[(t>=B[4])&(t<B[7])]=.45; v[(t>=B[6])&(t<B[7])]=.12; return v
eff=[(.1+k*.42,'scatto') for k in range(15)]+[(B[1],'pop'),(B[1]+1.55,'pop'),(B[2],'whoosh'),(B[2]+.9,'scatto'),(B[3],'whoosh'),(B[3]+1.3,'pop'),(B[4],'whoosh'),(B[4]+1.5,'pop'),(B[5]+.15,'ding'),(B[6]+.35,'whoosh'),(B[6]+.85,'ding'),(B[7],'oh')]+[(B[7]+.45+k*.17,'scatto') for k in range(8)]
if __name__=='__main__': fai('/home/claude/lav/pov',draw,DUR,eff,'Candy Apple Town.mp3',8,[0,2,4,5.5,8,12.2,15.6,17.5,20.4,22],vol)
