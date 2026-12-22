"""«Lo scanner delle parole» – controllo in aeroporto: ogni vestito tolto confessa da dove viene il suo nome."""
from kit import *
DUR=24.0; PA_,PS_=14.55,1.0   # pausa di lettura sui jeans
def tempo(t): return t if t<PA_ else PA_ if t<PA_+PS_ else t-PS_
def inv(T): return T if T<=PA_ else T+PS_
SK,SK2,NAVY='#e8b08a','#d2946c','#1c2340'
S=[2.1,6.3,10.7,15.1]
# ---- vestiti (origine = attacco sul corpo). x=None colori veri, altrimenti radiografia
def riemp(c,h,x,al=.55):
    if x: col(c,x,al); c.fill_preserve(); c.set_line_width(5); col(c,x,1); c.stroke()
    else: (col(c,h) if isinstance(h,str) else h()); c.fill()
def cappello(c,x=None):
    c.new_path(); c.save(); c.scale(1,.2); c.arc(0,0,150,0,7); c.restore(); riemp(c,'#efe2bd',x)
    c.move_to(-84,-4); c.curve_to(-88,-86,-60,-104,-22,-92); c.curve_to(-6,-84,6,-84,22,-92); c.curve_to(60,-104,88,-86,84,-4); c.curve_to(40,14,-40,14,-84,-4); c.close_path(); riemp(c,'#f8efd2',x)
    c.move_to(-86,-10); c.curve_to(-40,10,40,10,86,-10); c.line_to(86,-34); c.curve_to(40,-14,-40,-14,-86,-34); c.close_path(); riemp(c,'#2b2733',x)
def cravatta(c,x=None):
    c.move_to(-20,0); c.line_to(20,0); c.line_to(13,32); c.line_to(-13,32); c.close_path(); riemp(c,'#b81f38',x)
    c.move_to(-13,32); c.line_to(13,32); c.line_to(32,170); c.line_to(0,206); c.line_to(-32,170); c.close_path(); riemp(c,'#d92c48',x)
    if not x:
        c.save(); c.move_to(-13,32); c.line_to(13,32); c.line_to(32,170); c.line_to(0,206); c.line_to(-32,170); c.close_path(); c.clip()
        for k in range(6): linea(c,[(-40,70+k*32),(40,40+k*32)],8,'#ffd98a')
        c.restore()
def gambe_j(c): c.move_to(-104,0); c.line_to(104,0); c.line_to(100,176); c.line_to(20,176); c.line_to(0,72); c.line_to(-20,176); c.line_to(-100,176); c.close_path()
def jeans(c,x=None):
    gambe_j(c); riemp(c,lambda:lg(c,0,0,0,180,(0,'#3f72b8'),(1,'#29508c')),x)
    k=x or '#e8b65a'
    linea(c,[(-104,22),(104,22)],4,k); linea(c,[(0,22),(0,66)],4,k)
    for q in(-1,1): linea(c,[(q*36,24),(q*46,54),(q*70,58),(q*100,54)],4,k); linea(c,[(q*92,70),(q*90,170)],3,k,.7)
    if not x:
        for q in(-1,1): c.rectangle(q*60-40,164,80,14); col(c,'#8fb4e6'); c.fill()
def mutande(c,x=None):
    c.move_to(-104,0); c.line_to(104,0); c.line_to(108,84); c.line_to(16,84); c.line_to(0,60); c.line_to(-16,84); c.line_to(-108,84); c.close_path(); riemp(c,'#fff6ee',x)
    c.rectangle(-104,0,208,16); riemp(c,'#e0435c',x)
    for X,Y in((-72,46),(-28,38),(30,40),(74,48),(-50,68),(52,70)):
        c.save(); c.translate(X,Y); c.scale(.8,.8); c.move_to(0,12); c.curve_to(-24,-6,-10,-20,0,-7); c.curve_to(10,-20,24,-6,0,12); c.close_path(); col(c,x or '#e0435c'); c.fill(); c.restore()
