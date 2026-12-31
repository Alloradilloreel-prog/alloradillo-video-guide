"""Pezzi dei tre Short del 31/12/2026 (falsario, cassa, fischio): cavalletto e quadro, guardie, cassa, aereo, gola, animali, fischio sintetico."""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','2027-01-02','sorgenti'))
from comune02 import *
import base
_sfx=base.sfx
def _fis(d=.75,f0=1500,f1=2300,g=.05):
    t=np.arange(int(d*SR))/SR; f=f0+(f1-f0)*(.5+.5*np.sin(2*np.pi*(1.6/d)*t-1.2))+70*np.sin(2*np.pi*9*t); e=np.clip(t/.05,0,1)*np.clip((d-t)/.1,0,1)
    return (g*np.sin(2*np.pi*np.cumsum(f)/SR)*e).astype(np.float32)
def sfx(k): return {'fischio':lambda:_fis(),'fischio2':lambda:_fis(.55,1900,1300)}[k]() if k.startswith('fischio') else _sfx(k)
base.sfx=sfx
def titolo2(c,ls,y,s,p,ks):
    if p<=0: return
    c.save(); c.translate(524,y); c.scale(p,p)
    for j,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>800: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(j-(len(ls)-1)/2)*s*1.12+s*.35,q,ks[j],st=INK,sw=q*.28)
    c.restore()
import comune02; comune02.titolo2=titolo2
def linea(c,pts,w,k,ik=INK,b=14):
    for lw,q in((w+b,ik),(w,k)): c.new_path(); poly(c,pts,0); st(c,lw,q)
def etich(c,l,x,y,s,k='#d8323c',kt='#ffffff',p=1.,rot=0):
    if p<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(p,p); font(c,'Inter ExtraBold',s); w=wid(c,l)+s*.9; rr(c,-w/2,-s*.78,w,s*1.5,s*.5); f_(c,k,8); txt(c,l,0,s*.33,s,kt); c.restore()
def AB(c,x,y,L,l1,l2,p,k,h=190):
    if p<=0: return
    c.save(); c.translate(x,y); c.scale(p,p); rr(c,-420,-h/2,840,h,40); f_(c,k,11); ell(c,-326,0,66,66); fs(c,'#fff6df',9); txt(c,L,-326,32,90,INK)
    ls=[l for l in(l1,l2) if l]; s=84 if len(ls)==1 else 58; font(c,'Inter ExtraBold',s)
    while max(wid(c,l) for l in ls)>610: s-=2; font(c,'Inter ExtraBold',s)
    for j,l in enumerate(ls): txt(c,l,78,(j-(len(ls)-1)/2)*66+s*.35,s,'#ffffff',st=INK,sw=s*.2)
    c.restore()
