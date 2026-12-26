"""«Cinque statue, una è un ladro»: enigma visivo, una sola stranezza (i piccioni non si posano su di lui). Uso: python3 statue.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
A,B_,CC,D,M_=[_H+f'/voce_statue/{q}.flac' for q in('a','b','c','d','muto')]
vo=Racconto([
 (A,[(.10,1.75,"Una di queste cinque statue"),(1.86,2.92,"non è una statua:"),(3.09,3.90,"è un ladro!")]),
 (A,[(4.36,5.50,"Ha rubato un quadro,"),(5.61,6.80,"e si è messo in posa."),(7.30,7.72,"Qual è?")]),
 (B_,[(.22,1.72,"Sono tutte ferme,"),(1.85,2.62,"tutte grigie,"),(2.80,3.95,"tutte serissime.")]),
 (B_,[(4.51,6.05,"Ma una cosa lo tradisce."),(6.90,8.12,"Hai sei secondi.")]),
 (M_,[(0,6.6,"")]),
 (CC,[(0.,1.42,"È la numero quattro!")]),
 (CC,[(1.85,2.82,"Guarda i piccioni:"),(2.94,4.76,"si posano sulle statue vere."),(4.85,6.27,"Su di lui, nemmeno uno.")]),
 (D,[(0.,.56,"«Fermo…"),(1.04,2.0,"non ti muovere…»")]),
 (D,[(2.60,3.40,"«Etciù!»")])],v=1.10,gap=.16,coda=1.9)
S=vo.seg; T=vo.T; FIN=vo.dur
XS=[118,322,526,730,934]; PD=1172; Z=.43; LAD=3
GR='#b4b8c0'; GS='#8f949f'; GL='#d3d6db'
def f_(c,k,w=9): col(c,k); c.fill_preserve(); st(c,w)
def gente_statua(c,n,vivo=0.,occ='s',guarda=0,gy=0,bocca=0,t=0,apri=0.):
    """statua a mezza figura intera; origine = piedi. vivo 0..1 = la polvere grigia se ne va"""
    P=mixc(GR,SK,vivo); V=mixc(GR,['#7a5fae','#c8322e','#3d68a8','#2b2f45','#3fa95a'][n],vivo); L=mixc(GL,'#f1efe9',vivo)
    c.save(); c.translate(0,-640)
    # veste lunga
    c.move_to(-122,60); c.curve_to(-150,260,-150,460,-132,640); c.line_to(132,640); c.curve_to(150,460,150,260,122,60); c.curve_to(80,-4,40,8,0,8); c.curve_to(-40,8,-80,-4,-122,60); c.close_path(); f_(c,V)
    for q,k in((-84,.0),(-40,.4),(6,.8),(52,1.2),(94,.2)): c.move_to(q*.8,250+30*k); c.curve_to(q-6,380,q+8,500,q,628); st(c,7,mixc(GS,INK,vivo*.6))
    def braccio(a,g,m,w=48):
        for lw,k in((w+16,INK),(w,V)): c.move_to(*a); c.curve_to(g[0],g[1],g[0],g[1],m[0],m[1]); st(c,lw,k)
        c.arc(*m,27,0,7); f_(c,P,8)
    if n==0:   # poeta: rotolo e alloro
        c.move_to(-62,20); c.line_to(0,96); c.line_to(62,20); st(c,9); braccio((-108,80),(-196,200),(-10,190)); braccio((108,80),(210,40),(190,-90))
    if n==1:   # guerriero: lancia e scudo
        c.move_to(190,620); c.line_to(190,-300); st(c,24); c.move_to(190,620); c.line_to(190,-300); st(c,10,GL); c.move_to(160,-290); c.line_to(190,-390); c.line_to(220,-290); c.close_path(); f_(c,GL,8)
        braccio((108,80),(200,190),(190,110)); braccio((-108,80),(-180,220),(-110,280)); c.arc(-104,300,92,0,7); f_(c,GL); c.new_path(); c.arc(-104,300,34,0,7); f_(c,GR,7)
    if n==2:   # sapiente: libro
        braccio((-108,80),(-180,250),(-40,270)); braccio((108,80),(180,250),(40,270)); c.move_to(-112,196); c.line_to(0,220); c.line_to(112,196); c.line_to(112,300); c.line_to(0,326); c.line_to(-112,300); c.close_path(); f_(c,L,9); c.move_to(0,220); c.line_to(0,326); st(c,7)
    if n==3:   # mantello chiuso: sotto c'è il quadro
        if apri>0:
            braccio((-108,80),(-240,120),(-lerp(150,250,apri),lerp(260,40,apri))); braccio((108,80),(240,120),(lerp(150,250,apri),lerp(260,40,apri)))
        else:
            braccio((-108,80),(-196,240),(-20,250)); c.move_to(168,630); c.line_to(168,-60); c.curve_to(168,-170,60,-160,76,-80); st(c,28); c.move_to(168,630); c.line_to(168,-60); c.curve_to(168,-170,60,-160,76,-80); st(c,13,GL); braccio((108,80),(214,190),(168,130))
        c.move_to(-62,20); c.line_to(0,96); c.line_to(62,20); st(c,9)
    if n==4:   # musicista: lira
        braccio((108,80),(210,200),(150,270)); c.move_to(70,300); c.curve_to(10,200,60,150,50,90); c.move_to(190,300); c.curve_to(250,200,200,150,210,90); st(c,30); c.move_to(70,300); c.curve_to(10,200,60,150,50,90); c.move_to(190,300); c.curve_to(250,200,200,150,210,90); st(c,15,GL); rr(c,36,96,188,24,10); f_(c,GL,7); rr(c,62,290,136,40,16); f_(c,GL,8)
        for q in(100,130,160): c.move_to(q,120); c.line_to(q,292); st(c,5)
        braccio((-108,80),(-170,230),(20,250)); c.move_to(-62,20); c.line_to(0,96); c.line_to(62,20); st(c,9)
    # testa
    rr(c,-36,-60,72,86,18); f_(c,P,8); c.translate(0,-140)
    H=mixc(GS,['#5a3420','#5a3420','#cfcfd6','#3b2a20','#8a4a22'][n],vivo)
    for q in(-1,1): c.arc(q*108,6,22,0,7); f_(c,P,8)
    c.save(); c.scale(1,1.12); c.arc(0,0,110,0,7); c.restore(); f_(c,P,10)
    if n in(0,4,3):
        for a in range(9): u=math.pi*(1.02+.96*a/8); c.arc(math.cos(u)*98,math.sin(u)*112,32,0,7); f_(c,H,7)
    if n==0:
        for a in range(8):
            u=math.pi*(1.0+a/7); c.save(); c.translate(math.cos(u)*124,-20+math.sin(u)*104); c.rotate(u+1.2); c.scale(1,.45); c.arc(0,0,34,0,7); c.restore(); f_(c,GL,6)
    if n==1:
        c.arc(0,-24,122,math.pi,0); c.line_to(122,4); c.line_to(-122,4); c.close_path(); f_(c,GL); rr(c,-126,-14,252,30,12); f_(c,GS,7)
    if n==2:
        for q in(-1,1):
            for k in range(3): c.arc(q*(112+4*k),-50+k*46,32,0,7); f_(c,GL,7)
        c.move_to(-112,-30); c.curve_to(-110,-170,110,-170,112,-30); c.curve_to(60,-86,-60,-86,-112,-30); c.close_path(); f_(c,GL)
        c.move_to(-70,46); c.curve_to(-60,190,60,190,70,46); c.curve_to(30,60,-30,60,-70,46); c.close_path(); f_(c,GS)
        for q in(-38,-13,13,38): c.move_to(q,84); c.line_to(q*.8,128-abs(q)*.3); st(c,6)
        c.move_to(-24,68); c.line_to(24,68); st(c,8)
    for q in(-1,1):
        if occ=='x': c.move_to(q*66,-26); c.line_to(q*22,-6); c.line_to(q*66,14); st(c,10); continue
        c.save(); c.translate(q*42,-8); c.scale(1.2,.85 if occ=='s' else 1.2); c.arc(0,0,22,0,7); c.restore(); f_(c,GL if occ=='s' else '#ffffff',7)
        if occ=='a': c.arc(q*42+guarda*12,-8+gy*12,11,0,7); col(c,INK); c.fill()
        c.move_to(q*20,-46); c.line_to(q*66,-50); st(c,9)
    c.move_to(-4,-10); c.line_to(-14,34); c.line_to(8,36); st(c,7)
    if bocca>0: c.save(); c.translate(0,68); c.scale(1.3,1); c.arc(0,0,8+30*bocca,0,7); c.restore(); f_(c,'#7a1f2b',8)
    elif n!=2: c.move_to(-26,64); c.line_to(26,64); st(c,8)
    c.restore()
def piccione(c,x,y,s,t,p=0.,v=1,vola=0.):
    """zampe in (x,y)"""
    c.save(); c.translate(x,y); c.scale(s*v,s); b=math.sin(t*5+p); hb=max(0,math.sin(t*2.3+p*3))**6
    if not vola:
        for q in(-10,12): c.move_to(q,-26); c.line_to(q,0); c.line_to(q+12,0); st(c,7,'#e0643c')
    c.move_to(-88,-52); c.line_to(-40,-66); c.line_to(-34,-34); c.close_path(); f_(c,'#46526b',7)
    c.save(); c.translate(0,-52); c.scale(1.45,1); c.arc(0,0,36,0,7); c.restore(); f_(c,'#6f80a3',8)
    if vola:
        w=math.sin(t*34)*70; c.move_to(-34,-64); c.curve_to(-50,-110-w,-10,-150-w,30,-120-w); c.line_to(26,-64); c.close_path(); f_(c,'#8fa0c2',7)
    else: c.move_to(-46,-58); c.curve_to(-20,-84,20,-70,22,-48); c.curve_to(0,-26,-40,-30,-46,-58); c.close_path(); f_(c,'#8fa0c2',6)
    c.translate(5*b,12*hb); c.move_to(24,-60); c.line_to(44,-108); st(c,38); c.move_to(24,-60); c.line_to(44,-108); st(c,24,'#3f8f7a'); c.arc(48,-116,24,0,7); f_(c,'#5d6b8c',7); c.move_to(68,-122); c.line_to(94,-112); c.line_to(68,-104); c.close_path(); f_(c,'#f2b84b',6); c.arc(54,-120,7,0,7); col(c,'#ff8a3c'); c.fill(); c.arc(54,-120,3.4,0,7); col(c,INK); c.fill(); c.restore()
def quadretto(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-100,-76,200,152,8); f_(c,'#e0a83a',10); c.rectangle(-74,-50,148,100); c.save(); c.clip(); col(c,'#8fcbe8'); c.paint(); col(c,'#fff0a8'); c.arc(34,-18,17,0,7); c.fill(); col(c,'#4f9a6a'); c.arc(-20,84,80,0,7); c.fill(); col(c,'#3a7f58'); c.arc(70,90,66,0,7); c.fill(); c.restore(); c.rectangle(-74,-50,148,100); st(c,6); c.restore()
def piazza(c,t):
    grad(c,0,900,('#58a8e8','#a4d8f6','#fdf0d2'))
    for x,y,s in((160,470,.9),(850,430,1.1)):
        for p,q,r in((-80,8,44),(-26,-20,58),(40,-22,62),(92,8,44),(0,14,50)): c.new_sub_path(); c.arc((x+t*8)%1300-100+p*s,y+q*s,r*s,0,7)
        col(c,'#ffffff',.85); c.set_fill_rule(C.FILL_RULE_WINDING); c.fill()
    # palazzi con portico
    for x,w,h,k in((-30,330,430,'#e8a06a'),(300,250,520,'#f0c987'),(550,270,410,'#dd8a66'),(820,300,480,'#f2d39a')):
        c.rectangle(x,1190-h,w,h); f_(c,k); rr(c,x-12,1190-h-22,w+24,30,6); f_(c,'#b5623f',8)
        for j in range(int(w//86)):
            xx=x+26+j*(w-40)/int(w//86); c.rectangle(xx,1190-h+46,44,72); f_(c,'#6d8fa8',7); c.rectangle(xx-15,1190-h+44,14,76); f_(c,'#4f8f6a',5); c.rectangle(xx+45,1190-h+44,14,76); f_(c,'#4f8f6a',5)
    grad(c,1186,1920,('#dcc49a','#c9ab7c','#b08f62')); c.move_to(-20,1186); c.line_to(1100,1186); st(c,8)
    for j in range(-7,8): c.move_to(540+j*90,1190); c.line_to(540+j*300,1930); st(c,4,'#a98a5e')
    for y in(1240,1320,1440,1610,1830): c.move_to(-20,y); c.line_to(1100,y); st(c,4,'#a98a5e')
def piede(c,x,n):
    rr(c,x-92,PD-6,184,34,6); f_(c,'#e6e1d6',8); c.rectangle(x-78,PD+28,156,150); f_(c,'#d6cfc0',9); rr(c,x-98,PD+176,196,38,6); f_(c,'#e6e1d6',8)
    c.arc(x,PD+102,48,0,7); f_(c,'#ffffff',8); txt(c,str(n+1),x,PD+126,68,INK)
# piccioni posati: (statua, dx, dy rispetto ai piedi in unità statua, verso, fase)
PIC=[(0,20,-905,1,0.),(0,192,-664,-1,1.7),(1,40,-985,-1,.8),(1,-104,-440,1,2.6),(2,0,-898,1,3.1),(2,-126,-556,-1,.3),(4,-20,-905,-1,4.2),(4,130,-552,1,2.2)]
TERRA=[(70,1640,1.),(330,1620,-1),(560,1680,1.),(730,1630,1.),(950,1650,-1),(200,1760,1.),(480,1800,-1),(820,1770,1.)]
def scena(c,t,buio=0.,lad={},p4=None):
    piazza(c,t)
    for n,(x,y,v) in enumerate(TERRA): c.save(); c.translate(x,y+6); c.scale(1,.2); c.arc(0,0,48,0,7); c.restore(); col(c,'#7a5f3a',.4); c.fill(); piccione(c,x+14*math.sin(t*.7+n),y,.80,t,n*1.3,v)
    if buio: col(c,'#1a1430',.60*buio); c.rectangle(-900,-900,3000,3900); c.fill()
    for n,x in enumerate(XS):
        c.push_group(); piede(c,x,n); c.save(); c.translate(x,PD); c.scale(Z,Z); gente_statua(c,n,**(lad if n==LAD else {})); c.restore(); g=c.pop_group(); c.set_source(g); c.paint()
        if buio and n!=LAD: col(c,'#1a1430',.60*buio); c.mask(g)
    for n,dx,dy,v,p in PIC: piccione(c,XS[n]+dx*Z,PD+dy*Z,.62*(1+.35*buio*abs(math.sin(t*6))),t,p,v)
def draw(c,t):
    global LOGO
    i=max(j for j in range(9) if t>=S[j][0]-(.06 if j else 1)); e=t-S[i][0]; LOGO=i<7
    if i<5:
        q=.05*ease(t/S[4][0]); c.save(); c.translate(526,1050); c.scale(1+q,1+q); c.translate(-526,-1050); scena(c,t); c.restore()
        if i<=1: txt(c,'UNA NON È',510,250,96,st=INK,sw=28); txt(c,'UNA STATUA',510,356,96,Yl,st=INK,sw=28)
        if i in(2,3): txt(c,'CHI È IL LADRO?',510,300,96,Yl,st=INK,sw=28)
        if i==4:
            r=max(1,6-int(max(0,e))); f=e%1.0; p=1+.18*(1-out(f/.3)); c.save(); c.translate(510,300); c.scale(p,p); c.arc(0,0,104,0,7); col(c,INK); c.fill(); c.arc(0,0,88,-math.pi/2,-math.pi/2+2*math.pi*(1-cl(e/6.0))); c.set_line_width(15); col(c,'#ffe27a'); c.stroke(); txt(c,str(r),0,42,118); c.restore()
            if e>3: p=back((e-3)/.25); c.save(); c.translate(510,1502); c.scale(p,p); txt(c,'aiuto: non guardare',0,-34,62,Yl,st=INK,sw=20); txt(c,'solo le statue',0,38,62,Yl,st=INK,sw=20); c.restore()
        return
    if i<7:
        bu=ease((t-T(6,0)+.1)/.4) if i==6 else 0; p=back((t-S[5][0]+.05)/.25); c.save(); q=1.05; c.translate(526,1050); c.scale(q,q); c.translate(-526,-1050); scena(c,t,bu)
        c.save(); c.translate(XS[LAD],PD-640*Z-230+12*math.sin(t*8)); c.scale(p,p); c.move_to(-34,-80); c.line_to(34,-80); c.line_to(34,-10); c.line_to(72,-10); c.line_to(0,66); c.line_to(-72,-10); c.line_to(-34,-10); c.close_path(); f_(c,'#ff5a4f',11); c.restore()
        if t>T(6,2): 
            u=back((t-T(6,2))/.25); c.save(); c.translate(XS[LAD],PD-640*Z-60); c.scale(u,u); c.arc(0,0,92,0,7); st(c,24); c.arc(0,0,92,0,7); st(c,13,'#ffd23c'); c.restore()
        c.restore()
        if i==5: txt(c,'LA NUMERO 4!',510,310,110,Yl,st=INK,sw=30)
        elif t<T(6,2): txt(c,'QUI I PICCIONI',510,250,88,st=INK,sw=26); txt(c,'SI POSANO',510,350,88,Yl,st=INK,sw=26)
        else: txt(c,'QUI NO',510,310,120,'#ff6a5a',st='#ffffff',sw=26)
        return
    # primo piano del ladro
    z=ease((t-S[7][0]+.06)/.35); k=lerp(1.05,2.35,z); et=t-S[8][0]; dopo=et>.12
    sh=10*math.sin(t*70)*max(0,1-et/.45) if et>0 else 0
    c.save(); c.translate(lerp(526,540,z)+sh,lerp(1050,1010,z)); c.scale(k,k); c.translate(-lerp(526,XS[LAD],z),-lerp(1050,948,z))
    vv=ease((et-.12)/.25) if dopo else 0; tr=.5*math.sin(t*46) if not dopo else 0
    lad=dict(vivo=vv,occ='a' if et<0 or et>.6 else 'x',guarda=.0 if dopo else .15*math.sin(t*7),gy=-1 if not dopo else (.9 if et<1.2 else 0),bocca=1. if 0<et<.45 else .35 if dopo else 0,apri=ease((et-.1)/.2) if et>.1 else 0)
    c.save(); c.translate(tr,0); scena(c,t,0,lad); c.restore()
    # il piccione arriva e si posa in testa, poi scappa
    X,Y0=XS[LAD],PD-905*Z
    if et<0:
        u=ease((t-S[7][0]-.15)/.85); piccione(c,lerp(X+230,X+4,u),lerp(Y0-190,Y0,u)-20*math.sin(u*math.pi),.74,t,0,-1,1 if u<1 else 0)
        for n in range(2): 
            a=((t*1.3+n*.5)%1); c.new_path(); c.move_to(X+(34 if n else -40),PD-790*Z+a*40-9); c.curve_to(X+(44 if n else -30),PD-790*Z+a*40+4,X+(24 if n else -50),PD-790*Z+a*40+4,X+(34 if n else -40),PD-790*Z+a*40-9); col(c,'#5bc0f0',1-a); c.fill()
    else: piccione(c,X+4+et*520,Y0-20-et*30,.74,t,0,1,1)
    if et>.05: poof(c,X,PD-760*Z,(et-.05)/.9,150,'#d3d6db'); poof(c,X,PD-420*Z,(et-.1)/.9,170,'#c4c8d0')
    if et>.2:
        a=cl((et-.2)/.55); quadretto(c,X+6,lerp(PD-330*Z,PD-22,a*a)-(14*abs(math.sin((et-.75)*9))*math.exp(-(et-.75)*4) if et>.75 else 0),.74,.10*a)
    c.restore()
    if et<0: txt(c,'FERMO…',510,320,120,st=INK,sw=32)
    elif et<.75: p=back(et/.15); c.save(); c.translate(510,330); c.rotate(-.05); c.scale(p,p); txt(c,'ETCIÙ!',0,40,190,'#ff5a4f',st='#ffffff',sw=40); c.restore()
    else: p=back((et-.75)/.2); c.save(); c.translate(510,320); c.scale(p,p); txt(c,'…OPS.',0,36,150,Yl,st=INK,sw=36); c.restore()
Yl='#ffe08a'; LOGO=1
eff=[(0,'pop'),(T(0,2),'thud'),(S[1][0],'pop'),(T(1,2),'pop'),(S[3][0],'tick')]+[(S[4][0]+k,'tick') for k in range(6)]+[(S[4][0]+3,'pop'),(S[5][0],'ding'),(S[6][0],'whoosh')]+[(T(6,1)+k*.2,'pop') for k in range(4)]+[(T(6,2),'thud'),(S[7][0],'whoosh'),(S[7][0]+.3,'ali'),(S[7][0]+.6,'ali'),(S[8][0]+.1,'thud'),(S[8][0]+.15,'whoosh'),(S[8][0]+.3,'ali'),(S[8][0]+.75,'thud'),(S[8][0]+1.0,'tick')]
_v=base.sfx
def ali(): t=np.arange(int(.35*SR))/SR; r=np.random.default_rng(2).normal(size=len(t)); r=np.convolve(r,np.ones(12)/12,'same'); return (.35*r*(np.maximum(0,np.sin(2*np.pi*14*t))**2)*np.exp(-t*3)).astype(np.float32)
base.sfx=lambda k: ali() if k=='ali' else _v(k)
KS={'cinque','statua','ladro','quadro','quale','qual','ferme','grigie','serissime','tradisce','sei','quattro','piccioni','vere','nemmeno','uno'}
_f=serie.firma; serie.firma=lambda c,W,x,y,*a:_f(c,W,60,110) if LOGO else None
_cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,x,1478,s,m,acc,ks)
if __name__=='__main__':
    monta('statue',draw,vo,eff,'Mas Cafe',5,[0.02,T(1,1,.5),T(2,1,.5),S[4][0]+1.5,S[4][0]+4.5,T(5,0,.6),T(6,1,.6),T(6,2,.7),T(7,0,.5),T(7,1,.8),S[8][0]+.3,FIN-.3],KS)