CX,PY=400,1385      # piedi del viaggiatore
def uomo(c,t,T):
    """T = tempo; il viaggiatore perde i pezzi"""
    ha=lambda i:T<S[i]; bipp=T<1.5 or 14.9<T<16.2
    tr=math.sin(t*46)*4 if bipp else 0
    ombra(c,CX,PY+4,170,26)
    c.save(); c.translate(CX+tr,PY)
    fine=T>S[3]; v=ease((T-S[3]-3.0)/.5)
    # gambe
    for q in(-1,1):
        linea(c,[(q*54,-160),(q*54,-22)],50,SK2 if q>0 else SK)
        if not ha(2):
            for k in range(5): linea(c,[(q*54-14+k%2*16,-120+k*15),(q*54-20+k%2*16,-110+k*15)],3,'#7a4a34')
            linea(c,[(q*54,-62),(q*54,-22)],52,'#2f9e8f'); linea(c,[(q*54-22,-54),(q*54+22,-54)],7,'#ffd98a')
        c.move_to(q*54-34,0); c.curve_to(q*54-40,-40,q*54+34,-40,q*54+36+(12 if q>0 else 0),0); c.close_path(); col(c,'#5a3421' if ha(2) else '#2f9e8f'); c.fill()
    c.save(); c.translate(0,-196)
    mutande(c)
    if ha(2): jeans(c)
    c.restore()
    # busto a pera
    c.move_to(-104,-180); c.curve_to(-150,-250,-112,-360,-70,-392); c.curve_to(-30,-410,30,-410,70,-392); c.curve_to(112,-360,150,-250,104,-180); c.curve_to(50,-164,-50,-164,-104,-180); c.close_path()
    lg(c,-130,0,130,0,(0,'#ffffff'),(.65,'#eef3fa'),(1,'#c4d2e6')); c.fill()
    for k in range(3): ell(c,0,-330+k*52,5,5,'#9fb2cc')
    # braccia: su (panico), sul corpo, a coprirsi alla fine
    su=1-ease((T-1.7)/.3) if T<3 else (1 if 14.9<T<15.9 else 0); cop=ease((T-15.9)/.25) if T>15.9 else 0
    for i in range(3):
        su=max(su,.55*math.sin(cl((T-S[i]+.25)/.7)*math.pi))
    for q in(-1,1):
        s0=(q*96,-352); mano=(lerp(lerp(q*158,q*172,su),q*70,cop),lerp(lerp(-196,-520,su),-150,cop)); gom=(lerp(lerp(q*170,q*196,su),q*170,cop),lerp(lerp(-270,-400,su),-240,cop))
        linea(c,[s0,gom,gom,mano],46,'#d8e2f0' if q>0 else '#eef3fa'); ell(c,*mano,29,27,SK)
        if su>.6: 
            for k in(-1,0,1): linea(c,[mano,(mano[0]+k*17,mano[1]-34)],13,SK)
    # testa
    c.save(); c.translate(0,-478+math.sin(t*3)*3); c.rotate(math.sin(t*2.2)*.03+(math.sin(t*20)*.07 if 15.9<T<17 else 0))
    linea(c,[(0,60),(0,96)],54,SK2)
    c.move_to(-24,84); c.line_to(0,98); c.line_to(-40,116); c.close_path(); c.move_to(24,84); c.line_to(0,98); c.line_to(40,116); c.close_path(); col(c,'#ffffff'); c.fill()
    for q in(-1,1): ell(c,q*88,4,19,24,SK2)
    c.move_to(-86,0); c.curve_to(-86,-116,86,-116,86,0); c.curve_to(90,60,50,92,0,92); c.curve_to(-50,92,-90,60,-86,0); c.close_path(); lg(c,-80,0,90,0,(0,'#f2be9a'),(.6,SK),(1,SK2)); c.fill()
    if not ha(1):
        for q in(-1,1): linea(c,[(q*84,-16),(q*92,-34),(q*82,-52),(q*70,-58)],14,'#4a3226')
        for k in(-1,0,1): linea(c,[(k*12,-84),(k*14-4,-112),(k*18+8,-116),(k*22+6,-104)],5,'#4a3226')
        ell(c,-30,-58,16,8,'#ffffff',.5)
    paura=bipp or su>.4
    gx=(9 if S[0]<T<15 else 0); gy=-7 if T>17.6 else (7 if cop else 0)
    if v and T>19.6: gx,gy=-10,9
    for q in(-1,1):
        r=25 if paura else 20
        if (t+.5)%2.9<.1 and not paura: linea(c,[(q*34-16,-8),(q*34+16,-8)],6,INK)
        else: ell(c,q*34,-10,r,r*1.1,'#ffffff'); ell(c,q*34+gx,-10+gy,9,10,INK); ell(c,q*34+gx+3,-14+gy,3,3,'#ffffff')
        linea(c,[(q*18,-46-(12 if paura else 0)+(6 if T>19.6 else 0)),(q*52,-50-(8 if paura else 0)-(4 if T>19.6 else 0))],10,'#4a3226')
    ell(c,0,20,18,24,SK2)
    if paura: ell(c,0,68,15,16,'#7a1f2b')
    elif T>19.6: linea(c,[(-26,66),(-12,76),(10,76),(28,60)],7,'#7a1f2b')
    else: linea(c,[(-16,70),(16,70)],7,'#7a1f2b')
    for q in(-1,1): c.move_to(0,40); c.curve_to(q*20,30,q*46,44,q*58,34); c.curve_to(q*52,62,q*20,62,0,52); c.close_path(); col(c,'#4a3226'); c.fill()
    if T>15.9:
        for q in(-1,1): ell(c,q*58,26,17,11,'#e0435c',.45)
        u=(t*1.1)%1; ell(c,80,-60+u*70,7,11,'#8fd9f5',1-u)
    if ha(1): c.save(); c.translate(0,-56); cappello(c); c.restore()
    c.restore()
    if ha(0): c.save(); c.translate(0,-380); cravatta(c); c.restore()
    c.restore()
