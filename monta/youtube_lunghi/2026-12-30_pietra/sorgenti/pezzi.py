"""Pezzi disegnati per «La pietra che ha spostato il Belgio» (30/12/2026): pietra che parla, bosco a strati, mappe, contadino di cartone, trattore, municipi, giornali."""
from banco import *
import functools
CP='Fraunces'
_BG={}
def sfondo(nome,f,c,q=1.35):
    """sfondo fermo (2400x1350, margine 240/135) disegnato una volta sola"""
    if nome not in _BG:
        if len(_BG)>7: _BG.pop(next(iter(_BG)))
        S=C.ImageSurface(C.FORMAT_ARGB32,int(2400*q),int(1350*q)); k=C.Context(S); k.scale(q,q); k.translate(240,135); f(k); S.flush(); _BG[nome]=S
    else: _BG[nome]=_BG.pop(nome)
    c.save(); c.translate(-240,-135); c.scale(1/q,1/q); c.set_source_surface(_BG[nome],0,0); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
def P_(c,x,y,s,P,t,**k): ombra_t(c,x,y+4,130*s); c.save(); c.translate(x,y); c.scale(s,s); pers(c,P,t,**k); c.restore()
def su(c,x,y,s,f,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(.001,s),max(.001,abs(s))); f(); c.restore()
REG={}
def pop(t,t0,d=.3):
    REG[round(t0,2)]=REG.get(round(t0,2)) or 'pop'
    return back((t-t0)/d) if t>t0 else 0
def dopo(t,t0,d=.5): return ease((t-t0)/d)
# ------------------------------------------------- bandiere
def band(c,x,y,w,h,k,t,onda=8):
    n=18; o=lambda u:onda*u*math.sin(t*4.5-u*5)
    D=dict(be=('v','#1a1a1a','#f7cf3c','#e0333f'),fr=('v','#2546a0','#ffffff','#e23a45'),nl=('o','#c8323c','#ffffff','#2a4c9a'),de=('o','#1a1a1a','#d8323c','#f4c542'))[k]
    for i in range(n):
        c.save(); c.translate(x,y+o((i+.5)/n)); c.rectangle(i*w/n-.5,-2,w/n+1.2,h+4); c.clip()
        for j,q in enumerate(D[1:]):
            c.rectangle(*( (j*w/3,0,w/3+1,h) if D[0]=='v' else (0,j*h/3,w,h/3+1))); col(c,q); c.fill()
        c.restore()
    c.move_to(x,y)
    for i in range(n+1): c.line_to(x+i*w/n,y+o(i/n))
    for i in range(n,-1,-1): c.line_to(x+i*w/n,y+h+o(i/n))
    c.close_path(); st(c,7)
def asta(c,x,y,h,k,t,w=200,fh=132):
    c.move_to(x,y); c.line_to(x,y-h); st(c,18); c.move_to(x,y); c.line_to(x,y-h); st(c,8,'#efe6d0'); ell(c,x,y-h-8,12,12); fs(c,G,6); band(c,x+6,y-h+14,w,fh,k,t)