# ------------------------------------------------- falsario
VM=dict(cap='riga',capk='#8f8a92',baffi='fini',bafk='#6d6870',vest='camicia',vk='#6f93b8',v2='#ffffff',pk='#4a4652',w=86,naso='l',scarpe='#2b2430',fase=.6,viso=(80,100))
GA=dict(cap='corti',capk='#5a3b26',vest='divisa',vk='#4d6b52',cappello='kepi',ck='#3a5340',cf='#f4c542',pk='#3a5340',w=100,naso='g',scarpe='#1d1a2b',fase=1.7)
GB=dict(GA,capk='#c8873e',naso='l',w=88,baffi='folti',bafk='#c8873e',fase=2.9,viso=(80,102))
ALT=0   # 1 = il secondo falso: altri colori, figura girata
def dipinto(c,p=1.,t=0,occ=1):
    """quadro nostro, 400x500, centro 0,0: donna alla finestra con una brocca. p = quanto è dipinto"""
    c.save(); c.rectangle(-200,-250,400,500); c.clip(); col(c,'#f3ead6'); c.paint(); alt=ALT; K1,K2,K3=('#2f6fa8','#7a3f5a','#f2c14a') if alt else ('#e0a92e','#2f5fa8','#fbf7ea'); c.scale(-1 if alt else 1,1)
    def fig(full):
        g=C.LinearGradient(-200,0,200,0); g.add_color_stop_rgb(0,*rgb('#efe3bd')); g.add_color_stop_rgb(1,*rgb('#a89a78'))
        if full: c.set_source(g); c.paint()
        F=lambda k: fs(c,k if full else None,6 if full else 5,INK if full else '#8b7d68')
        poly(c,[(-200,-210),(-104,-170),(-104,60),(-200,100)]); F('#cfe6ee'); c.move_to(-152,-190); c.line_to(-152,80); st(c,6,'#7a5a3a'); c.move_to(-200,-50); c.line_to(-104,-50); st(c,6,'#7a5a3a')
        poly(c,[(20,-10),(-60,20,-84,120,-90,260),(150,260),(146,120,120,20,60,-10)]); F(K1)
        poly(c,[(-76,130),(20,110,90,120,146,140),(150,260),(-90,260)]); F(K2)
        ell(c,36,-76,60,72); F('#f2c8a0'); poly(c,[(-30,-90),(-36,-176,110,-180,112,-80),(120,-30,104,0,92,6),(80,-60,60,-116,-30,-90)]); F(K3)
        poly(c,[(20,60),(-40,110,-90,96,-118,70)],0); st(c,40 if full else 6); poly(c,[(20,60),(-40,110,-90,96,-118,70)],0); st(c,26 if full else 2,K1 if full else '#8b7d68')
        poly(c,[(-150,60),(-90,60),(-84,110,-90,150,-104,160),(-136,160),(-150,150,-156,110,-150,60)]); F('#a8553a')
        if occ:
            for x in(14,50):
                if full and (t%3.4)<.12: c.move_to(x-8,-78); c.line_to(x+8,-78); st(c,4)
                else: ell(c,x,-78,6,8); col(c,INK if full else '#8b7d68'); c.fill()
            c.arc(32,-54,14,.4,PI-.4); st(c,5,'#a8433a' if full else '#8b7d68')
    fig(0)
    if p>0:
        c.save(); y=-270+540*p; c.move_to(-210,-260); c.line_to(210,-260); c.line_to(210,y-20); [c.line_to(210-i*42,y+22*math.sin(i*2.1)) for i in range(11)]; c.close_path(); c.clip(); fig(1); c.restore()
    c.restore()
def tela(c,x,y,s,p,t,cornice=1,rot=0,occ=1,alt=0):
    global ALT; ALT=alt
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); q=44 if cornice else 10
    c.rectangle(-200-q,-250-q,400+2*q,500+2*q); f_(c,'#d8a83a' if cornice else '#fff6df',10)
    if cornice: c.rectangle(-222,-272,444,544); st(c,6,'#9a6f1e')
    dipinto(c,p,t,occ); c.rectangle(-200,-250,400,500); st(c,8); c.restore()
def cavalletto(c,x,y,s,p,t):
    """(x,y) = terra"""
    c.save(); c.translate(x,y); c.scale(s,s)
    for a,b in(((0,-900),(0,0)),((-60,-820),(-190,10)),((60,-820),(190,10))): linea(c,[a,b],22,'#b07a45')
    c.restore(); tela(c,x,y-520*s,s,p,t,0,alt=1); c.save(); c.translate(x,y); c.scale(s,s); rr(c,-240,-262,480,34,8); f_(c,'#b07a45',9); c.restore()
def muro(c,k1='#54607a',k2='#39415a',fin=1):
    grad(c,0,1330,(k1,k2)); r=random.Random(2)
    for i in range(26): rr(c,r.uniform(-40,1000),r.uniform(300,1240),90,38,8); st(c,5,'#2f3650')
    c.rectangle(-20,1330,1120,640); f_(c,'#6e5b4a',9)
    for x in(-300,60,420,780,1140): c.move_to(540+(x-540)*.8,1334); c.line_to(540+(x-540)*2.2,1930); st(c,5,'#54443a')
    if fin:
        rr(c,390,470,300,270,16); f_(c,'#bfe0f2',12); [linea(c,[(x,470),(x,740)],14,'#8d93a3') for x in(465,540,615)]