def cane(c,t,T):
    x,y=170,1492; k=ease((T-20.35)/.45); ombra(c,x+10,y+4,150,24)
    fiuta=17.9<T<20.35
    c.save(); c.translate(x+26*ease((T-17.9)/.4)+70*k,y-70); c.rotate(-k*1.62) if k<1 else c.rotate(-1.62); c.translate(0,70*(1-k*.55))
    B,B2,W='#c9813f','#a5632a','#fff4e4'
    if k>.9: c.rotate(math.sin(t*30)*.02)
    wg=math.sin(t*(16 if T<20 else 0))*18
    linea(c,[(-74,-40),(-120,-60),(-128+wg*.4,-110),(-112+wg,-138)],20,B2)
    c.move_to(-86,0); c.curve_to(-110,-96,-50,-160,10,-168); c.curve_to(70,-160,78,-60,70,0); c.close_path(); lg(c,-90,0,80,0,(0,B2),(.5,B),(1,'#d9934f')); c.fill()
    ell(c,30,-70,32,56,W)
    for X in(-52,20,54): linea(c,[(X,-40),(X,-10)],28,B if X<0 else W); ell(c,X+8,-8,24,12,W)
    c.save(); c.translate(34,-196+(5*math.sin(t*22) if fiuta else 0)); c.rotate(-.16 if fiuta else math.sin(t*2)*.05)
    # muso di profilo tre quarti
    c.move_to(-62,8); c.curve_to(-66,-70,40,-82,56,-30); c.curve_to(110,-22,122,10,104,26); c.curve_to(70,48,-50,66,-62,8); c.close_path(); col(c,B); c.fill()
    c.move_to(30,-52); c.curve_to(70,-30,118,-16,106,22); c.curve_to(80,44,40,46,18,40); c.curve_to(34,10,22,-20,30,-52); c.close_path(); col(c,W); c.fill()
    ell(c,106,-6,18,14,INK); ell(c,101,-11,5,4,'#ffffff',.7)
    if k>.5:
        ell(c,26,-22,19,20,'#ffffff'); c.new_path()
        for n in range(40): a=n*.36+t*7; c.line_to(26+math.cos(a)*n*.42,-22+math.sin(a)*n*.42)
        c.set_line_width(4); col(c,INK); c.stroke()
        linea(c,[(74,34),(84,60),(100,66),(104,50)],16,'#ef7f86')
    else:
        r=17 if T>19.4 else 13; ell(c,28,-22,r,r*1.15,'#ffffff'); ell(c,32+(3 if fiuta else 0),-24,8,9,INK)
        linea(c,[(54,30),(70,40),(84,38),(96,28)],5,INK)
    c.move_to(-36,-50); c.curve_to(-96,-40,-92,50,-60,62); c.curve_to(-28,56,-24,-10,-18,-46); c.close_path(); col(c,B2); c.fill()
    c.restore()
    c.move_to(-4,-150); c.line_to(76,-142); c.line_to(40,-96); c.close_path(); col(c,'#2f9e8f'); c.fill()
    c.restore()
    if k>.9:
        for n in range(3): a=t*3+n*2.1; sx=x-60+math.cos(a)*66; stella(c,sx,1330+math.sin(a)*18,15,'#ffd98a')