# ------------------------------------------------- la pietra
def pietra(c,x,y,s,t,occ='n',b=0,umore=0,gx=0,gy=0,data=1,viso=1,lett=None,rot=0,muschio=1,bl=None,tag=None):
    """origine = base al centro; alta 330, larga 220"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    def p(): poly(c,[(-108,0),(-112,-210),(-112,-318,-70,-338,0,-338),(74,-338,112,-314,110,-206),(106,0)])
    p(); forma(c,'#b3aea2',10,34,.20); c.save(); p(); c.clip()
    r=random.Random(4)
    for i in range(46): ell(c,r.uniform(-104,104),r.uniform(-330,-6),r.uniform(2,6),r.uniform(2,5)); col(c,'#8d8778' if i%2 else '#d0ccc0',.6); c.fill()
    for P in([(-60,-330),(-52,-300),(-66,-276)],[(96,-120),(74,-104),(80,-80)],[(-104,-70),(-84,-60)]): poly(c,P,0); st(c,4,'#857e70')
    if muschio:
        for a,q,z in((-104,-8,52),(-66,2,34),(-112,-52,26),(98,0,30),(74,-332,40),(104,-306,26)): ell(c,a,q,z,z*.72); col(c,'#7f9b4a',.95); c.fill()
        for a,q,z in((-108,-22,22),(82,-338,18)): ell(c,a,q,z,z*.7); col(c,'#a3bb62'); c.fill()
    c.restore(); p(); st(c,10)
    if data: 
        for d,k in((3,'#e0dccf'),(0,'#4f4a40')): txt(c,'1819',d,-34+d,74,k,f='Fraunces 9pt Black' if 0 else ID)
    if lett: 
        for d,k in((4,'#e0dccf'),(0,'#4f4a40')): txt(c,lett,d,-140+d,190,k,f=ID)
    if viso:
        ey=-214
        if bl is None: bl=(t%3.7)<.12
        for q in(-1,1):
            X=q*42
            if bl and occ!='c' or occ=='f': c.arc(X,ey-6,19,PI*.12,PI*.88); st(c,8); continue
            r_=30 if occ=='g' else 25; ell(c,X,ey,r_,r_*1.06); fs(c,'#ffffff',7); ell(c,X+gx*11,ey+gy*11,11,12); col(c,INK); c.fill(); ell(c,X+gx*11+4,ey+gy*11-4,4,4); col(c,'#ffffff'); c.fill()
            if occ=='s':
                c.save(); ell(c,X,ey,r_,r_*1.06); c.clip(); c.rectangle(X-50,ey-50,100,42); col(c,'#b3aea2'); c.fill(); c.restore(); c.move_to(X-r_,ey-8); c.line_to(X+r_,ey-8); st(c,7)
        i,o={-1:(-10,8),0:(0,0),1:(2,-3),2:(12,-6)}[umore]
        for q in(-1,1): c.move_to(q*20,ey-46+i-(8 if occ=='g' else 0)); c.line_to(q*66,ey-48+o-(8 if occ=='g' else 0)); st(c,13,'#5f7a34')
        my=-146
        if b>.08: ell(c,0,my+3,20+8*b,5+20*b); fs(c,'#5a2030',7)
        elif umore==1: c.arc(0,my-22,32,.45,PI-.45); st(c,8)
        elif umore==-1: c.arc(0,my+26,28,PI+.5,2*PI-.5); st(c,8)
        else: c.move_to(-22,my); c.line_to(22,my-2); st(c,8)
    c.restore()
def bocca(t,k): return parla(t,k)
# ------------------------------------------------- bosco a strati
PB=[('#f6f0c4','#cfe6b0','#8cc07a'),('#dfe9ee','#c2d2d6','#8fa7a4'),('#2b3560','#23305a','#141d3d'),('#f3dfa6','#cfd8a0','#8fae72')]   # primavera, inverno, notte, autunno
def _fondo(k,v):
    a,b,d=PB[v]; grad(k,0,0,0,900,[(0,a),(.6,b),(1,d)]); k.rectangle(-300,-200,2600,1500); k.fill()
    if v!=2: alone(k,1150,220,760,'#fff6cf',.85)
    else: ell(k,1420,190,84,84); col(k,'#fdf3c8'); k.fill(); alone(k,1420,190,420,'#fdf3c8',.35)
    r=random.Random(7)
    for i in range(30):
        x=-260+i*86+r.uniform(-20,20); w=r.uniform(12,24); k.rectangle(x,-160,w,1000); col(k,mix(d,('#5d8a52','#7d9490','#18224a','#5d7a52')[v],.45)); k.fill()
def _medio(k,v):
    r=random.Random(11); T=('#7a6248','#74706c','#1b2347','#7a5a3e')[v]
    for i in range(15):
        x=-250+i*172+r.uniform(-40,40); w=r.uniform(34,56); poly(k,[(x-w/2,-200),(x-w/2,760),(x-w*.9,850),(x+w*.9,850),(x+w/2,760),(x+w/2,-200)]); col(k,mix(T,PB[v][2],.35)); k.fill_preserve(); st(k,5,mix(INK,PB[v][2],.35))
    if v!=1:
        F=(('#7fbf5a','#9ad06a','#68ad50','#b6dc7c'),None,('#1f2c58','#26356a','#1a2650','#223060'),('#c98f3e','#a8a04a','#d0a24a','#7f9a4c'))[v]
        for i in range(44): ell(k,-260+r.uniform(0,2500),r.uniform(-190,130),r.uniform(80,140),r.uniform(60,100)); col(k,F[i%4]); k.fill()
def _suolo(k,v):
    g=(('#8fc262','#5f9444'),('#eef3f5','#b9cad0'),('#27345f','#141c3c'),('#b98a4a','#8a6236'))[v]; k.move_to(-300,830); k.curve_to(300,770,900,850,1300,800); k.curve_to(1700,770,2000,830,2300,800); k.line_to(2300,1400); k.line_to(-300,1400); k.close_path(); grad(k,0,780,0,1250,[(0,g[0]),(1,g[1])]); k.fill_preserve(); st(k,8)
    r=random.Random(3); L=(('#a5d676','#6fa84e','#fdfdf2','#f3d9ea'),('#ffffff','#d5e2e6','#ffffff','#c5d6dc'),('#35457a','#1f2b54','#30406f','#1a2448'),('#d9a348','#c4652f','#e6c266','#8f5a2c'))[v]
    for i in range(150):
        x,y=r.uniform(-280,2280),r.uniform(850,1200); k.save(); k.translate(x,y); k.rotate(r.uniform(0,3)); k.scale(1,.5); ell(k,0,0,14+(y-850)*.03,14+(y-850)*.03); k.restore(); col(k,L[i%4]); k.fill()
def _vicino(k,v):
    T=('#5b4632','#57504c','#10162f','#5b3f2c')[v]
    for x,w in((-120,150),(2030,170)):
        poly(k,[(x-w/2,-200),(x-w*.42,700,x-w*.5,980,x-w*1.0,1080),(x+w*1.0,1080),(x+w*.5,980,x+w*.42,700,x+w/2,-200)]); forma(k,T,9,30,.2)
        for j in range(6): k.move_to(x-w*.28+j*w*.11,-150); k.curve_to(x-w*.2+j*w*.1,300,x-w*.34+j*w*.12,600,x-w*.25+j*w*.1,940); st(k,4,scuro(T,.35))
    if v in(0,3):
        for x,y,z in((-60,-90,190),(200,-140,150),(1750,-140,170),(1960,-70,200)): ell(k,x,y,z,z*.6); fs(k,(('#6fb552','#8acb62') if v==0 else ('#c98f3e','#d6a94c'))[int(x)%2],8)
def bosco(c,cx=960,v=0,vicino=1):
    """cx = posizione orizzontale della camera: gli strati si muovono a velocita' diverse"""
    d=cx-960
    for n,f,q in(('f',_fondo,.12),('m',_medio,.45),('s',_suolo,1.)):
        c.save(); c.translate(-d*q*.35,0); sfondo(f'b{n}{v}',lambda k,f=f:f(k,v),c,1.0); c.restore()