def pennello(c,x,y,r=0,k='#2f5fa8'): c.save(); c.translate(x,y); c.rotate(r); linea(c,[(0,0),(-130,0)],12,'#c98a4a'); ell(c,18,0,26,13); fs(c,k,7); c.restore()
def sbarre(c,k='#7d8496',y0=440,y1=1460,n=5,x0=150,x1=910):
    for i in range(n): x=lerp(x0,x1,i/(n-1)); linea(c,[(x,y0),(x,y1)],26,k)
    for y in(y0+20,y1-20): linea(c,[(x0-60,y),(x1+60,y)],30,k)
# ------------------------------------------------- cassa
RS=dict(cap='ciuffo',capk='#b5762f',vest='maglia',vk='#f2a02e',v2='#2f7f5b',pk='#34507a',w=94,naso='l',scarpe='#ffffff',fase=.4)
RE=dict(RS,vest='giacca',vk='#34406e',v2='#ffffff',cravatta='#d8323c',pk='#2a3358',scarpe='#2b1c14')
AM=dict(cap='ricci',capk='#3b2a20',vest='righe',vk='#4f8fc0',v2='#ffffff',pk='#5a4636',w=86,naso='p',fase=1.4)
def legno(c,x,y,w,h,k='#d09a5a',n=5,seme=1):
    c.rectangle(x,y,w,h); fs(c,k,10)
    for i in range(1,n): c.move_to(x,y+h*i/n); c.line_to(x+w,y+h*i/n); st(c,6,'#8d5f30')
    r=random.Random(seme)
    for i in range(n*2 if w>300 and h>100 else 0): a=x+r.uniform(20,w-120); b=y+h*(i%n+.5)/n+r.uniform(-8,8); c.move_to(a,b); c.line_to(a+r.uniform(40,90),b); st(c,4,'#b07c40')
def cassa(c,x,y,s,t,occhi=1,rot=0,targa=1,gx=0,coperchio=1,sudore=0):
    """cassa chiusa vista di fronte, 600x360, (x,y) = centro della base"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); legno(c,-300,-360,600,360)
    for q in(-1,1): legno(c,q*265-35,-360,70,360,'#b98246',1)
    if coperchio: legno(c,-320,-392,640,42,'#b98246',1)
    if occhi:
        rr(c,-120,-300,240,72,16); f_(c,'#241a2e',9)
        for q in(-1,1):
            if (t%2.9)<.12: c.move_to(q*52-20,-264); c.line_to(q*52+20,-264); st(c,7,'#ffffff'); continue
            ell(c,q*52,-264,28,26); col(c,'#ffffff'); c.fill(); ell(c,q*52+gx*10+6*math.sin(t*1.7),-262,12,13); col(c,INK); c.fill()
    if targa:
        c.save(); c.translate(0,-120); c.rotate(-.03); rr(c,-190,-78,380,156,10); f_(c,'#fff6df',8); txt(c,'PER:',-120,-24,40,'#8a5a33'); txt(c,'AUSTRALIA',0,46,60,INK); c.restore()
    c.restore()
def ranni(c,t,occ='n',umore=0,gx=0,b=0):
    """lui rannicchiato, dentro uno spazio 520x300, centro della base 0,0"""
    linea(c,[(-120,-60),(-70,-70)],44,'#e0ad85'); poly(c,[(-96,-120),(-40,-150,60,-130,140,-120),(240,-110,250,-10,190,-2),(90,4,-40,4,-90,-6),(-116,-40,-112,-90,-96,-120)]); forma(c,RS['vk'],10,26)
    linea(c,[(190,-54),(110,-236),(40,-36)],56,RS['pk']); poly(c,[(-26,-4),(-20,-52,40,-58,66,-40),(70,0),(-26,0)]); fs(c,'#ffffff',8)
    linea(c,[(-50,-104),(30,-64),(104,-170)],32,RS['vk']); ell(c,108,-176,23,23); fs(c,'#f1c29a',7)
    c.save(); c.translate(-140,-140+3*math.sin(t*3)); c.scale(1.15,1.15); from_testa(c,t,occ,umore,gx,b); c.restore()
def from_testa(c,t,occ,umore,gx,b):
    import omini; omini.testa(c,RS,t,occ=occ,umore=umore,gx=gx,b=b)
def spaccato(c,x,y,s,t,rot=0,occ='n',umore=0,gx=0,b=0):
    """la cassa tagliata: si vede lui dentro"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.translate(0,180); rr(c,-320,-380,640,380,14); f_(c,'#b98246',12); c.rectangle(-280,-340,560,300); f_(c,'#4a3040',8)
    ell(c,190,-290,30,30); 
    c.new_path(); c.save(); c.translate(20,-44); ranni(c,t,occ,umore,gx,b); c.restore(); c.restore()