def stella(c,x,y,r,k):
    c.new_path()
    for i in range(10): a=-math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.45; c.line_to(x+math.cos(a)*q,y+math.sin(a)*q)
    c.close_path(); col(c,k); c.fill()
def fondo(c,t):
    lg(c,0,0,0,1400,(0,'#0c2436'),(1,'#1f5468')); c.paint()
    # vetrata sulla pista
    c.save(); rr(c,-40,660,1160,560,10); c.clip(); lg(c,0,660,0,1220,(0,'#2b3f7a'),(.55,'#c8658a'),(.8,'#f7a764'),(1,'#ffd98a')); c.paint()
    for n,(x,y,s) in enumerate(((120,760,1.),(560,720,.7),(900,800,1.2))): 
        for d in(-60,0,56): ell(c,(x+d*s+t*9)%1240-80,y+abs(d)*.15,60*s,17*s,'#ffd9c9',.35)
    ax=-260+t*62; c.save(); c.translate(ax,1010-t*7); c.rotate(-.1); c.scale(1.1,1.1)
    c.move_to(-120,0); c.curve_to(-60,-30,80,-32,120,0); c.curve_to(80,22,-80,22,-120,0); c.close_path(); col(c,'#f4f7fb'); c.fill(); c.move_to(-112,-4); c.line_to(-140,-60); c.line_to(-104,-56); c.line_to(-70,-14); c.close_path(); col(c,'#e0435c'); c.fill(); c.move_to(-10,4); c.line_to(-70,60); c.line_to(-40,60); c.line_to(44,6); c.close_path(); col(c,'#c4d2e6'); c.fill()
    for k in range(7): ell(c,-50+k*19,-9,5,6,'#2b3f7a')
    c.restore()
    c.rectangle(0,1150,1080,80); col(c,'#26344f'); c.fill(); c.restore()
    for x in(-6,356,718,1074): c.rectangle(x,650,14,580); col(c,'#0c2436'); c.fill()
    lg(c,0,1225,0,1920,(0,'#b7c6cf'),(1,'#7f95a3')); c.rectangle(0,1225,1080,700); c.fill()
    for k in range(-6,14): linea(c,[(540+(k*160-540)*.6,1225),(540+(k*160-540)*2.2,1920)],3,'#ffffff',.25)
    for y in(1290,1400,1580): linea(c,[(0,y),(1080,y)],3,'#ffffff',.25)
