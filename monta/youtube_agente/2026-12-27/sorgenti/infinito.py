"""«Il quadro senza uscita»: zoom infinito, un quadro dentro l'altro, l'ultimo fotogramma è il primo. Disegni nostri da opere di pubblico dominio,
suoni tutti nostri. Uso: python3 infinito.py s [secondi] | r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(_H,'..','..','2026-12-23','sorgenti')]
from kit import *
import random
W,H=1080,1920; DUR=22.0; LAV='/home/claude/lav/'; TAU=2*math.pi
def on(t,n,f=0.): return math.sin(TAU*n*t/DUR+f)       # moto che si richiude con il ciclo
def mix_(a,b,u): a,b=rgb(a),rgb(b); return tuple(lerp(a[i],b[i],cl(u)) for i in range(3))
def spez(c,P,w,k,a=1.):
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(w); col(c,k,a); c.stroke()
def poli(c,P,k,a=1.): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); col(c,k,a); c.fill()
def curva(c,P):
    c.move_to(*P[0])
    for i in range(len(P)-1):
        p0=P[max(0,i-1)]; p1=P[i]; p2=P[i+1]; p3=P[min(len(P)-1,i+2)]
        c.curve_to(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
def tratto(c,x,y,a,L,w,k,al=1.,pie=0.):
    dx,dy=math.cos(a)*L/2,math.sin(a)*L/2; c.move_to(x-dx,y-dy); c.curve_to(x-dx/3-dy*pie,y-dy/3+dx*pie,x+dx/3-dy*pie,y+dy/3+dx*pie,x+dx,y+dy); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(w); col(c,k,al); c.stroke()
R=random.Random(7)
# ---------------------------------------------------------------- 0 la sala
def sala(c,t,porta):
    lg(c,0,-200,0,1480,(0,'#12302f'),(.6,'#2b6660'),(1,'#1d4a46')); c.rectangle(-700,-300,2500,1800); c.fill()
    rg(c,540,820,860,(0,'#ffe9b0aa'),(.5,'#ffe9b033'),(1,'#ffe9b000')); c.rectangle(-700,-300,2500,1800); c.fill()
    for x in range(-640,1800,150): c.rectangle(x,-300,3,1780); col(c,'#0d2625',.35); c.fill()
    for x,y,w,h,k in():
        c.rectangle(x-26,y-26,w+52,h+52); lg(c,x,y,x+w,y+h,(0,'#f3d27a'),(1,'#8a6126')); c.fill(); c.rectangle(x,y,w,h); lg(c,x,y,x,y+h,(0,k[1]),(1,'#3d4a3a')); c.fill(); ell(c,x+w*.5,y+h*.95,w*.5,h*.3,'#4f6a45'); ell(c,x+w*.7,y+h*.25,26,26,'#fff0c0')
    # faretti
    for x in(300,780): poli(c,[(x-16,150),(x+16,150),(x+(540-x)*.5+150,560),(x+(540-x)*.5-150,560)],'#fff3c8',.10); rr(c,x-20,120,40,56,8); col(c,'#101a1a'); c.fill()
    c.rectangle(-700,110,2500,14); col(c,'#101a1a'); c.fill()
    # cornice d'oro
    x,y,w,h=346,475,389,691
    c.rectangle(x-86,y-60,w+172,h+190); col(c,'#000000',.25); c.fill()
    for d,a,b in((74,'#8a6126','#f7dc8a'),(60,'#f3d27a','#a87830'),(34,'#6b4a1c','#c9a24a'),(20,'#fbe7a4','#b98a38')): c.rectangle(x-d,y-d,w+2*d,h+2*d); lg(c,x-d,y-d,x+w+d,y+h+d,(0,a),(.5,b),(1,a)); c.fill()
    for n in range(12):
        for yy in(y-47,y+h+47): ell(c,x+16+n*(w-32)/11,yy,12,9,'#fff0b8')
    for n in range(20):
        for xx in(x-47,x+w+47): ell(c,xx,y+16+n*(h-32)/19,9,12,'#fff0b8')
    porta(c)
    c.rectangle(x,y,w,h); c.set_line_width(5); col(c,'#3a2810'); c.stroke()
    rr(c,470,1278,140,54,6); col(c,'#f6ecd2'); c.fill(); [ (c.rectangle(488,1292+q*14,104-q*30,5),col(c,'#7a6a4a'),c.fill()) for q in(0,1)]
    # pavimento e pubblico di spalle
    lg(c,0,1440,0,2100,(0,'#7a4a2b'),(1,'#2e1a10')); c.rectangle(-700,1440,2500,900); c.fill(); c.rectangle(-700,1424,2500,26); col(c,'#e9dcc0'); c.fill()
    for n in range(-9,10): linea(c,[(540+n*120,1450),(540+n*300,2100)],4,'#4a2a18')
    for yy in(1500,1580,1700,1880): linea(c,[(-700,yy),(1800,yy)],3,'#4a2a18',.6)
    ell(c,540,1500,300,40,'#ffe9b0',.16)
    def spalle(x,s,v,cap,k,f):
        c.save(); c.translate(x+4*on(t,3,f),1500); c.scale(s,s); ell(c,0,440,170,34,'#000000',.35)
        c.move_to(-150,460); c.curve_to(-170,120,-130,40,-46,18); c.line_to(46,18); c.curve_to(130,40,170,120,150,460); c.close_path(); lg(c,-150,0,150,0,(0,_s(v,.6)),(.5,v),(1,_s(v,.6))); c.fill()
        rr(c,-34,-30,68,70,20); col(c,'#c98f60'); c.fill(); ell(c,0,-96,84,98,cap)
        if k=='c': ell(c,0,-206,44,40,cap)
        if k=='b': c.move_to(-96,-104); c.curve_to(-100,-226,100,-226,96,-104); c.close_path(); col(c,'#a83a2e'); c.fill(); ell(c,0,-196,26,20,'#f3e3c0')
        c.restore()
    spalle(200,1.0,'#c8743a','#3a2418','c',0.); spalle(900,1.08,'#35507a','#5a3a24','b',2.)
def _s(h,f): r=rgb(h); return '#%02x%02x%02x'%tuple(int(cl(v*f)*255) for v in r)
# ---------------------------------------------------------------- 1 la camera gialla e azzurra
def camera(c,t,porta):
    col(c,'#7fb0d8'); c.paint(); X0,X1,Y0,Y1=210,850,300,1120; r=random.Random(3)
    poli(c,[(-20,-20),(X0,Y0),(X0,Y1),(-20,1560)],'#6fa3cf'); poli(c,[(1100,-20),(X1,Y0),(X1,Y1),(1100,1560)],'#6b9cc8'); poli(c,[(-20,-20),(1100,-20),(X1,Y0),(X0,Y0)],'#d9e6c4'); poli(c,[(X0,Y1),(X1,Y1),(1100,1560),(1100,1960),(-20,1960),(-20,1560)],'#b5784a')
    for n in range(150):
        x,y=r.uniform(X0,X1),r.uniform(Y0,Y1); tratto(c,x,y,r.uniform(1.2,1.9),r.uniform(40,90),r.uniform(8,15),('#8fbce0','#74a7d4','#9cc6e6','#6a9ac6')[n%4],.55)
    for n in range(90): x=r.uniform(-20,X0); tratto(c,x,r.uniform(200,1300),1.4,80,14,('#7fb0d8','#5f92c0')[n%2],.5); x=r.uniform(X1,1100); tratto(c,x,r.uniform(200,1300),1.7,80,14,('#7fb0d8','#5f92c0')[n%2],.5)
    for n in range(-7,16): u=n/8; linea(c,[(lerp(X0,X1,u),Y1),(540+(lerp(X0,X1,u)-540)*3.4,1960)],9,'#6e4426',.8)
    for n in range(130):
        y=Y1+(1960-Y1)*r.random()**.8; tratto(c,r.uniform(-20,1100),y,.05+r.uniform(-.12,.12),r.uniform(50,130),r.uniform(8,16),('#c98a55','#a56a3e','#7f9a5a','#d9a066')[n%4],.45)
    for P in([(X0,Y0),(X1,Y0),(X1,Y1),(X0,Y1),(X0,Y0)],[(X0,Y0),(-20,-20)],[(X1,Y0),(1100,-20)],[(X0,Y1),(-20,1560)],[(X1,Y1),(1100,1560)]): linea(c,P,9,'#23415f')
    # porta azzurra a sinistra
    poli(c,[(20,330),(150,410),(150,1190),(20,1400)],'#3f78b8'); spez(c,[(20,330),(150,410),(150,1190),(20,1400)],10,'#1c3556'); linea(c,[(86,380),(86,1290)],7,'#1c3556'); ell(c,134,830,9,11,'#f7d36b')
    # finestra: la porta sul quadro dopo
    px,py,w,h=448,476,184,326
    poli(c,[(px-86,py-10),(px-26,py-26),(px-26,py+h+26),(px-86,py+h+46)],'#5f9a4a'); poli(c,[(px+w+86,py-10),(px+w+26,py-26),(px+w+26,py+h+26),(px+w+86,py+h+46)],'#5f9a4a')
    for q in range(8): linea(c,[(px-80,py+20+q*42),(px-32,py+8+q*42)],6,'#2f5a2a'); linea(c,[(px+w+80,py+20+q*42),(px+w+32,py+8+q*42)],6,'#2f5a2a')
    c.rectangle(px-26,py-26,w+52,h+52); col(c,'#f2c84a'); c.fill_preserve(); c.set_line_width(9); col(c,'#1c3556'); c.stroke(); porta(c); c.rectangle(px,py,w,h); c.set_line_width(6); col(c,'#1c3556'); c.stroke()
    # quadretti a destra
    for x,y,w2,h2,k in(): c.rectangle(x,y,w2,h2); col(c,k); c.fill_preserve(); c.set_line_width(10); col(c,'#d9a03a'); c.stroke_preserve(); c.set_line_width(4); col(c,'#1c3556'); c.stroke(); ell(c,x+w2/2,y+h2*.45,18,24,'#7a4a2b')
    # tavolino con brocca
    poli(c,[(236,940),(420,930),(440,980),(236,1000)],'#e0a040'); linea(c,[(236,940),(420,930),(440,980),(236,1000),(236,940)],8,'#5a3416')
    for x,y in((250,1000),(428,982)): linea(c,[(x,y),(x-4,y+200)],17,'#5a3416'); linea(c,[(x,y),(x-4,y+200)],9,'#d08a34')
    ell(c,300,900,30,40,'#3f78b8'); c.rectangle(288,846,24,30); col(c,'#3f78b8'); c.fill(); ell(c,376,926,34,12,'#ffffff')
    # sedie
    def sedia(x,y,s):
        c.save(); c.translate(x,y); c.scale(s,s)
        for a,b in(((-70,-250),(-70,150)),((70,-240),(70,150)),((-96,0),(-104,190)),((96,0),(104,190))): linea(c,[a,b],25,'#5a3416'); linea(c,[a,b],15,'#e8a83a')
        for yy in(-220,-150,-80): linea(c,[(-70,yy),(70,yy+6)],22,'#5a3416'); linea(c,[(-70,yy),(70,yy+6)],13,'#f0b848')
        P=[(-80,-20),(80,-20),(110,30),(-110,30)]; poli(c,P,'#c9b04a'); linea(c,P+[P[0]],9,'#5a3416')
        for q in range(6): linea(c,[(-86+q*32,-14),(-94+q*36,26)],5,'#8f7a2a')
        c.restore()
    sedia(300,1330,1.0)
    # letto
    poli(c,[(610,1010),(820,980),(1100,1290),(1100,1800),(700,1800)],'#e8a03a'); poli(c,[(640,1030),(812,1008),(1080,1300),(1080,1560),(730,1560)],'#d8432f')
    for n in range(46): u,v=r.random(),r.random(); tratto(c,lerp(lerp(650,810,u),lerp(735,1078,u),v),lerp(1060,1540,v),1.2,60,13,('#e65a3a','#b8321f','#f07a4a')[n%3],.6)
    ell(c,718,1046,74,32,'#f7f0cf'); ell(c,800,1036,54,28,'#f2e6b0'); poli(c,[(596,860),(830,838),(830,1000),(612,1030)],'#f0b040'); linea(c,[(596,860),(830,838),(830,1000),(612,1030),(596,860)],10,'#5a3416')
    poli(c,[(690,1510),(1100,1480),(1100,1830),(700,1850)],'#f0b040'); spez(c,[(1100,1480),(690,1510),(700,1850),(1100,1830)],12,'#5a3416')
    for n in range(26): tratto(c,r.uniform(720,1080),r.uniform(1530,1810),0,80,10,('#ffc85a','#d08a2a')[n%2],.6)
    linea(c,[(610,1030),(700,1510)],12,'#5a3416')
    c.new_path()
# ---------------------------------------------------------------- 2 la notte che gira
ST=[(150,300,70),(330,640,54),(520,250,60),(120,820,46),(560,820,64),(900,860,52),(980,190,50),(330,120,40),(720,980,40)]
VO=[(430,520,1.,250),(640,700,-1.,190)]+[(x,y,.8,r*1.6) for x,y,r in ST]+[(760,420,1.,300)]
def _campo(x,y):
    vx,vy=1.,.12*math.sin(x/160)
    for a,b,s,r in VO: d=math.hypot(x-a,y-b); q=2.4*s*math.exp(-(d/r)**2); vx+=-(y-b)/max(d,1)*q; vy+=(x-a)/max(d,1)*q
    return math.atan2(vy,vx)
def _notte():
    r=random.Random(11); L=[]
    for n in range(1500):
        x,y=r.uniform(-20,1100),r.uniform(-20,1330); k=('#1d3f8f','#2f62b5','#4f8fd0','#8fc0e0','#16306f','#3a74bf','#cfe3d8')[r.choice((0,0,1,1,2,2,3,4,4,5,6))]
        m=min([math.hypot(x-a,y-b)/(q*1.9) for a,b,q in ST]+[math.hypot(x-760,y-420)/330])
        if m<1: k=('#f7e27a','#ffe9a0','#e8d06a','#cfe0a8')[r.randrange(4)] if r.random()>m*.75 else k
        L.append((x,y,_campo(x,y),r.uniform(34,76),r.uniform(8,14),k,r.uniform(-.22,.22),r.uniform(0,6)))
    return L
NOT=_notte()
def notte(c,t,porta):
    lg(c,0,0,0,1300,(0,'#17326f'),(.6,'#2a5aa8'),(1,'#7fb0cf')); c.paint()
    for x,y,a,L,w,k,p,f in NOT: d=9*on(t,5,f); tratto(c,x+math.cos(a)*d,y+math.sin(a)*d,a,L,w,k,.88,p)
    for n,(x,y,r) in enumerate(ST):
        q=1+.07*on(t,8,n); 
        for j,(z,k) in enumerate(((1.,'#f3d95a'),(.62,'#ffef9a'),(.32,'#ffffff'))): ell(c,x,y,r*z*q*.72,r*z*q*.72,k,.9)
    ell(c,760,420,212,212,'#f2c23a',.55); ell(c,760,420,186,186,'#ffd84a'); porta(c)
    # colline
    for P,k,q in(([(-20,1330),(180,1200),(380,1250),(600,1170),(820,1090),(1100,1150)],'#2b4f8f','#5a86c0'),([(-20,1430),(240,1330),(480,1390),(760,1290),(1100,1340)],'#1f3f73','#4a7ab5')):
        curva(c,P); c.line_to(1100,1960); c.line_to(-20,1960); c.close_path(); col(c,k); c.fill()
        for j in range(4): curva(c,[(x,y+26+j*34) for x,y in P]); c.set_line_width(12); c.set_line_cap(C.LINE_CAP_ROUND); col(c,q,.5-.08*j); c.stroke()
    lg(c,0,1420,0,1960,(0,'#24497a'),(1,'#13274a')); c.rectangle(-20,1470,1140,500); c.fill(); r=random.Random(5)
    for n in range(120): tratto(c,r.uniform(-20,1100),r.uniform(1480,1920),r.uniform(-.3,.2),70,13,('#2f5f8a','#3f7a7a','#1b3a66','#5a8a6a')[n%4],.6)
    for n in range(11):
        x=350+n*68+(n%3)*8; y=1530+(n*37)%90; h=62+(n%3)*18; c.rectangle(x,y-h,62,h); col(c,('#4a6a9a','#6a86a8','#38557f')[n%3]); c.fill_preserve(); c.set_line_width(6); col(c,'#0f1f3d'); c.stroke(); poli(c,[(x-10,y-h),(x+31,y-h-44),(x+72,y-h)],('#8a5a3a','#3f5f7a','#a0683a')[n%3]); c.rectangle(x+22,y-h+20,18,22); col(c,'#ffd84a'); c.fill()
    poli(c,[(700,1520),(716,1230),(728,1170),(740,1230),(756,1520)],'#4a6a9a'); linea(c,[(700,1520),(716,1230),(728,1170),(740,1230),(756,1520)],6,'#0f1f3d')
    # cipresso
    c.move_to(-40,1960); c.curve_to(20,1500,30,1300,90,1080); c.curve_to(110,960,130,880,150,800); c.curve_to(180,900,200,980,206,1090); c.curve_to(260,1300,270,1600,330,1960); c.close_path(); col(c,'#142a22'); c.fill()
    for n in range(110): u=r.random(); y=lerp(860,1940,u); x=150+r.uniform(-1,1)*lerp(14,150,u); tratto(c,x,y,-1.57+r.uniform(-.3,.3)+.05*on(t,4,n),lerp(50,120,u),12,('#2f5a3a','#1b3a2a','#4a6a3a','#6a5a2a')[n%4],.8,.2)
# ---------------------------------------------------------------- 3 la ragazza
def ragazza(c,t,porta):
    rg(c,480,900,1500,(0,'#2a2f33'),(1,'#0c0e10')); c.rectangle(-700,-300,2500,2600); c.fill()
    # spalla e giacca
    c.move_to(-420,2300); c.curve_to(-300,1640,60,1460,380,1400); c.line_to(700,1330); c.curve_to(980,1440,1160,1700,1260,2300); c.close_path(); lg(c,-100,1400,1100,2000,(0,'#c99a4a'),(.45,'#9a6c2c'),(1,'#3a2710')); c.fill()
    for n in range(9): linea(c,[(120+n*92,1500+abs(n-4)*16),(70+n*110,1700),(40+n*128,1980)],16,'#5f4018',.45); linea(c,[(140+n*92,1510+abs(n-4)*16),(96+n*110,1700),(70+n*128,1980)],8,'#e8c06a',.35)
    # collo e colletto
    c.move_to(420,1130); c.curve_to(440,1300,400,1380,360,1430); c.line_to(760,1400); c.curve_to(700,1290,700,1180,716,1000); c.close_path(); lg(c,400,0,760,0,(0,'#d9a274'),(.5,'#b57a4c'),(1,'#5a3520')); c.fill()
    c.move_to(330,1440); c.curve_to(450,1380,620,1370,770,1340); c.curve_to(800,1390,800,1420,780,1450); c.curve_to(620,1450,460,1470,350,1520); c.close_path(); lg(c,330,1400,800,1450,(0,'#fff8e8'),(1,'#a89a84')); c.fill()
    # coda del turbante
    c.move_to(690,420); c.curve_to(900,560,900,900,880,1330); c.curve_to(850,1420,800,1440,770,1400); c.curve_to(770,1000,740,760,640,560); c.close_path(); lg(c,700,400,860,1400,(0,'#e8c65a'),(.5,'#c99a3a'),(1,'#6b4a1c')); c.fill()
    for n in range(5): linea(c,[(700+n*22,560),(790+n*18,760),(800+n*18,1000),(784+n*18,1330)],7,'#8a6424',.6)
    # viso
    c.move_to(250,640); c.curve_to(190,800,206,960,262,1080); c.curve_to(310,1190,400,1262,480,1250); c.curve_to(600,1236,716,1090,736,900); c.curve_to(750,740,720,600,640,540); c.line_to(330,540); c.close_path()
    rg(c,390,880,470,(0,'#ffe2bd'),(.5,'#f0c296'),(.8,'#d09468'),(1,'#8a5434')); c.fill()
    ell(c,322,1010,74,60,'#e88a6a',.20); ell(c,600,1010,80,70,'#e88a6a',.14)
    # naso
    c.move_to(392,800); c.curve_to(372,900,346,960,350,996); c.curve_to(372,1022,410,1018,430,1004); c.set_line_width(9); col(c,'#c08058',.65); c.stroke(); ell(c,372,960,15,26,'#fff3dc',.55); ell(c,396,1012,15,6,'#7a4028',.8)
    # occhi (battono piano)
    b=1
    for x,w in((302,66),(516,78)):
        y=826; c.save(); c.translate(x,y); c.scale(1,b)
        c.move_to(-w,6); c.curve_to(-w*.5,-46,w*.5,-48,w,0); c.curve_to(w*.5,34,-w*.5,38,-w,6); c.close_path(); col(c,'#fbf3e4'); c.fill_preserve(); c.save(); c.clip(); ell(c,4,-6,33,35,'#5a5a4a'); ell(c,4,-6,20,22,'#0c0e10'); ell(c,-8,-18,9,9,'#ffffff'); c.restore()
        c.move_to(-w,6); c.curve_to(-w*.5,-46,w*.5,-48,w,0); c.set_line_width(10); col(c,'#5a3018'); c.stroke(); c.restore()
        c.move_to(x-w*.9,y-62); c.curve_to(x-w*.3,y-90,x+w*.4,y-92,x+w,y-60); c.set_line_width(7); col(c,'#b07a50',.55); c.stroke()
    # bocca socchiusa
    c.move_to(316,1106); c.curve_to(350,1080,372,1086,390,1094); c.curve_to(410,1082,450,1084,484,1104); c.curve_to(450,1150,360,1156,316,1106); c.close_path(); lg(c,316,1080,484,1150,(0,'#e0604a'),(1,'#a8382c')); c.fill(); c.move_to(328,1108); c.curve_to(370,1104,420,1102,474,1106); c.curve_to(430,1118,370,1120,328,1108); col(c,'#5a1812'); c.fill(); ell(c,386,1134,26,6,'#ffd0c0',.7); ell(c,470,1106,6,5,'#ffffff',.7)
    # turbante azzurro
    c.move_to(236,700); c.curve_to(196,440,330,250,520,250); c.curve_to(720,250,800,420,770,700); c.curve_to(760,820,740,860,716,900); c.curve_to(700,720,600,600,440,590); c.curve_to(340,590,270,640,236,700); c.close_path(); lg(c,220,300,780,820,(0,'#8fc3ea'),(.45,'#3f7fc0'),(1,'#16305a')); c.fill()
    for n in range(7): c.move_to(262+n*20,640-n*26); c.curve_to(330+n*30,430-n*16,560+n*18,380-n*8,744-n*4,640+n*24); c.set_line_width(12 if n%2 else 8); col(c,('#bfe0f7','#1f4a86')[n%2],.55); c.stroke()
    c.move_to(520,252); c.curve_to(600,180,760,230,770,360); c.curve_to(760,470,700,520,650,560); c.curve_to(680,440,640,330,520,252); c.close_path(); lg(c,540,200,760,540,(0,'#f7e08a'),(1,'#a8782c')); c.fill()
    # la perla
    linea(c,[(700,930),(694,1040)],6,'#c9a24a'); x,y,r=PO[3][2]; ell(c,x+10,y+16,r+6,r+6,'#000000',.35); ell(c,x,y,r+2,r+2,'#cfd6dc'); porta(c)
# ---------------------------------------------------------------- 4 la grande onda
def onda(c,t,porta):
    lg(c,0,-300,0,1500,(0,'#cdbb94'),(.5,'#ecdfc0'),(1,'#d8c9a4')); c.rectangle(-700,-300,2500,2700); c.fill()
    m=10*on(t,4); BL,MD,CH='#173a63','#2f6a9f','#9cc4d8'
    # Fuji
    poli(c,[(470,1330),(700,1130),(740,1130),(980,1330)],'#5a7a96'); poli(c,[(640,1182),(700,1130),(740,1130),(800,1180),(766,1190),(742,1168),(716,1194),(690,1170)],'#ffffff')
    # onde di fondo a destra
    curva(c,[(560,1350),(760,1290),(960,1210),(1180,1060),(1420,900),(1800,900)]); c.line_to(1800,2300); c.line_to(400,2300); c.close_path(); col(c,MD); c.fill()
    for j in range(6): curva(c,[(600,1400+j*56),(800,1350+j*56),(1000,1280+j*58),(1260,1120+j*62),(1700,1000+j*66)]); c.set_line_width(20); col(c,(CH,BL)[j%2],.8); c.stroke()
    # la grande onda (sinistra), con la cresta che ricade
    def corpo_(): 
        c.move_to(-700,2300); c.line_to(-700,980); c.curve_to(-420,760,-160,690,120,730+m); c.curve_to(360,740+m,560,850+m,640,1030+m); c.curve_to(560,960+m,470,950+m,400,990+m); c.curve_to(330,1040,300,1160,350,1290); c.curve_to(420,1460,620,1540,860,1560); c.curve_to(1100,1580,1400,1520,1800,1560); c.line_to(1800,2300); c.close_path()
    corpo_(); lg(c,0,700,0,1900,(0,'#2a609a'),(1,'#12305a')); c.fill(); c.save(); corpo_(); c.clip()
    for j in range(11):
        o=j*54; c.move_to(-700,1010+o); c.curve_to(-420,800+o,-160,740+o*.94,60,790+o*.8+m); c.curve_to(240,840+o*.6,300-o*.3,1000+o*.5,330-o*.25,1200+o*.5); c.curve_to(390-o*.2,1420+o*.5,600,1590+o*.6,900,1620+o*.6); c.curve_to(1200,1650+o*.6,1500,1600+o*.6,1800,1640+o*.6); c.set_line_width(20); c.set_line_cap(C.LINE_CAP_ROUND); col(c,(CH,'#1b4577','#e9f2f2')[j%3],.9); c.stroke()
    c.restore()
    # schiuma: artigli
    r=random.Random(9)
    def art(x,y,a,s):
        c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); c.move_to(-34,-26); c.curve_to(10,-44,60,-26,78,16); c.curve_to(82,36,70,52,58,58); c.curve_to(62,34,46,20,28,22); c.curve_to(40,40,34,62,20,70); c.curve_to(22,46,4,34,-14,36); c.curve_to(-4,52,-12,70,-26,74); c.curve_to(-22,46,-38,30,-50,26); c.close_path(); col(c,'#fdfaf0'); c.fill_preserve(); c.set_line_width(6); col(c,BL); c.stroke(); c.restore()
    P=[(-420,790,.0),(-300,744,.0),(-180,716,.05),(-60,706,.1),(60,712,.15),(180,728,.2),(290,752,.35),(390,792,.5),(480,846,.65),(556,914,.8),(616,990,1.),(640,1050,1.3)]
    G=[]
    for i in range(len(P)-1):
        for v in(0.,.34,.67): G.append(tuple(lerp(P[i][j],P[i+1][j],v) for j in range(3)))
    for n,(x,y,a) in enumerate(G): z=.62+.42*((n*7)%5)/4; art(x-14,y+44+m+5*on(t,6,n+2),a+.45,z*.8)
    for n,(x,y,a) in enumerate(G): z=.62+.42*((n*7)%5)/4; art(x+8*math.sin(n*2.3),y+m+5*on(t,6,n)+10*math.sin(n*1.7),a+.25*math.sin(n*1.9),z)
    for n in range(46): u=r.random(); ell(c,lerp(60,900,u)+8*on(t,3,n),lerp(620,1120,r.random())+u*120+14*on(t,5,n),r.uniform(5,13),r.uniform(5,13),'#fdfaf0')
    # barche
    for x,y,s,a in((760,1500,1.,-.10),(300,1700,1.25,.08)):
        c.save(); c.translate(x,y+8*on(t,5,x)); c.rotate(a+.03*on(t,5,x+1)); c.scale(s,s); c.move_to(-300,-50); c.curve_to(-160,40,160,46,320,-70); c.curve_to(200,86,-180,90,-300,-50); c.close_path(); col(c,'#d8b06a'); c.fill_preserve(); c.set_line_width(8); col(c,'#3a2a1a'); c.stroke()
        for q in range(6): ell(c,-150+q*56,-4,20,17,'#2f4a72'); ell(c,-138+q*56,-26,14,14,'#e9c79a'); ell(c,-138+q*56,-34,14,8,'#1a1410')
        c.restore()
    curva(c,[(-700,1800),(-300,1730),(60,1800),(400,1850),(760,1780),(1100,1830),(1800,1760)]); c.line_to(1800,2400); c.line_to(-700,2400); c.close_path(); col(c,BL); c.fill()
    for n in range(12): art(-620+n*190,1800+(n%3)*22+6*on(t,6,n),.1,1.15)
    # il cartiglio in alto: qui dentro c'è il quadro dopo
    x,y=PO[4][0],PO[4][1]; w,h=W*PO[4][3],H*PO[4][3]; c.rectangle(x-16,y-16,w+32,h+32); col(c,'#f6ecd0'); c.fill_preserve(); c.set_line_width(7); col(c,'#8a2f22'); c.stroke(); porta(c); c.rectangle(x,y,w,h); c.set_line_width(4); col(c,'#3a2a1a'); c.stroke()
    rr(c,x+w+44,y+h-86,70,86,10); col(c,'#b5362a'); c.fill(); c.rectangle(x+w+58,y+h-72,42,58); c.set_line_width(7); col(c,'#f6ecd0'); c.stroke(); linea(c,[(x+w+79,y+h-72),(x+w+79,y+h-14)],7,'#f6ecd0'); linea(c,[(x+w+58,y+h-43),(x+w+100,y+h-43)],7,'#f6ecd0')
# ---------------------------------------------------------------- 5 l'urlo
def _cielo():
    r=random.Random(21); L=[]
    for n in range(620):
        y=r.uniform(-20,900); x=r.uniform(-20,1100); L.append((x,y,r.uniform(90,220),r.uniform(12,24),('#e8542a','#f2832e','#f7b23c','#c93a24','#f9d06a','#e0662a','#8fa8b0')[r.choice((0,0,1,1,2,2,3,3,4,5,6))],r.uniform(0,6)))
    return L
CIE=_cielo()
def urlo(c,t,porta):
    col(c,'#e8702e'); c.paint(); f=lambda x,y: .32*math.cos(x/170+y/210)
    for x,y,L,w,k,p in CIE: tratto(c,x+7*on(t,4,p),y,f(x,y),L,w,k,.85,.12)
    # fiordo e collina
    c.move_to(-20,900); c.curve_to(200,850,380,930,560,880); c.curve_to(760,820,900,860,1100,760); c.line_to(1100,1960); c.line_to(-20,1960); c.close_path(); col(c,'#23365a'); c.fill(); r=random.Random(4)
    for n in range(190): x,y=r.uniform(-20,1100),r.uniform(900,1500); tratto(c,x+6*on(t,4,n),y,.5*math.sin(x/140+y/90),r.uniform(80,180),15,('#2f5a8a','#1a2a4a','#4a7a9a','#6a8a6a','#c9903a','#3a4f7a')[n%6],.75,.25)
    ell(c,470,900,120,24,'#f2c24a',.7)
    # ponte
    poli(c,[(-20,1120),(1100,1700),(1100,1960),(-20,1960)],'#8a4a2a')
    for n in range(26): a=n*.022; linea(c,[(-20,1130+n*34),(1100,1700+n*46)],15,('#a8602f','#6a3420','#c9803a','#7f5a4a')[n%4],.8)
    for d,w in((0,30),(70,20),(130,20)): linea(c,[(-20,1010+d),(1100,1500+d*1.5)],w+10,'#3a1c14'); linea(c,[(-20,1010+d),(1100,1500+d*1.5)],w,'#b5622f')
    for x in(30,160): y=1010+(x+20)*.4375; linea(c,[(x,y),(x,y+200)],26,'#6a3420')
    for x,s in((86,1.),(170,.9)): y=1040+x*.3; c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-30,90); c.curve_to(-34,-30,-20,-60,0,-62); c.curve_to(20,-60,34,-30,30,90); c.close_path(); col(c,'#1a1a28'); c.fill(); ell(c,0,-82,17,22,'#1a1a28'); ell(c,0,-100,27,7,'#1a1a28'); c.restore()
    # figura
    w_=12*on(t,6); c.move_to(330,1960); c.curve_to(300+w_,1700,440-w_,1560,420,1420); c.line_to(660,1420); c.curve_to(650+w_,1560,800-w_,1700,780,1960); c.close_path(); lg(c,330,1400,780,1960,(0,'#2a2f45'),(1,'#12141f')); c.fill()
    for n in range(9): c.move_to(430+n*28,1440); c.curve_to(400+n*32+w_,1600,430+n*30-w_,1720,360+n*50,1960); c.set_line_width(11); col(c,('#3f4a6a','#1a1d2c','#5a5a6a')[n%3],.8); c.stroke()
    q=1+.012*on(t,22); c.save(); c.translate(540,1040); c.scale(q,1/q); c.translate(-540,-1040)
    c.move_to(540,700); c.curve_to(730,700,790,850,756,1010); c.curve_to(736,1110,700,1160,690,1240); c.curve_to(670,1370,610,1420,540,1420); c.curve_to(470,1420,410,1370,390,1240); c.curve_to(380,1160,344,1110,324,1010); c.curve_to(290,850,350,700,540,700); c.close_path(); rg(c,520,960,460,(0,'#f0dfa4'),(.6,'#d9b878'),(1,'#9a7a4a')); c.fill_preserve(); c.set_line_width(9); col(c,'#4a3020'); c.stroke()
    for n in range(7): c.move_to(400+n*22,760+abs(n-3)*8); c.curve_to(380+n*26,850,370+n*34,900,384+n*50,960); c.set_line_width(8); col(c,('#f7ecc0','#b08a52')[n%2],.5); c.stroke()
    for x in(454,626): ell(c,x,950,58,66,'#8a6a42',.65); ell(c,x,952,42,48,'#fbf3d8'); c.arc(x,952,42,0,7); c.set_line_width(7); col(c,'#4a3020'); c.stroke(); ell(c,x+4*on(t,7),956,11,13,'#1a1410')
    for x in(524,556): ell(c,x,1062,7,11,'#4a3020')
    a,b=PO[5][2][2],PO[5][2][3]; ell(c,540,1220,a+15,b+15,'#7a4a30'); ell(c,540,1220,a+6,b+6,'#2a1210'); c.restore(); porta(c)
    # mani
    for s in(-1,1):
        c.save(); c.translate(540,0); c.scale(s,1)
        c.move_to(300,1960); c.curve_to(330,1700,310,1500,262,1380); c.line_to(170,1410); c.curve_to(190,1560,170,1760,150,1960); c.close_path(); col(c,'#23283c'); c.fill()
        c.move_to(262,1390); c.curve_to(290,1280,276,1120,236,960); c.curve_to(222,930,196,946,204,980); c.curve_to(214,1050,212,1100,204,1150); c.curve_to(180,1240,160,1330,176,1410); c.close_path(); lg(c,170,1000,280,1400,(0,'#ecd89a'),(1,'#b08a52')); c.fill_preserve(); c.set_line_width(9); col(c,'#4a3020'); c.stroke()
        for n in range(3): c.move_to(222+n*15,985+n*34); c.curve_to(236+n*14,1080,240+n*12,1160,232+n*12,1240); c.set_line_width(7); col(c,'#6a4a2a',.7); c.stroke()
        c.restore()
# ---------------------------------------------------------------- 6 la signora
def signora(c,t,porta):
    lg(c,0,-300,0,2200,(0,'#8fae9a'),(.32,'#b9b98a'),(.55,'#8a8a56'),(1,'#3a3a20')); c.rectangle(-700,-500,2500,2900); c.fill()
    # paesaggio
    for s,x0 in((-1,60),(1,1020)):
        c.save(); c.translate(x0,0); c.scale(s,1)
        for n,(y,k) in enumerate(((560,'#7f9a8f'),(700,'#6f8a72'),(880,'#6a7a4a'),(1080,'#55602f'))): c.move_to(-300,y+60); c.curve_to(-160,y-70,-60,y+40,40,y-40); c.curve_to(200,y-110,360,y+60,760,y-30); c.line_to(760,2300); c.line_to(-300,2300); c.close_path(); col(c,k); c.fill()
        if s<0: curva(c,[(-20,1340),(90,1220),(30,1100),(150,1010),(90,930),(190,860)]); c.set_line_width(26); col(c,'#cdbd86',.8); c.stroke()
        else:
            curva(c,[(-60,1010),(60,985),(220,1030),(420,990)]); c.set_line_width(34); col(c,'#a9c0b8',.9); c.stroke()
            for q in range(4): c.arc(-40+q*46,1006,19,math.pi,0); c.set_line_width(11); col(c,'#7a5a3a'); c.stroke()
        c.restore()
    # capelli e velo
    c.move_to(140,2100); c.curve_to(120,1500,170,900,250,640); c.curve_to(330,380,750,380,830,640); c.curve_to(910,900,960,1500,940,2100); c.close_path(); lg(c,140,0,940,0,(0,'#2a1a10'),(.5,'#4a3018'),(1,'#1c120a')); c.fill()
    for s in(-1,1):
        for n in range(8): c.move_to(540+s*(250+n*12),760); c.curve_to(540+s*(320+n*12),1000,540+s*(270+n*18),1300,540+s*(330+n*12),1700); c.set_line_width(8); col(c,('#6a4826','#1a1008')[n%2],.6); c.stroke()
    # collo, petto, abito
    c.move_to(400,1240); c.curve_to(410,1440,300,1520,170,1590); c.line_to(170,2000); c.line_to(910,2000); c.line_to(910,1590); c.curve_to(780,1520,670,1440,680,1240); c.close_path(); lg(c,0,1240,0,1800,(0,'#c08a54'),(.4,'#e8c08a'),(1,'#d0a068')); c.fill()
    c.move_to(-120,2300); c.curve_to(-60,1700,130,1590,250,1580); c.curve_to(380,1760,700,1760,830,1580); c.curve_to(950,1590,1140,1700,1200,2300); c.close_path(); lg(c,0,1560,0,2000,(0,'#4a4a26'),(1,'#1f1f10')); c.fill(); curva(c,[(250,1580),(400,1712),(540,1740),(680,1712),(830,1580)]); c.set_line_width(20); col(c,'#c9a24a'); c.stroke()
    for n in range(17): u=n/16; x=lerp(262,818,u); y=1590+150*math.sin(u*math.pi)**.8; ell(c,x,y+4,6,9,'#fff0b8')
    # viso
    c.move_to(540,470); c.curve_to(740,470,812,640,800,860); c.curve_to(792,1080,690,1340,540,1346); c.curve_to(390,1340,288,1080,280,860); c.curve_to(268,640,340,470,540,470); c.close_path(); rg(c,500,820,640,(0,'#fbe0ac'),(.45,'#eec488'),(.75,'#cf9a5e'),(1,'#8a5c30')); c.fill()
    ell(c,390,1010,92,74,'#d8865a',.16); ell(c,690,1010,92,74,'#d8865a',.16); ell(c,540,610,190,90,'#fff0cc',.28)
    # naso
    c.move_to(486,800); c.curve_to(490,900,476,960,472,1006); c.curve_to(480,1034,510,1030,528,1036); c.curve_to(552,1044,580,1036,592,1010); c.set_line_width(9); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'#a8703c',.7); c.stroke(); ell(c,534,980,16,44,'#fff3d4',.4); ell(c,506,1026,12,6,'#7a4a28',.7); ell(c,564,1028,12,6,'#7a4a28',.7)
    # bocca: sorride un po' di più quando ci avviciniamo
    c.move_to(430,1144); c.curve_to(480,1128,510,1130,540,1138); c.curve_to(570,1130,604,1126,656,1132); c.curve_to(604,1186,484,1190,430,1144); c.close_path(); lg(c,430,1120,656,1180,(0,'#b5603f'),(1,'#9a4a32')); c.fill(); c.move_to(404,1122); c.curve_to(470,1162,606,1164,688,1108); c.set_line_width(8); col(c,'#6a2c1c'); c.stroke(); ell(c,540,1230,60,16,'#b07a44',.35)
    # occhi
    for x in(408,672):
        y=820; c.save(); c.translate(x,y); c.push_group() if 0 else None; c.scale(.9,1); c.move_to(-122,12); c.curve_to(-70,-72,70,-78,122,2); c.curve_to(70,62,-70,68,-122,12); c.close_path(); col(c,'#fbf0d4'); c.fill_preserve(); c.save(); c.clip(); lg(c,0,-70,0,-10,(0,'#7a5030cc'),(1,'#8a603c00')); c.paint(); ell(c,0,-4,60,60,'#5a3416'); c.arc(0,-4,60,0,7); c.set_line_width(6); col(c,'#2a1608'); c.stroke()
        for n in range(20): a=n*TAU/20; linea(c,[(48*math.cos(a),-4+48*math.sin(a)),(57*math.cos(a),-4+57*math.sin(a))],3,'#a8703c',.8)
        ell(c,0,-4,46,46,'#0c0704'); c.restore(); c.move_to(-126,14); c.curve_to(-70,-74,70,-80,126,2); c.set_line_width(12); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'#4a2a14'); c.stroke(); c.move_to(-126,10); c.curve_to(-84,-104,84,-110,126,-2); c.curve_to(70,-84,-70,-78,-126,10); c.close_path(); lg(c,0,-84,0,-40,(0,'#e2b47c'),(1,'#a87444')); c.fill(); c.move_to(-120,-4); c.curve_to(-80,-106,80,-112,120,-14); c.set_line_width(6); col(c,'#8a5a30',.7); c.stroke()
        c.restore()
    porta(c)
    ell(c,392,800,11,11,'#ffffff',.9)
    for q in(-1,1):
        c.save(); c.translate(540,0); c.scale(q,1); c.move_to(0,480); c.curve_to(120,560,214,650,236,800); c.curve_to(250,960,226,1130,196,1290); c.line_to(300,1500); c.line_to(400,1400); c.curve_to(400,900,330,440,0,430); c.close_path(); lg(c,60,460,340,900,(0,'#5a3a20'),(.5,'#3a2414'),(1,'#1c120a')); c.fill()
        for n in range(6): c.move_to(6+n*8,478-n*6); c.curve_to(150+n*14,540-n*6,240+n*14,680,254+n*16,880); c.curve_to(256+n*14,1080,240+n*14,1200,250+n*14,1400); c.set_line_width(6); col(c,('#7a5430','#1a1008')[n%2],.55); c.stroke()
        c.restore()
    c.move_to(250,640); c.curve_to(330,440,750,440,830,640); c.set_line_width(7); col(c,'#1a1008',.7); c.stroke()
# ---------------------------------------------------------------- porte: (px,py,forma,q,tinta)
def tonda(cx,cy,q): return (cx-540*q,cy-960*q,(cx,cy,1102*q),q)
PO=[(346,475,None,.36),(448,476,None,.17),tonda(760,420,.15),tonda(694,1096,.066),(150,356,None,.16),(540-54,1220-96,(540,1220,76.4,135.8),.1),tonda(672,816,.0390)]
SC=[sala,camera,notte,ragazza,onda,urlo,signora]
TI=[None,None,('#ffd84a',.86),('#e6eaee',.80),None,('#1a0a08',.86),('#0a0604',.90)]
LN=[-math.log(p[3]) for p in PO]; TOT=sum(LN); CUT=[DUR*sum(LN[:k])/TOT for k in range(8)]
def disegna(c,k,t,u,prof):
    """scena k in coordinate 1080x1920; u = quanto siamo vicini alla porta (toglie la tinta)"""
    px,py,f,q=PO[k]
    def porta(c):
        c.save(); c.new_path()
        if f is None: c.rectangle(px,py,W*q,H*q)
        elif len(f)==3: c.arc(f[0],f[1],f[2],0,7)
        else: c.save(); c.translate(f[0],f[1]); c.scale(f[2],f[3]); c.arc(0,0,1,0,7); c.restore()
        c.clip()
        if prof<=0: c.set_source_rgb(*rgb(('#2b6660','#7fb0d8','#2a5aa8','#1a1d20','#e0d2b0','#e8702e','#c9a870')[(k+1)%7])); c.paint()
        else: c.save(); c.translate(px,py); c.scale(q,q); disegna(c,(k+1)%7,t,0.,prof-1); c.restore()
        if TI[k]:
            a=TI[k][1]*(1-ease(cl((u-.12)/.62)))
            if a>0:
                col(c,TI[k][0],a); c.paint()
                if k==3: X,Y,Z=f; c.save(); c.translate(X,Y); c.scale(Z,Z); rg(c,-.35,-.4,1.5,(0,'#ffffff%02x'%int(230*a/TI[k][1])),(.35,'#ffffff00'),(1,'#2a3038%02x'%int(190*a/TI[k][1]))); c.paint(); c.restore()
                if k==2: X,Y,Z=f; ell(c,X+Z*.42,Y-Z*.10,Z*.80,Z*.80,'#f2b23a',.75*a)
        c.restore(); c.new_path()
    SC[k](c,t,porta)
def quadro(c,t):
    t=t%DUR; k=max(j for j in range(7) if t>=CUT[j]-1e-9); u=(t-CUT[k])/(CUT[k+1]-CUT[k]); px,py,f,q=PO[k]
    z=q**-u; fx,fy=px/(1-q),py/(1-q); c.save(); c.translate(fx,fy); c.scale(z,z); c.translate(-fx,-fy); disegna(c,k,t,u,3 if u>.6 else 2); c.restore()
def draw(c,t,W_=W,H_=H):
    quadro(c,t)
    scritta(c,['QUANTI QUADRI','FAMOSI RICONOSCI?'],250,82,1,['#ffffff','#ffe08a'],x=500,maxw=820)
    scritta(c,['scrivi il numero nei commenti'],1486,54,1,['#ffffff'],x=500)
def musica():
    """marimba che sale senza fine (come lo zoom) e si richiude: tutto fatto da noi"""
    n=int(DUR*SR); y=np.zeros(n*2,np.float32); passi=int(DUR*4); SC_=[0,4,7,11,14,11,7,4]; AC=[0,5,-3,2,-5,4,-1]
    for j in range(passi):
        t0=j*DUR/passi; k=max(q for q in range(7) if t0>=CUT[q]-1e-9); s=AC[k]+SC_[j%8]; g=(j%16)/16
        for o,a in((0,1-g*.0),(12,.35)):
            f=220*2**((s+o)/12); T=np.arange(int(1.1*SR))/SR; x=(.10*a*(np.sin(TAU*f*T)+.35*np.sin(TAU*4*f*T)*np.exp(-T*18))*np.exp(-T*5.5)*np.minimum(1,T/.004)).astype(np.float32); i=int(t0*SR); y[i:i+len(x)]+=x
    for k in range(7):   # basso e accordo lungo
        a,b=CUT[k],CUT[k+1]; T=np.arange(int((b-a+.5)*SR))/SR; e=np.minimum(1,T/.35)*np.minimum(1,(b-a+.5-T)/.5); x=sum(v*np.sin(TAU*110*2**((AC[k]+d)/12)*T+.6*np.sin(TAU*.31*T)) for d,v in((-12,.07),(0,.05),(7,.035),(16,.02)))*e; i=int(a*SR); y[i:i+len(x)]+=x.astype(np.float32)
        w=sfx('whoosh')*1.1; i=max(0,int((b-.38)*SR)); y[i:i+len(w)]+=w; d=sfx('ding')*.5; i=int((b%DUR)*SR); y[i:i+len(d)]+=d
    y[:n]+=y[n:]; return y[:n]
if __name__=='__main__':
    if sys.argv[1]=='s':
        T=[float(x) for x in sys.argv[2:]] or [CUT[k]+.02 for k in range(7)]+[lerp(CUT[k],CUT[k+1],.6) for k in range(7)]
        for n in range(0,len(T),7): stills(draw,T[n:n+7],W,H,LAV+f'inf_{n//7}.jpg',.27)
    else:
        m=musica(); scrivi(np.repeat(m[:,None],2,1),LAV+'inf.wav',-16); render(draw,DUR,W,H,LAV+'infinito_v.mp4',LAV+'inf.wav')