def aereo(c,x,y,s,t,rot=0,k='#ffffff',k2='#d8323c'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    poly(c,[(-330,-40),(-430,-210),(-350,-210),(-230,-60)]); forma(c,k2,10,14)
    poly(c,[(-380,-20),(-330,-80,-200,-90,0,-90),(240,-90,390,-60,400,-6),(390,50,240,64,0,64),(-200,64,-340,40,-380,-20)]); forma(c,k,11,26)
    c.move_to(-366,-2); c.curve_to(-200,14,200,14,398,2); st(c,16,k2)
    for i in range(8): ell(c,-210+i*62,-40,17,20); fs(c,'#8fd0e8',6)
    poly(c,[(290,-74),(350,-66,372,-50,384,-36),(300,-36)]); fs(c,'#8fd0e8',7)
    poly(c,[(-40,20),(80,20),(-60,200),(-150,200)]); forma(c,'#cfd6e2',10,14); 
    for q in(-20,-72): rr(c,q-40,88+(-20-q)*.9,110,40,18); fs(c,'#8d97aa',8)
    c.restore()
def nuv(c,x,y,s,a=1.,k='#ffffff'):
    for q,b,r in((-90,8,46),(-26,-22,60),(46,-24,62),(104,6,44),(0,14,52)): ell(c,x+q*s,y+b*s,r*s,r*s*.82)
    col(c,k,a); c.fill()
def sole(c,x,y,r,t):
    for j in range(12): an=j*PI/6+t*.4; c.move_to(x+math.cos(an)*r*1.2,y+math.sin(an)*r*1.2); c.line_to(x+math.cos(an)*r*(1.5+.08*math.sin(t*6+j)),y+math.sin(an)*r*(1.5+.08*math.sin(t*6+j))); st(c,18,'#ffb52e')
    ell(c,x,y,r,r); fs(c,'#ffd23c',11)
# ------------------------------------------------- fischio
PA=dict(cap='calvo',capk='#e9e4dc',baffi='folti',bafk='#e9e4dc',vest='camicia',vk='#f6efe0',v2='#ffffff',cappello='coppola',ck='#6b5a48',pk='#4a5a40',w=96,naso='g',pelle='#dba577',scarpe='#4a3323',fase=.7)
TU=dict(cap='corti',capk='#c8873e',vest='maglia',vk='#e2464f',cappello='paglia',ck='#e7bf62',cf='#2f6fc0',pk='#8a7a5a',w=88,naso='l',scarpe='#7a4a2a',fase=1.1)
TD=dict(cap='code',capk='#4a2f22',vest='maglia',vk='#2f9e8f',pk='#c9a26a',w=78,naso='p',ciglia=1,scarpe='#7a4a2a',fase=2.2)
def suono(c,x0,y0,x1,y1,t,p=1.,k='#ffe08a',am=34,w=20,on=9):
    """nastro del fischio che viaggia"""
    if p<=0: return
    L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; N=60; P=[]
    for i in range(int(N*p)+1): u=i/N; o=am*math.sin(u*on-t*9)*min(1,u*5); P.append((x0+ux*L*u-uy*o,y0+uy*L*u+ux*o))
    if len(P)>1: linea(c,P,w,k)
    if w>=20 and L>250:
        for j in range(3):
            u=(t*.55+j/3)%1
            if .12<u<p: o=am*math.sin(u*on-t*9); q=70*(1-.3*abs(u-.5)); txt(c,'♪' if j%2 else '♫',x0+ux*L*u-uy*o,y0+uy*L*u+ux*o-34,q,'#ffffff',f='DejaVu Sans',st=INK,sw=16)
        for j in range(3): r_=46+j*34+20*((t*2)%1); an=math.atan2(y1-y0,x1-x0); c.new_path(); c.arc(x0-10,y0,r_,an-.6,an+.6); st(c,9,'#ffffff')
def gola(c,t,alba=0):
    grad(c,0,1300,('#66b7e0','#bfe4ee','#fdeec4')); nuv(c,250+t*8,360,1.1,.9); nuv(c,820-t*6,520,.8,.8)
    c.move_to(-20,1000); c.curve_to(200,700,420,900,560,820); c.curve_to(760,700,900,860,1100,760); c.line_to(1100,1900); c.line_to(-20,1900); c.close_path(); f_(c,'#8fb98a',7)
    c.move_to(-20,1400); c.curve_to(300,1240,700,1340,1100,1200); c.line_to(1100,1930); c.line_to(-20,1930); c.close_path(); f_(c,'#5f9468',8)
    for q,P in((-1,[(-30,1120),(250,1120),(330,1160,330,1240,370,1330),(420,1500,430,1700,470,1940),(-30,1940)]),(1,[(1110,1060),(820,1060),(740,1100,750,1200,710,1290),(660,1460,660,1700,620,1940),(1110,1940)])):
        poly(c,P); forma(c,'#a9713f',11,40); r=random.Random(5+q)
        c.save(); poly(c,P); c.clip()
        for i in range(12): yy=1200+i*62; c.move_to(-30 if q<0 else 600,yy); c.curve_to(150 if q<0 else 800,yy+30,300 if q<0 else 900,yy-20,480 if q<0 else 1110,yy+14); st(c,6,'#8a5930')
        c.restore()
    rr(c,-40,1096,312,46,22); f_(c,'#6fae4e',9); rr(c,800,1036,320,46,22); f_(c,'#6fae4e',9)
def palma(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); linea(c,[(0,0),(20,-120,-10,-200,30,-300)],26,'#a9713f')
    for a in(-2.9,-2.4,-1.8,-1.2,-.6,-.1): a+=.05*math.sin(t*2+a); c.move_to(30,-300); c.curve_to(30+90*math.cos(a),-300+110*math.sin(a),30+150*math.cos(a),-290+110*math.sin(a),30+180*math.cos(a),-240+90*math.sin(a)); st(c,34); c.move_to(30,-300); c.curve_to(30+90*math.cos(a),-300+110*math.sin(a),30+150*math.cos(a),-290+110*math.sin(a),30+180*math.cos(a),-240+90*math.sin(a)); st(c,20,'#4f9a4a')
    c.restore()
def maiale(c,x,y,s,t,paura=0):
    c.save(); c.translate(x+(5*math.sin(t*40) if paura else 0),y); c.scale(s,s); K='#f2a7a7'
    for q in(-130,-70,70,130): rr(c,q-24,-90,48,90,14); fs(c,K,9)
    c.move_to(195,-190); c.curve_to(250,-230,230,-270,200,-240); c.curve_to(190,-210,250,-200,262,-250); st(c,11,INK)
    ell(c,10,-190,205,140); forma(c,K,11,34); c.translate(-150,-250)
    for q in(-1,1): poly(c,[(q*40,-80),(q*110,-150),(q*112,-40)]); fs(c,'#e88f93',9)
    ell(c,0,0,118,108); forma(c,K,11,22)
    for q in(-1,1): r=26 if paura else 19; ell(c,q*48,-22,r,r); fs(c,'#ffffff',7); ell(c,q*48+(4 if not paura else 0),-22,9,10); col(c,INK); c.fill()
    ell(c,0,36,52,38); fs(c,'#e88f93',9); [ (ell(c,q*18,36,8,12),fs(c,INK,0)) for q in(-1,1)]
    if paura: ell(c,0,90,18,13); fs(c,'#7a1f2b',6)
    c.restore()
def gallina(c,x,y,s,t):
    c.save(); c.translate(x,y+8*math.sin(t*5)); c.scale(s,s)
    for q in(-30,30): linea(c,[(q,-60),(q,0),(q-26,8)],10,'#f2a02e',b=10)
    poly(c,[(-150,-190),(-190,-300,-120,-330,-90,-250),(-40,-190,40,-200,60,-300),(80,-400,180,-380,170,-290),(170,-160,120,-40,0,-40),(-90,-40,-140,-100,-150,-190)]); forma(c,'#ffffff',11,28)
    poly(c,[(70,-368),(70,-430,104,-430,108,-386),(116,-440,150,-430,146,-384),(170,-420,190,-390,166,-356)]); fs(c,'#e2464f',9)
    poly(c,[(166,-316),(226,-296),(168,-276)]); fs(c,'#f2a02e',8); ell(c,150,-244,16,24); fs(c,'#e2464f',7); ell(c,124,-318,13,14); fs(c,INK,0); ell(c,128,-323,4,4); fs(c,'#ffffff',0)
    a=.15*math.sin(t*9); c.save(); c.translate(-30,-180); c.rotate(a); poly(c,[(-60,-30),(20,-60,70,-10,40,30),(0,60,-60,40,-60,-30)]); fs(c,'#e9e4dc',9); c.restore(); c.restore()
def balena(c,x,y,s,t):
    c.save(); c.translate(x,y+10*math.sin(t*2.2)); c.scale(s,s)
    for q in(-1,1): c.move_to(-90,-210); c.curve_to(-90,-300,-90+q*40,-330,-90+q*80,-290+10*math.sin(t*8)); st(c,24); c.move_to(-90,-210); c.curve_to(-90,-300,-90+q*40,-330,-90+q*80,-290+10*math.sin(t*8)); st(c,12,'#9fdcf2')
    poly(c,[(-250,-60),(-250,-200,-60,-230,40,-190),(130,-150,170,-110,210,-170),(170,-240,190,-270,240,-230),(290,-270,320,-240,280,-170),(260,-40,140,20,-60,20),(-200,20,-250,0,-250,-60)]); forma(c,'#3f7fb8',11,30)
    poly(c,[(-246,-40),(-120,-10,20,-20,100,10),(20,24,-60,20,-60,20),(-200,20,-240,0,-246,-40)]); fs(c,'#dff0f7',8); ell(c,-150,-90,15,16); fs(c,'#ffffff',6); ell(c,-153,-90,7,8); fs(c,INK,0); c.arc(-196,-58,34,.2,1.6); st(c,8); c.restore()
def torre(c,x,y,s,targhetta=1):
    c.save(); c.translate(x,y); c.scale(s,s); K='#9a6b48'
    poly(c,[(-150,0),(-96,-150,-50,-280,-14,-520),(14,-520),(50,-280,96,-150,150,0),(88,0),(70,-70,-70,-70,-88,0)]); forma(c,K,10,18); rr(c,-104,-180,208,28,6); fs(c,K,8); rr(c,-64,-300,128,24,6); fs(c,K,8); c.move_to(0,-520); c.line_to(0,-580); st(c,10)
    for a in(-60,0,60): c.move_to(a*.9,-150); c.line_to(-a*.5,-80); st(c,5)
    if targhetta: c.save(); c.translate(120,-330); c.rotate(.2); rr(c,-130,-46,260,92,14); f_(c,'#ffd23c',9); txt(c,'IN VENDITA',0,16,40,INK); c.restore()
    c.restore()
def piccolo_aereo(c,x,y,s,t,P=None):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-60,90): linea(c,[(q,30),(q,86)],10,'#8d97aa'); ell(c,q,94,28,28); fs(c,'#2b2f3c',7)
    poly(c,[(-250,-40),(-280,-130),(-220,-130),(-170,-50)]); fs(c,'#d8323c',9)
    poly(c,[(-260,-30),(-160,-70,40,-90,130,-70),(180,-60,190,-10,180,20),(100,50,-100,40,-260,-10)]); forma(c,'#ffffff',10,18); c.move_to(-240,-14); c.line_to(184,-6); st(c,12,'#d8323c')
    poly(c,[(-30,-84),(-10,-140,60,-140,96,-78)]); fs(c,'#8fd0e8',9); poly(c,[(-90,-150),(110,-150),(110,-128),(-90,-128)]); fs(c,'#d8323c',9); linea(c,[(10,-128),(10,-60)],8,'#8d97aa')
    a=t*40; ell(c,196,-20,14,20); fs(c,'#2b2f3c',6); c.move_to(204,-20-110*math.cos(a)); c.line_to(204,-20+110*math.cos(a)); st(c,14,'#5a6072'); c.restore()