def arco(c,T,dietro):
    on=(T%.36<.2) if (T<1.7 or 14.9<T<16.2) else False; k='#ff3b4e' if on or T>20.3 and T%.5<.3 else '#5fe0a8'
    x0,x1,y0=CX-226,CX+226,738
    if dietro:
        c.rectangle(x0,y0,x1-x0,PY-y0); col(c,'#8fe6ff' if not on else '#ff3b4e',.10 if not on else .22); c.fill()
        c.save(); c.translate(CX,PY); c.scale(1,.14); c.arc(0,0,270,0,7); c.restore(); col(c,'#30404f'); c.fill(); return
    for x in(x0-34,x1-14): rr(c,x,y0,48,PY-y0+22,14); lg(c,x,0,x+48,0,(0,'#f5f8fb'),(1,'#aebdca')); c.fill(); rr(c,x+18,y0+70,12,PY-y0-110,6); col(c,k); c.fill()
    rr(c,x0-34,y0-20,x1-x0+68,74,20); lg(c,0,y0-20,0,y0+54,(0,'#ffffff'),(1,'#b9c8d4')); c.fill()
    rr(c,CX-120,y0-4,240,42,12); col(c,'#1c2340'); c.fill(); txt(c,'BIP  BIP  BIP' if on else 'CONTROLLO',CX,y0+28,30,k)
    if on or (T>20.3 and T%.5<.3): c.save(); c.translate(CX,y0+18); rg(c,0,0,420,(0,'#ff3b4e88'),(1,'#ff3b4e00')); c.arc(0,0,420,0,7); c.fill(); c.restore()
    if 16.2<T<17.6:   # raggio che scende sulle mutande
        y=lerp(y0+60,PY-10,(T-16.2)/1.4); lg(c,0,y-60,0,y+6,(0,'#5fe0ff00'),(1,'#5fe0ffaa')); c.rectangle(x0+14,y-60,x1-x0-28,66); c.fill(); linea(c,[(x0+14,y),(x1-14,y)],6,'#d6fbff')
def nastro(c,t,T,parte):
    y=1196
    if parte==0:
        ombra(c,900,1440,330,36); c.rectangle(668,y+40,460,200); lg(c,0,y+40,0,y+240,(0,'#4b5c6c'),(1,'#2a3642')); c.fill()
        rr(c,640,y,500,46,23); col(c,'#1b222b'); c.fill()
        for k in range(12): X=640+((k*46+t*70)%506); linea(c,[(X,y+8),(X-8,y+38)],4,'#55636f') if 660<X<1080 else None
        for X in(720,840,960): ell(c,X,y+92,20,20,'#7f95a3'); ell(c,X,y+92,8,8,'#2a3642')
    else:
        rr(c,838,y-262,330,290,26); lg(c,838,0,1100,0,(0,'#eef3f7'),(1,'#a9bac8')); c.fill(); rr(c,838,y-196,40,204,10); col(c,'#1b222b'); c.fill()
        for k in range(6): c.rectangle(839+k*6.4,y-190,4.6,196+4*math.sin(t*6+k)); col(c,'#55636f'); c.fill()
        ell(c,960,y-130,46,46,'#ffd23f'); 
        for a in range(3): c.move_to(960,y-130); c.arc(960,y-130,38,a*2.094-.5,a*2.094+.5); c.close_path(); col(c,'#1c2340'); c.fill()
        ell(c,960,y-130,11,11,'#ffd23f')
def volo(c,T):
    for i,(f,(x0,y0)) in enumerate(((cravatta,(CX,PY-380)),(cappello,(CX,PY-534)),(jeans,(CX,PY-196)))):
        e=T-S[i]
        if not 0<=e<1.15: continue
        q=ease(e/.55); x1,y1=732,(1194 if i==1 else 1100 if i==0 else 1090)
        if e<.55: x,y,r=lerp(x0,x1,q),lerp(y0,y1,q)-math.sin(q*math.pi)*170,q*6.283
        else: x,y,r=lerp(x1,960,ease((e-.55)/.55)),y1,0
        c.save()
        if e>=.55: c.rectangle(0,0,858,1920); c.clip()
        c.translate(x,y); c.rotate(r); 
        if i==0 and e>.4: c.translate(-90,70); c.rotate(-1.57*ease((e-.4)/.15)); c.scale(.95,.95)
        if i==2: c.scale(.8,.62 if e>.55 else .8)
        f(c); c.restore()