def bosco_vicino(c,cx=960,v=0):
    d=cx-960; c.save(); c.translate(-d*.62,0); sfondo(f'bv{v}',lambda k:_vicino(k,v),c,1.0); c.restore()
def foglie(c,t,n=14,k=None,seme=1):
    if k is None: petali(c,t,n); return
    r=random.Random(seme)
    for i in range(n):
        x0,v,f=r.uniform(-50,2000),r.uniform(60,130),r.uniform(0,9); y=(t*v+r.uniform(0,1200))%1250-80; x=x0+50*math.sin(t*1.3+f); c.save(); c.translate(x,y); c.rotate(t*1.5+f); c.scale(1,.55); ell(c,0,0,15,15); c.restore(); fs(c,k[i%3],4)
def petali(c,t,n):
    r=random.Random(4)
    for i in range(n): x0,f=r.uniform(0,1920),r.uniform(0,9); y=(r.uniform(0,900)+t*r.uniform(14,34))%980; ell(c,x0+60*math.sin(t*.6+f)+t*12%200,y,6,5); col(c,'#ffffff',.85); c.fill()
AUT=('#d9a348','#c4652f','#e6c266')
def neve(c,t,n=60):
    r=random.Random(5)
    for i in range(n): x0,v=r.uniform(-50,2000),r.uniform(70,150); ell(c,x0+30*math.sin(t+i),(t*v+r.uniform(0,1200))%1150-30,*(2*[r.uniform(4,9)])); col(c,'#ffffff',.9); c.fill()