PAR=[('CRAVATTA',None,'CROAZIA',['La portavano al collo','i soldati croati'],cravatta,(1.18,-116)),
     ('CAPPELLO PANAMA','PANAMA?','ECUADOR',['Si chiama Panama,','ma nasce in Ecuador'],cappello,(1.25,52)),
     ('JEANS','AMERICA?','GENOVA',['Il nome viene da','«Gênes»: Genova,','in francese'],jeans,(1.32,-112)),
     ('MUTANDE',None,'DA CAMBIARE',['È latino: «mutandae»'],mutande,(1.45,-58))]
def monitor(c,t,T):
    x,y,w,h=70,196,866,456
    for X in(260,746): c.rectangle(X-7,0,14,y+10); col(c,'#0a1826'); c.fill()
    rr(c,x-18,y-18,w+36,h+36,34); col(c,'#0a1826'); c.fill(); c.save(); rr(c,x,y,w,h,20); c.clip(); lg(c,x,y,x+w,y+h,(0,'#062b3a'),(1,'#0a4152')); c.paint()
    for k in range(0,w,58): linea(c,[(x+k,y),(x+k,y+h)],1.5,'#5fe0ff',.13)
    for k in range(0,h,58): linea(c,[(x,y+k),(x+w,y+k)],1.5,'#5fe0ff',.13)
    i=max([j for j in range(4) if T>=S[j]+(.75 if j<3 else 1.1)],default=-1); CC=x+w/2
    if T<S[0]+.75 or 14.85<T<S[3]+1.1:
        on=T%.36<.24
        if on: col(c,'#c3172d',.85); c.paint()
        if T<5: 
            p=1+.05*math.sin(T*18); txt(c,'SI TOLGA TUTTO!',CC,y+190,92*p,'#ffffff',st='#3d0510',sw=16)
            txt(c,'Ogni vestito confessa',CC,y+310,54,'#ffd98a',st='#3d0510',sw=12); txt(c,'un segreto',CC,y+376,54,'#ffd98a',st='#3d0510',sw=12)
        else: txt(c,'ANCORA?!',CC,y+190,104,'#ffffff',st='#3d0510',sw=16); txt(c,'Che cosa è rimasto…',CC,y+330,58,'#ffd98a',st='#3d0510',sw=12)
    elif i>=0:
        n,dub,ver,sp,f,(sc,oy)=PAR[i]; e=T-S[i]-(.75 if i<3 else 1.1); r1=.75 if dub is None else 1.55
        if i==3: r1=1.35
        X=x+198
        c.save(); c.translate(X,y+h/2+oy*sc); 
        if i==0: c.rotate(.0)
        c.scale(sc,sc)
        if i==2: c.translate(0,-36); c.scale(.96,1.38)
        c.push_group(); f(c,'#ff9d3f' if i in(1,3) else '#46e6c4'); c.pop_group_to_source(); 
        yy=(lerp(-1,1,cl(e/.6))*h/2-oy*sc)/sc; c.rectangle(-300,-600,600,600+yy); c.save(); c.clip(); c.paint(); c.restore(); c.restore()
        if e<.6: Y=y+lerp(0,h,e/.6); linea(c,[(x,Y),(x+396,Y)],6,'#d6fbff')
        TX=x+612; 
        def fit(s,sz,mw=470):
            font(c,'Inter ExtraBold',sz)
            while wid(c,s)>mw: sz-=1; font(c,'Inter ExtraBold',sz)
            return sz
        if e<r1 and dub and e>.35:
            txt(c,n,TX,y+96,fit(n,54),'#9fe9ff'); txt(c,dub,TX,y+236,fit(dub,92),'#ffffff')
            if e>.95: c.save(); c.translate(TX,y+212); c.rotate(-.16); c.scale(back((e-.95)/.18),back((e-.95)/.18)); rr(c,-130,-72,260,144,18); col(c,'#e0435c'); c.fill(); txt(c,'NO',0,38,112,'#ffffff'); c.restore()
        elif e<r1: txt(c,n,TX,y+96,fit(n,60),'#9fe9ff'); txt(c,'viene da…' if i<2 else 'vengono da…',TX,y+230,62,'#ffffff')
        else:
            q=e-r1; txt(c,n,TX,y+96,fit(n,60),'#9fe9ff')
            if i<3:
                p=back(q/.25); c.save(); c.translate(TX,y+212); c.scale(p,p); z=fit(ver,98); txt(c,ver,0,z*.35,z,'#ffd23f',st='#062b3a',sw=10); c.restore()
                for j,l in enumerate(sp): txt(c,l,TX,y+(330 if len(sp)<3 else 312)+j*(54 if len(sp)<3 else 50),fit(l,45),'#ffffff')
            else:
                txt(c,'latino «mutandae»:',TX,y+168,fit('latino «mutandae»:',46),'#ffffff')
                if q>.8:
                    p=back((q-.8)/.25); c.save(); c.translate(TX,y+306); c.scale(p,p); z=fit('CAMBIARE',98); txt(c,'DA',0,-34,z,'#ffd23f',st='#062b3a',sw=10); txt(c,'CAMBIARE',0,z*.75,z,'#ffd23f',st='#062b3a',sw=10); c.restore()
    c.restore()