# ------------------------------------------------- campi
def _campo(k):
    grad(k,0,-135,0,700,[(0,'#8ccbe0'),(1,'#f8edc4')]); k.rectangle(-300,-200,2600,1000); k.fill(); alone(k,1500,200,560,'#fff8d8',.9)
    for x,y,s in((260,150,1.2),(980,90,.9),(1700,230,1.1)):
        for a,b,r in((-90,8,46),(-26,-22,60),(46,-24,62),(104,6,44),(0,14,52)): ell(k,x+a*s,y+b*s,r*s,r*s*.8)
        col(k,'#ffffff',.9); k.fill()
    for y,kk,f in((600,'#9fc08a',0),(640,'#7fae66',2)):
        k.move_to(-300,1000); k.line_to(-300,y)
        for i in range(14): k.curve_to(-300+i*190+60,y-60-30*((i+f)%3),-300+i*190+130,y-60-30*((i+f)%3),-300+(i+1)*190,y)
        k.line_to(2400,1000); k.close_path(); col(k,kk); k.fill()
def campo(c,t,x,cam_=0,conf=1,y0=690):
    """a sinistra il campo belga arato, a destra il prato francese; confine a trattini in x"""
    sfondo('campo',_campo,c,1.0)
    for k,a_,b_ in(('#d09a50',-300,x),('#8fc05c',x,2300)):
        c.save(); c.rectangle(a_,y0,b_-a_,900); c.clip(); col(c,k); c.paint()
        if a_<0:
            for j in range(-6,30): c.move_to(-700+j*170,1300); c.line_to(300+j*56,y0); st(c,15,'#b47c38')
        else:
            r=random.Random(2)
            for j in range(90):
                xx,yy=r.uniform(-250,2250),r.uniform(y0+20,1150); q=(yy-y0)/400
                if xx>x: c.move_to(xx,yy); c.line_to(xx+5,yy-14-22*q); c.move_to(xx+6,yy); c.line_to(xx+18,yy-12-16*q); st(c,5,'#6fa040')
        c.restore()
    c.move_to(-300,y0); c.line_to(2300,y0); st(c,8)
    if conf: tratti(c,[(x,y0+8),(x,1180)],18)
def tratti(c,pts,w=18,k='#ffffff',p=1.,sfasa=0):
    for lw,q in((w+12,INK),(w,k)):
        c.move_to(*pts[0]); [c.line_to(*z_) for z_ in pts[1:]]
        c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_dash([w*1.2,w*2.2],sfasa); col(c,q); c.set_line_width(lw); c.stroke(); c.set_dash([])
def polvere(c,x,y,t,d=-1):
    for n in range(6): u=(t*2.2+n/6)%1; ell(c,x+d*u*150,y-u*46-8,14+u*34,10+u*26); col(c,'#f6e4bd',.85*(1-u)); c.fill()
# ------------------------------------------------- contadino e trattore
CON=dict(cap='corti',capk='#7a4a2a',vest='camicia',vk='#c8453a',v2='#ffe9c9',cappello='paglia',ck='#e7bf62',cf='#3b6db3',baffi='folti',bafk='#7a4a2a',w=96,pk='#34507a',scarpe='#4a3323',naso='g',gambe=150,busto=215)
def contadino(c,x,y,s,t,**k): P_(c,x,y,s,CON,t,**k)
def spinge(c,x,y,s,t,fermo=0,P=None,**k):
    """inclinato in avanti, mani sulla pietra a destra"""
    ombra_t(c,x,y+4,130*s); c.save(); c.translate(x,y); c.rotate(.20); c.scale(s,s); u=math.sin(t*8)*10*(1-fermo); pers(c,P or CON,t,mani=((172,-425+u*.3),(196,-262+u*.3)),gx=1,**k); c.restore()
def cartone(c,x,y,s,t,rot=0,giu=1.):
    """il contadino di cartone: sagoma piatta con bordo bianco, puntello dietro"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*giu)
    poly(c,[(30,-20),(210,0),(60,-260)]); fs(c,'#b98a56',8)
    B=lambda: (ell(c,0,-505,150,170),rr(c,-190,-400,380,400,60),rr(c,-215,-600,430,70,34))
    B(); st(c,16); B(); col(c,'#f7efdc'); c.fill(); c.save(); pers(c,CON,0.5,umore=1,gx=0,bl=False); c.restore(); rr(c,-190,-16,380,30,8); fs(c,'#c99c66',7); c.restore()
def trattore(c,x,y,s,t,guida=1,gira=1,umore=0,occ='n'):
    c.save(); c.translate(x,y+math.sin(t*26)*2.5*gira); c.scale(s,s)
    for n in range(4): u=(t*1.5+n/4)%1; ell(c,128-u*70,-350-u*170,14+u*36,14+u*36); col(c,'#6d6a72',.5*(1-u)*gira); c.fill()
    rr(c,112,-350,30,120,8); fs(c,'#38415c',9)
    if guida: c.save(); c.translate(-90,-118); c.scale(.62,.62); pers(c,CON,t,mani=((60,-250),(120,-255)),gx=1,umore=umore,occ=occ); c.restore()
    poly(c,[(-205,-250),(-205,-560),(20,-560),(44,-250)],0); st(c,24); poly(c,[(-205,-250),(-205,-560),(20,-560),(44,-250)],0); st(c,11,'#2f8f6b'); rr(c,-240,-594,300,42,14); fs(c,'#2f8f6b',9)
    rr(c,-215,-250,290,165,26); fs(c,'#2f8f6b',10); rr(c,45,-240,215,140,22); fs(c,'#3fa37c',10)
    for k in range(4): c.move_to(190+k*17,-212); c.line_to(190+k*17,-140); st(c,7)
    ell(c,258,-200,18,20); fs(c,'#ffe27a',8)
    for cx,r in((-115,128),(192,78)):
        ell(c,cx,-r+8,r,r); fs(c,'#2b2f3c',10); ell(c,cx,-r+8,r*.56,r*.56); fs(c,G,9)
        for k in range(9): a_=k*2*PI/9+t*3*gira; c.move_to(cx+math.cos(a_)*r*.76,-r+8+math.sin(a_)*r*.76); c.line_to(cx+math.cos(a_)*r*.94,-r+8+math.sin(a_)*r*.94); st(c,11,'#5a6072')
        ell(c,cx,-r+8,r*.15,r*.15); col(c,INK); c.fill()
    c.restore()
# ------------------------------------------------- mappe
EU=json.load(open('europa.json'))
def my(la): return math.degrees(math.log(math.tan(PI/4+math.radians(la)/2)))
class Vista:
    def __init__(s,lo,la,z): s.lo,s.la,s.z=lo,my(la),z
    def __call__(s,lo,la): return 960+(lo-s.lo)*s.z,540-(my(la)-s.la)*s.z
def strada(c,V,n):
    for r in EU.get(n,[]):
        for i,(a_,b_) in enumerate(r): (c.line_to if i else c.move_to)(*V(a_,b_))
        c.close_path()
def mappa(k,V,colori,mare='#7fb6c4',terra='#efe2c0',bordo=3,nl=4):
    col(k,mare); k.paint()
    for j in range(40):
        y=-150+j*38; k.move_to(-300,y); 
        for i in range(27): k.curve_to(-300+i*100+30,y-8,-300+i*100+70,y+8,-300+i*100+100,y)
        st(k,2,mix(mare,'#ffffff',.25))
    for n in EU: strada(k,V,n)
    st(k,16,mix(mare,'#ffffff',.55))
    for n in EU: strada(k,V,n); col(k,colori.get(n,terra)); k.fill_preserve(); st(k,bordo,'#8b7a5a')
    for n in colori:
        if n in('Belgium','France','Netherlands','Luxembourg','Germany'): strada(k,V,n); st(k,nl)
V_EU=Vista(8,50,42); V_BX=Vista(4.6,50.35,235); V_BV=Vista(4.5,50.5,150)
NA={'Belgium':'#f4c542','France':'#7f9fd6','Netherlands':'#ef8f4a'}
def scr_nome(c,T,x,y,s,k='#ffffff'): txt(c,T,x,y,s,k,f=ID,st=INK,sw=s*.24)
def spillo(c,x,y,s,t,k='#e2464f'):
    s=max(s,.001)
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,22,8); col(c,INK,.3); c.fill(); poly(c,[(0,0),(-16,-40,-46,-60,-46,-100),(-46,-160,46,-160,46,-100),(46,-60,16,-40,0,0)]); fs(c,k,9); ell(c,0,-102,18,18); fs(c,'#ffffff',7); c.restore()
# ------------------------------------------------- carte, edifici, oggetti
def carta(c,w,h,k='#f8efd8',rot=0):
    c.save(); c.rotate(rot); c.rectangle(-w/2+14,-h/2+18,w,h); col(c,'#0b0820',.28); c.fill(); c.rectangle(-w/2,-h/2,w,h); fs(c,k,8); c.restore()
def giornale(c,x,y,s,testata,titolo,rot=0,fig=None,t=0,evid=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(.001,s),max(.001,s)); carta(c,620,780); testo(c,testata,0,-316,64,INK,f='Fraunces',maxw=560); c.move_to(-280,-292); c.line_to(280,-292); st(c,5); c.move_to(-280,-282); c.line_to(280,-282); st(c,2)
    L=wrap(c,titolo,52,550,f='Fraunces')
    for i,l in enumerate(L): testo(c,l,0,-226+i*58,52,INK,f='Fraunces')
    y0=-226+len(L)*58-20
    if fig: c.save(); c.rectangle(-270,y0,540,300); fs(c,'#cfe0d2',6); c.rectangle(-270,y0,540,300); c.clip(); c.translate(0,y0+290); fig(c); c.restore(); y0+=330
    while y0<350:
        for a_ in(-270,10): c.move_to(a_,y0); c.line_to(a_+(250 if int(y0)%3 else 190),y0); st(c,7,'#b9ae98')
        y0+=26
    c.restore()
def municipio(c,x,y,s,k,ban,t,b=0,umore=1):
    """palazzo comunale con faccia: finestre = occhi, portone = bocca"""
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-230,-330,460,330); forma(c,k,10,40,.16)
    poly(c,[(-260,-330),(-210,-440),(210,-440),(260,-330)]); forma(c,'#5b6f8f',10,30); c.rectangle(-60,-560,120,130); forma(c,k,10,20); poly(c,[(-80,-560),(0,-650),(80,-560)]); fs(c,'#5b6f8f',10); ell(c,0,-500,40,40); fs(c,'#fff6df',8)
    c.move_to(0,-500); c.line_to(0,-526); c.move_to(0,-500); c.line_to(20,-492); st(c,7)
    for q in(-1,1):
        rr(c,q*110-50,-280,100,110,44); fs(c,'#ffffff',9); ell(c,q*110+(10*math.sin(t*1.3)),-222,20,24); col(c,INK); c.fill(); i=(-14,2) if umore==1 else (-10,10); c.move_to(q*66,-300+i[0]); c.line_to(q*156,-300+i[1]); st(c,13)
    hh=70+70*b
    if umore==1 and b<.05:
        c.move_to(-92,-84); c.curve_to(-60,-18,60,-18,92,-84); c.close_path(); fs(c,'#5a2030',10); c.rectangle(-250,-10,500,18); fs(c,'#cfc6b4',8); c.restore(); asta(c,x+s*4,y-650*s,190*s,ban,t,170*s,112*s); return
    rr(c,-55,-hh,110,hh+20,40); c.save(); c.clip(); c.rectangle(-60,-200,120,200); col(c,'#5a2030'); c.fill(); c.restore(); rr(c,-55,-hh,110,hh,40); st(c,9)
    c.rectangle(-250,-10,500,18); fs(c,'#cfc6b4',8); c.restore(); asta(c,x+s*4,y-650*s,190*s,ban,t,170*s,112*s)
def timbro(c,T,x,y,s,t,t0,k='#c8322e',rot=-.12):
    REG[round(t0,2)]='timbro'
    if t<t0: return
    q=1+1.6*(1-ease((t-t0)/.16)); c.save(); c.translate(x,y); c.rotate(rot); c.scale(q,q); font(c,ID,s); w=wid(c,T); rr(c,-w/2-34,-s*.92,w+68,s*1.34,14); col(c,'#fff6df',.92); c.fill_preserve(); st(c,12,k); txt(c,T,0,0,s,k,f=ID); c.restore()
def nuvola_scura(c,x,y,s,t):
    for a_,b_,r in((-90,8,46),(-26,-22,60),(46,-24,62),(104,6,44),(0,14,52)): ell(c,x+a_*s,y+b_*s,r*s,r*s*.85)
    col(c,'#3b3560'); c.fill()
def bue(c,x,y,s,t,k='#e9dcc3',occ='n',umore=0,mast=1):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-150,-95,95,150): c.move_to(q,-150); c.line_to(q,0); st(c,56); c.move_to(q,-150); c.line_to(q,-6); st(c,36,k); rr(c,q-24,-22,48,26,8); fs(c,'#4a3a3a',5)
    c.move_to(225,-290); c.curve_to(290,-260,270,-170,282+14*math.sin(t*3),-120); st(c,13)
    rr(c,-220,-350,450,230,100); forma(c,k,11,40,.16); c.translate(-250,-330)
    for q in(-1,1):
        c.save(); c.translate(q*104,-30); c.rotate(q*.4); ell(c,0,0,50,24); c.restore(); fs(c,k,9); c.move_to(q*50,-86); c.curve_to(q*120,-110,q*140,-160,q*112,-206); st(c,30); c.move_to(q*50,-86); c.curve_to(q*120,-110,q*140,-160,q*112,-206); st(c,14,'#f6ecd2')
    rr(c,-88,-108,176,214,74); forma(c,k,11,30,.13)
    for q in(-1,1):
        if (t%3.1)<.12: c.arc(q*40,-36,18,.4,PI-.4); st(c,8); continue
        r=25 if occ=='g' else 21; ell(c,q*40,-34,r,r); fs(c,'#ffffff',7); ell(c,q*40,-30,10,11); col(c,INK); c.fill(); i=-10 if umore==-1 else 0; c.move_to(q*22,-72+i); c.line_to(q*62,-68-i*.4); st(c,9)
    m=math.sin(t*5)*14*mast; rr(c,-94+m*.3,30,188,92,44); fs(c,'#f0b8a8',10)
    for q in(-1,1): ell(c,q*36+m*.3,64,11,9); col(c,INK); c.fill()
    c.move_to(-36+m,98); c.line_to(36+m,98); st(c,8); c.restore()
def onde(c,t,x0,y0,x1,y1,k='#ffffff',a=.45):
    j=0; y=y0
    while y<y1:
        x=x0-120+(j%2)*90+30*math.sin(t*.8+j)
        while x<x1: c.move_to(x,y); c.curve_to(x+20,y-12,x+40,y-12,x+56,y); x+=190
        y+=52; j+=1
    col(c,k,a); c.set_line_width(6); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def raggi(c,x,y,k1,k2,t,al=.2):
    grad(c,0,0,0,1080,[(0,k1),(1,k2)]); c.paint(); c.save(); c.translate(x,y); c.rotate(t*.05)
    for q in range(14): c.move_to(0,0); c.arc(0,0,2200,q*PI/7,q*PI/7+PI/14); c.close_path()
    col(c,'#ffffff',al); c.fill(); c.restore()
def vign(c,al=.35,k='#120a26'):
    g=C.RadialGradient(960,540,560,960,540,1180); g.add_color_stop_rgba(0,*rgb(k),0); g.add_color_stop_rgba(1,*rgb(k),al); c.set_source(g); c.paint()