def fetore(c,t,T):
    u=T-18.7
    if u<0: return
    for n in range(4):
        q=((u*.55+n*.25)%1); 
        if u*.55+n*.25<n*.25+.02: continue
        a=math.sin(q*math.pi)*.75*ease(u/.4); X=CX-128+n*84; Y=1300-q*230
        c.move_to(X,Y); c.curve_to(X-36,Y-26,X+36,Y-52,X,Y-80); c.curve_to(X-34,Y-104,X+30,Y-126,X+4,Y-150); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(30); col(c,'#5d8f22',a*.45); c.stroke_preserve(); c.set_line_width(15); col(c,'#b7e05a',a); c.stroke()
def draw(c,t,W,H):
    T=tempo(t); c.save()
    if T<1.5: c.translate(math.sin(T*70)*3,0)
    fondo(c,t); nastro(c,t,T,0); arco(c,T,True); uomo(c,t,T); arco(c,T,False); volo(c,T); nastro(c,t,T,1); cane(c,t,T); fetore(c,t,T); monitor(c,t,T); c.restore()
    firma(c,W,70,118)
    if T>21.0: fumetto(c,['Da quanto','non le','cambia?'],795,815,(800,676),back((T-21.0)/.22),54)
eff=[(k*.36,'bip') for k in range(5)]+[(14.9+k*.36,'bip') for k in range(4)]
for i in range(3): eff+=[(S[i],'whoosh'),(S[i]+.55,'pop'),(S[i]+.8,'tick'),(S[i]+.75+(.95 if i else 9),'no'),(S[i]+.75+(1.55 if i else .75),'ding')]
eff=[e for e in eff if e[0]<DUR]+[(16.2,'whoosh'),(17.5,'tick'),(S[3]+1.1+1.35+.8,'ding'),(18.75,'puzza'),(20.45,'thud'),(21.0,'pop')]
eff=[(inv(a),k) for a,k in eff]
if __name__=='__main__': fai('scanner',draw,DUR,eff,'Mas Cafe.mp3',14,[0,14.9,2.35,4.8,8.2,9.6,13.6,16.6,18.8,22])
