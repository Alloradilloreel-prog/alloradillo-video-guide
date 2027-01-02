"""Pezzi dei due Short del 2/1/2027: il postino Cheval (sassi, carriola, palazzo nostro semplificato, tomba) e la Befana del vigile (vigile col casco bianco, pedana, pacchi, auto, furgone, semaforo)."""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','2027-01-04','sorgenti'))
from comune05 import *
import omini,inspect,comune04
exec(inspect.getsource(comune04.gallina).replace("forma(c,'#ffffff'","forma(c,'#c97a45'").replace('#e9e4dc','#a85f35'))   # gallina marrone: si stacca dal casco bianco (giudice, 2/1)
K0='#a9b6cc'   # il sasso da cui comincia tutto: grigio azzurro, si stacca dal palazzo
# ------------------------------------------------- Cheval
PC=dict(cap='corti',capk='#5a3b26',baffi='folti',bafk='#5a3b26',vest='divisa',vk='#3a5f96',cappello='postino',ck='#2b4674',cf='#f4c542',pk='#2b3a58',w=90,naso='l',scarpe='#2b1c14',fase=.5)
PV=dict(PC,capk='#e9e4dc',bafk='#e9e4dc',vest='camicia',vk='#8fae9a',v2='#ffffff')      # vecchio, in camicia
VA=dict(cap='chignon',capk='#6b3a2a',vest='abito',vk='#a8553a',gonna=1,w=84,naso='p',ciglia=1,fase=1.1); VB=dict(cap='calvo',capk='#8a5a34',baffi='su',vest='giacca',vk='#6b6f4a',v2='#efe6d4',cappello='coppola',ck='#5a4a38',pk='#4a403c',w=100,naso='g',fase=2.3)
SK_=('#cdb48a','#b99c70','#dcc9a2','#a98f6c','#c7a77a')
def sasso(c,x,y,s,rot=0,viso=0,t=0,k='#cdb48a'):
    """sasso strano, tutto bitorzoli; (x,y) = base"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    poly(c,[(-96,0),(-130,-30,-118,-74,-84,-78),(-92,-128,-40,-150,-18,-118),(-4,-176,58,-170,58,-122),(104,-134,128,-84,98,-62),(134,-34,110,0,84,0)]); forma(c,k,11,26)
    for a,b,r in((-48,-52,20),(18,-84,24),(62,-40,16),(-10,-26,13)): ell(c,a,b,r,r*.8); fs(c,scuro(k,.28),5)
    if viso:
        for q in(-1,1): ell(c,q*28,-76,17,19); fs(c,'#ffffff',6); ell(c,q*28+4*math.sin(t*3),-74,8,9); fs(c,INK,0)
    c.restore()
def strada_campagna(c,t,v=0,notte=0):
    grad(c,0,1240,('#1c2a55','#3f4f86') if notte else ('#8fd0ee','#f3efd2'))
    if notte:
        r=random.Random(3); [(ell(c,r.uniform(20,1060),r.uniform(420,900),4,4),col(c,'#ffffff',.5+.5*math.sin(t*3+j)),c.fill()) for j in range(30)]; ell(c,860,560,64,64); fs(c,'#ffe9a8',9)
    else: nuv(c,220-v*.1%1300,620,1.,.9); nuv(c,860-v*.06%1300,760,.8,.9)
    K=('#33506a','#2b4458') if notte else ('#a9c98f','#86b56f')
    c.move_to(-20,1100); c.curve_to(220,960,420,1080,620,1010); c.curve_to(820,950,960,1060,1100,1000); c.line_to(1100,1400); c.line_to(-20,1400); c.close_path(); f_(c,K[0],8)
    for j in range(4):
        x=(j*330-v*.4)%1320-120; linea(c,[(x,1200),(x,1120)],14,'#7a5a3a',b=10); poly(c,[(x-34,1130),(x-46,1000,x-10,880,x,860),(x+10,880,x+46,1000,x+34,1130)]); forma(c,'#274a4a' if notte else '#4f8a5a',9,12)
    c.rectangle(-20,1200,1120,760); f_(c,K[1],9); c.rectangle(-20,1430,1120,250); f_(c,'#5a5a78' if notte else '#dcc08a',9)
    r=random.Random(9)
    for j in range(16): x=(r.uniform(0,1300)-v)%1300-110; ell(c,x,r.uniform(1460,1650),12,7); col(c,'#8a7a66' if notte else '#b99a66'); c.fill()
def lettera(c,x,y,rot,s=1.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.rectangle(-52,-34,104,68); fs(c,'#ffffff',7); poly(c,[(-52,-34),(0,8),(52,-34)],0); st(c,6); ell(c,34,18,9,9); fs(c,'#d8323c',0); c.restore()
def sacca(c,x,y,s,piena=0):
    c.save(); c.translate(x,y); c.scale(s,s); linea(c,[(-70,-270),(60,-20)],16,'#7a4a2f',b=10); rr(c,24,-60,130,120,18); f_(c,'#9a6238',9); rr(c,24,-60,130,52,16); f_(c,'#b5763f',8); ell(c,89,-10,9,9); fs(c,'#f4c542',5)
    if piena: [sasso(c,52+j*34,-54,.24,rot=j*.4,k=SK_[j]) for j in range(3)]
    c.restore()
def postino(c,x,y,s,t,rot=0,P=PC,borsa=1,piena=0,**k):
    P_(c,x,y,s,P,t,rot,**k)
    if borsa: c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); sacca(c,20,-200,.86,piena); c.restore()
def saccone(c,x,y,s,t):
    """sacco chiuso da una corda, pieno di sassi; (x,y) = il collo, dove sta la mano"""
    c.save(); c.translate(x,y); c.rotate(.34+.05*math.sin(t*8)); c.scale(s,s); poly(c,[(-34,14),(-60,60,-170,120,-176,240),(-186,360,-90,400,0,398),(100,400,186,350,174,236),(166,120,60,60,34,14)]); forma(c,'#c9975a',12,40)
    for a,b,r in((-90,270,46),(20,320,52),(96,230,44),(-20,190,40)): c.new_path(); c.arc(a,b,r,PI*1.1,PI*1.9); st(c,7,'#8f6434')
    for q in(-20,0,20): c.move_to(q*.6,26); c.curve_to(q*1.2,70,q*2.4,100,q*3.4,136); st(c,6,'#8f6434')
    poly(c,[(-30,6),(-64,-50),(-20,-34),(0,-62),(22,-34),(62,-48),(30,6)]); forma(c,'#c9975a',10,10); rr(c,-40,0,80,22,10); fs(c,'#f6efe0',8); c.restore()
def carriola(c,x,y,s,t,n=6,gira=0):
    """(x,y) = terra sotto la ruota; manici a sinistra"""
    c.save(); c.translate(x,y); c.scale(s,s); linea(c,[(-300,-190),(-20,-60)],20,'#9a6238'); linea(c,[(-170,-120),(-180,0)],18,'#9a6238'); r=random.Random(4)
    for j in range(n): a=j%5; b=j//5; sasso(c,-150+a*62+b*26,-172-b*66,.52,rot=r.uniform(-.3,.3),k=SK_[j%5])
    poly(c,[(-210,-210),(110,-210),(60,-90),(-150,-90)]); forma(c,'#b5763f',11,24); c.move_to(-186,-150); c.line_to(84,-150); st(c,6,'#8a5a33')
    ell(c,20,-52,52,52); fs(c,'#8a5a33',11); [ (c.move_to(20,-52),c.line_to(20+44*math.cos(gira+a*PI/2),-52+44*math.sin(gira+a*PI/2)),st(c,8)) for a in range(4)]; ell(c,20,-52,11,11); fs(c,'#f4c542',6); c.restore()
def _ciott(c,x0,y0,x1,y1,seme=1,n=70,a=.55):
    r=random.Random(seme)
    for _ in range(n): ell(c,r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(9,17),r.uniform(7,13)); col(c,r.choice(SK_[1:4]),a); c.fill_preserve(); st(c,2.5,'#8d7450')
def gigante(c,x,y,s,k,el):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-46,0),(-40,-200,-58,-330,-40,-380),(40,-380),(58,-330,40,-200,46,0)]); forma(c,k,10,20); ell(c,0,-420,42,50); forma(c,k,10,16)
    for q in(-1,1): ell(c,q*16,-426,10,11); fs(c,'#ffffff',5); ell(c,q*16,-425,5,6); fs(c,INK,0)
    c.move_to(-12,-396); c.line_to(12,-396); st(c,5); linea(c,[(-40,-330),(-64,-210),(-16,-190)],18,k,b=10); linea(c,[(40,-330),(64,-210),(16,-190)],18,k,b=10)
    if el==0: [ (ell(c,-36+j*18,-462-6*(j in(1,2,3)),11,9),fs(c,'#7fae5a',5)) for j in range(5)]
    if el==1: poly(c,[(-48,-446),(-40,-500,40,-500,48,-446)]); fs(c,'#a98f6c',8); [ (poly(c,[(q*36,-476),(q*80,-500),(q*64,-540)]),fs(c,'#f6efe0',7)) for q in(-1,1)]
    if el==2: poly(c,[(-34,-392),(-30,-330,30,-330,34,-392)]); fs(c,'#f6efe0',7)
    c.restore()
def torretta(c,x,y,w,h,k,piani=3):
    """torre a bitorzoli: cerchi sovrapposti che si stringono"""
    for j in range(piani):
        u=j/piani; ww=w*(1-.55*u); yy=y-h*u; hh=h/piani+14; poly(c,[(x-ww/2,yy),(x-ww*.46,yy-hh),(x+ww*.46,yy-hh),(x+ww/2,yy)]); forma(c,k,9,16)
        n=max(3,int(ww/34)); [ (ell(c,x-ww/2+ww*(i+.5)/n,yy-hh+6,ww/n*.56,15),fs(c,scuro(k,.12) if (i+j)%2 else k,6)) for i in range(n)]
        rr(c,x-ww*.13,yy-hh*.72,ww*.26,hh*.42,ww*.12); fs(c,'#5a4636',6)
    ell(c,x,y-h-20,w*.2,w*.24); fs(c,k,8); linea(c,[(x,y-h-20-w*.22),(x,y-h-56-w*.22)],8,'#f6efe0',b=9)
def palazzo(c,x,y,s,t,p=1.,giganti=1,best=1):
    """palazzo nostro, ispirato a quello vero ma semplificato: 1000 di larghezza, circa 760 di altezza; p = quanto è costruito dal basso"""
    if p<=0: return
    c.save(); c.translate(x,y); c.scale(s,s); H=920
    if p<1: c.move_to(-560,40); c.line_to(560,40); yy=40-H*p; [c.line_to(560-i*80,yy+22*math.sin(i*2.3)) for i in range(15)]; c.close_path(); c.clip()
    torretta(c,-130,-300,190,400,'#d8bf90',4); torretta(c,150,-300,170,330,'#cdb48a',4); torretta(c,-330,-290,130,210,'#c7a77a',3); torretta(c,400,-290,150,300,'#dcc9a2',3); torretta(c,20,-300,120,250,'#c7a77a',3)
    c.rectangle(-500,-310,1000,310); forma(c,'#d3ba8b',12,40); _ciott(c,-480,-290,480,-14,2,120)
    for j in range(13): ell(c,-480+j*80,-312,44,26); fs(c,SK_[j%5],8)
    for xx,w,h in((-90,110,190),(70,130,230),(250,120,200),(415,100,160)):
        poly(c,[(xx-w/2,0),(xx-w/2,-h*.6),(xx-w/2,-h*1.12,xx+w/2,-h*1.12,xx+w/2,-h*.6),(xx+w/2,0)]); fs(c,'#4a3a34',9); poly(c,[(xx-w*.34,-h*.62),(xx-w*.2,-h*.5),(xx-w*.1,-h*.8)]); fs(c,'#a98f6c',5)
    if giganti: [gigante(c,-420+j*104,0,.86,SK_[(0,2,4)[j]],j) for j in range(3)]
    if best:
        elef(c,160,-300,1.1,'#bfae8c'); ell(c,-22,-352,28,22); fs(c,'#f6efe0',7); poly(c,[(-46,-358),(-70,-350),(-46,-342)]); fs(c,'#f2a02e',5); ell(c,-34,-357,3,4); fs(c,INK,0)
        for j in range(5): c.move_to(330,-250); c.curve_to(330+(j-2)*30,-220,330+(j-2)*44,-200+10*math.sin(t*3+j),330+(j-2)*36,-166); st(c,18); c.move_to(330,-250); c.curve_to(330+(j-2)*30,-220,330+(j-2)*44,-200+10*math.sin(t*3+j),330+(j-2)*36,-166); st(c,9,'#c98f7a')
        ell(c,330,-262,36,34); fs(c,'#c98f7a',8); [ (ell(c,330+q*12,-264,8,9),fs(c,'#ffffff',4),ell(c,330+q*12,-263,4,5),fs(c,INK,0)) for q in(-1,1)]
    c.restore()
def orto(c,t,notte=0,y=1330):
    grad(c,0,y,('#16224a','#3a4a80') if notte else ('#8fd0ee','#f6efd0'))
    if notte:
        r=random.Random(5); [(ell(c,r.uniform(20,1060),r.uniform(420,1000),4,4),col(c,'#ffffff',.5+.5*math.sin(t*3+j)),c.fill()) for j in range(34)]; ell(c,200,560,62,62); fs(c,'#ffe9a8',9)
    else: nuv(c,200+t*6,560,1.,.9); nuv(c,880-t*5,660,.8,.9)
    c.rectangle(-20,y,1120,640); f_(c,'#3d5a52' if notte else '#8fb96f',9)
def cavoli(c,y,n=6,x0=90,d=180):
    for j in range(n): x=x0+j*d; [ (ell(c,x+a*26,y-14-(a==0)*12,30,26),fs(c,'#6fae5e' if a else '#9fd07a',7)) for a in(-1,1,0)]
def lampada(c,x,y,s,t):
    for r_,a in((230,.10),(150,.16),(90,.25)): ell(c,x,y-50*s,r_*s*(1+.03*math.sin(t*9)),r_*s); col(c,'#ffd97a',a); c.fill()
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-34,-96,68,96,12); fs(c,'#ffe08a',9); poly(c,[(-44,-96),(0,-134),(44,-96)]); fs(c,'#5a4650',8); rr(c,-42,-12,84,20,6); fs(c,'#5a4650',7); c.restore()
def tomba(c,x,y,s,p=1.,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if p<1: c.rectangle(-360,20-760*p,720,800); c.clip()
    torretta(c,-150,-300,120,190,'#dcc9a2',3); torretta(c,150,-300,120,190,'#cdb48a',3); torretta(c,0,-320,150,260,'#d8bf90',3); rr(c,-240,-320,480,320,20); forma(c,'#d3ba8b',12,30); _ciott(c,-226,-300,226,-14,7,60)
    poly(c,[(-80,0),(-80,-150),(-80,-250,80,-250,80,-150),(80,0)]); fs(c,'#4a3a34',10)
    for j in range(7): ell(c,-216+j*72,-322,38,22); fs(c,SK_[j%5],8)
    c.restore()
# ------------------------------------------------- vigile
VG=dict(cap='corti',capk='#3b2a20',baffi='folti',bafk='#3b2a20',vest='cappotto',vk='#f4f1e8',v2='#2b3146',cravatta='#2b3146',bott='#2b3146',pk='#2b3146',w=96,naso='g',scarpe='#1d1a2b',guanti=('#ffffff','#ffffff'),fase=.4)
def casco(c,w=84,k='#ffffff'):
    """casco bianco alto da vigile, origine = centro del viso"""
    poly(c,[(-w-6,-44),(-w-8,-190,-40,-216,0,-216),(40,-216,w+8,-190,w+6,-44)]); forma(c,k,10,20); poly(c,[(-w-44,-34),(-w-10,-66,w+10,-66,w+44,-34),(w+10,-22,-w-10,-22,-w-44,-34)]); fs(c,k,9); rr(c,-w-2,-84,2*w+4,20,8); fs(c,'#2b3146',6); ell(c,0,-124,20,23); fs(c,'#f4c542',7)
def vig(c,x,y,s,t,rot=0,**k):
    P_(c,x,y,s,VG,t,rot,**k); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.translate(0,-170-235-40-98*.72+1.6*math.sin(t*2.1+.4)); casco(c); c.restore()
def vig_testa(c,x,y,s,t,**k):
    c.save(); c.translate(x,y); c.scale(s,s); omini.testa(c,VG,t,**k); casco(c); c.restore()
def mano_g(c,x0,y0,x1,y1,sp=52):
    linea(c,[(x0,y0),(x1,y1)],sp,'#f4f1e8'); a=math.atan2(y1-y0,x1-x0)
    for d in(-.7,-.25,.2,.65): c.move_to(x1,y1); c.line_to(x1+math.cos(a+d)*56,y1+math.sin(a+d)*56); st(c,34)
    for d in(-.7,-.25,.2,.65): c.move_to(x1,y1); c.line_to(x1+math.cos(a+d)*56,y1+math.sin(a+d)*56); st(c,20,'#ffffff')
    ell(c,x1,y1,34,34); fs(c,'#ffffff',8); ell(c,x1+math.cos(a)*14,y1+math.sin(a)*14,24,24); fs(c,'#ffffff',0)
def pedana(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-190,-110),(190,-110),(210,0),(-210,0)]); forma(c,'#ffffff',11,26)
    c.save(); poly(c,[(-190,-110),(190,-110),(210,0),(-210,0)]); c.clip(); [ (poly(c,[(-250+j*110,0),(-200+j*110,-110),(-146+j*110,-110),(-196+j*110,0)]),fs(c,'#d8323c',0)) for j in range(5)]; c.restore(); poly(c,[(-190,-110),(190,-110),(210,0),(-210,0)]); st(c,11); ell(c,0,-110,190,30); fs(c,'#e9e4dc',10); c.restore()
PK=(('#d8323c','#ffffff'),('#2f9e6f','#ffd23c'),('#2f6fc0','#ffffff'),('#f2b632','#d8323c'),('#8a5bd1','#ffd23c'),('#e9dcc3','#d8323c'))
def pacco(c,x,y,w,h,j=0,rot=0):
    """(x,y) = centro della base"""
    k,n=PK[j%6]; c.save(); c.translate(x,y); c.rotate(rot); c.rectangle(-w/2,-h,w,h); forma(c,k,10,20); c.rectangle(-w*.09,-h,w*.18,h); fs(c,n,6); c.rectangle(-w/2,-h*.6,w,h*.17); fs(c,n,6); c.rectangle(-w/2,-h,w,h); st(c,10)
    for q in(-1,1): poly(c,[(0,-h),(q*50,-h-50,q*70,-h-10,0,-h)]); fs(c,n,7)
    c.restore()
def panettone(c,x,y,s,fetta=0):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-92,-90),(-120,-200,120,-200,92,-90)]); forma(c,'#b5763f',10,18); poly(c,[(-96,-96),(96,-96),(84,0),(-84,0)]); forma(c,'#e7c98a',10,16); [ (c.move_to(-70+j*28,-88),c.line_to(-62+j*25,-8),st(c,5,'#b99a5a')) for j in range(6)]; [ (ell(c,a,b,9,7),fs(c,'#6b2a3a',4)) for a,b in((-40,-130),(10,-150),(50,-122))]; c.restore()
def fiasco(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-18,-250),(18,-250),(18,-170),(70,-140,74,-10,50,0),(-50,0),(-74,-10,-70,-140,-18,-170),(-18,-250)]); forma(c,'#3f7a4a',10,14); poly(c,[(-62,-84),(62,-84),(66,-10,50,0,48,0),(-50,0),(-66,-10,-62,-84,-62,-84)]); fs(c,'#e0b95a',9); [ (c.move_to(-50,-66+j*22),c.line_to(50,-66+j*22),st(c,5,'#b58a34')) for j in range(3)]; rr(c,-14,-276,28,34,6); fs(c,'#c98a4a',7); c.restore()
def torrone(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-110,-54,220,54,8); forma(c,'#fff6df',10,12); rr(c,-56,-54,112,54,0.1); fs(c,'#d8323c',7); txt(c,'TORRONE',0,-18,22,'#ffffff'); c.restore()
def tele(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); [linea(c,[(q*80,0),(q*110,60)],14,'#5a3b26') for q in(-1,1)]; linea(c,[(-10,-250),(-90,-350)],8,'#aab2c0',b=8); linea(c,[(10,-250),(80,-360)],8,'#aab2c0',b=8); rr(c,-170,-250,340,256,28); forma(c,'#9a6238',12,30); rr(c,-144,-224,220,200,36); fs(c,'#bfd6dc',10); c.save(); rr(c,-144,-224,220,200,36); c.clip(); [ (c.move_to(-144,-220+((j*26+t*60)%210)),c.line_to(80,-220+((j*26+t*60)%210)),st(c,5,'#9fbcc4')) for j in range(8)]; c.restore(); [ (ell(c,122,-190+j*56,20,20),fs(c,'#f4c542',7)) for j in range(2)]; c.restore()
def scooter(c,x,y,s,t,k='#7fc4b0'):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-150,140): ell(c,q,-44,46,46); fs(c,'#2b2f3c',9); ell(c,q,-44,18,18); fs(c,'#e9e4dc',6)
    poly(c,[(-220,-70),(-230,-170,-120,-190,-40,-170),(-30,-90),(60,-80),(100,-240),(132,-240),(150,-110),(110,-50,40,-40,-60,-44),(-220,-44,-220,-50,-220,-70)]); forma(c,k,11,24); rr(c,-190,-214,150,38,18); fs(c,'#8a4b2a',9); linea(c,[(116,-240),(100,-310)],14,'#c9cfda'); linea(c,[(70,-316),(136,-300)],14,'#2b2f3c',b=8); ell(c,150,-262,24,24); fs(c,'#ffe08a',8); c.restore()
def materasso(c,x,y,s,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-170,-150),(250,-150),(210,-54),(-210,-54)]); fs(c,'#ffffff',11); [ (poly(c,[(-150+j*70,-146),(-118+j*70,-146),(-156+j*70,-58),(-188+j*70,-58)]),fs(c,'#8fb4dc',0)) for j in range(6)]; [ (ell(c,-120+j*84+(20 if a else 0),-122+(1-a)*42,7,5),fs(c,'#2f5f98',0)) for j in range(4) for a in(0,1)]; poly(c,[(-170,-150),(250,-150),(210,-54),(-210,-54)]); st(c,11); rr(c,-212,-56,424,56,14); forma(c,'#e6edf5',11,14); c.move_to(-200,-28); c.line_to(200,-28); st(c,5,'#8fb4dc'); c.restore()
def lavatrice(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-120,-290,240,290,18); forma(c,'#ffffff',11,26); c.move_to(-120,-230); c.line_to(120,-230); st(c,7); ell(c,-76,-260,14,14); fs(c,'#d8323c',5); ell(c,0,-116,78,78); fs(c,'#c9cfda',9); ell(c,0,-116,56,56); fs(c,'#8fd0e8',7); c.save(); ell(c,0,-116,52,52); c.clip(); c.translate(0,-116); c.rotate(t*3); rr(c,-40,-4,80,40,12); col(c,'#f2a02e'); c.fill(); c.restore(); c.restore()
def auto(c,x,y,s,k,t=0,spec=1,su=None,gira=0):
    """utilitaria tonda anni Cinquanta, guarda a destra; (x,y) = terra, centro"""
    c.save(); c.translate(x,y); c.scale(s*spec,s)
    if su: su(c)
    poly(c,[(-130,-150),(-110,-260,-60,-290,20,-290),(90,-290,120,-230,150,-150)]); forma(c,k,11,20); poly(c,[(-104,-156),(-90,-240,-60,-262,-6,-262),(-6,-156)]); fs(c,'#cfe9f2',8); poly(c,[(14,-262),(74,-262,92,-220,116,-156),(14,-156)]); fs(c,'#cfe9f2',8)
    poly(c,[(-240,-50),(-250,-140,-190,-170,-130,-164),(150,-164),(230,-160,256,-120,250,-50)]); forma(c,k,11,26); c.move_to(4,-150); c.line_to(4,-56); st(c,6); rr(c,-40,-124,34,10,5); fs(c,'#e9e4dc',5); ell(c,232,-112,20,22); fs(c,'#ffe08a',7); rr(c,-262,-66,524,22,10); fs(c,'#dfe3ea',7)
    for q in(-150,150): ell(c,q,-40,46,46); fs(c,'#2b2f3c',10); ell(c,q,-40,20,20); fs(c,'#e9e4dc',6); c.move_to(q,-40); c.line_to(q+16*math.cos(gira),-40+16*math.sin(gira)); st(c,5)
    c.restore()
def furgone(c,x,y,s,t,pieno=1,gira=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if pieno: [pacco(c,-230+j*88,-330+(8 if j%2 else 0),80,80+(j%3)*26,j,.05*(-1)**j) for j in range(5)]
    c.rectangle(-300,-336,440,270); forma(c,'#3f6f8f',12,30); c.rectangle(-300,-336,440,60); fs(c,'#ffffff',9); txt(c,'VIGILI URBANI',-60,-292,44,INK); poly(c,[(140,-290),(230,-290),(260,-280,284,-180,310,-170),(330,-160,330,-90,326,-66),(140,-66)]); forma(c,'#3f6f8f',12,20); poly(c,[(164,-268),(226,-268),(250,-180),(164,-180)]); fs(c,'#cfe9f2',8); ell(c,316,-120,16,20); fs(c,'#ffe08a',7)
    for q in(-190,220): ell(c,q,-54,54,54); fs(c,'#2b2f3c',11); ell(c,q,-54,22,22); fs(c,'#e9e4dc',6); c.move_to(q,-54); c.line_to(q+18*math.cos(gira),-54+18*math.sin(gira)); st(c,5)
    c.restore()
def semaforo(c,x,y,s,t,acc=0,viso=0):
    """(x,y) = terra"""
    c.save(); c.translate(x,y); c.scale(s,s); linea(c,[(0,0),(0,-460)],30,'#5a6072'); rr(c,-50,-26,100,30,10); fs(c,'#5a6072',9); rr(c,-96,-900,192,470,40); forma(c,'#2f6b4f',13,30)
    for j,k in enumerate(('#ff4a3f','#ffc83c','#4fe08a')): ell(c,0,-816+j*150,58,58); fs(c,k if j==acc else mix_(k),10)
    if viso:
        yy=-816+acc*150
        for q in(-1,1): ell(c,q*22,yy-8,10,12); fs(c,INK,0)
        c.move_to(-16,yy+24); c.line_to(16,yy+24); st(c,7)
    c.restore()
def mix_(k): return scuro(k,.72)
def incrocio(c,t,y=1180):
    grad(c,0,y,('#9fc8de','#f4e6cf')); r=random.Random(12); K=('#e0a878','#d98f6a','#e8c890','#c98a72','#dcb48a')
    for j in range(5): x=-40+j*236; h=430+(j*97)%190; c.rectangle(x,y-h,226,h); fs(c,K[j],10); c.rectangle(x-10,y-h-24,246,32); fs(c,scuro(K[j],.25),9); [ (rr(c,x+30+a*96,y-h+50+b*130,62,86,6),fs(c,'#cfe0e6',7),c.rectangle(x+18+a*96,y-h+50+b*130,12,86),fs(c,'#5f8a6a',5),c.rectangle(x+92+a*96,y-h+50+b*130,12,86),fs(c,'#5f8a6a',5)) for a in range(2) for b in range(4) if 150+b*130<h]
    c.rectangle(-20,y,1120,1940-y); f_(c,'#8b909c',9)
    for j in range(6): poly(c,[(60+j*180,y+34),(130+j*180,y+34),(110+j*196-30,y+110),(20+j*196-30,y+110)]); fs(c,'#ffffff',0); col(c,'#ffffff',.9)
def mucchio(c,x,y,n,t,t0=-9,dt=.05,seme=3,larg=9,s=1.):
    """piramide di pacchi; spuntano uno dopo l'altro"""
    r=random.Random(seme); i=0; yy=y; fila=larg
    while i<n and fila>0:
        w=116*s
        for j in range(fila):
            if i>=n: break
            a=r.uniform(94,128)*s; h=r.uniform(80,120)*s; xx=x+(j-(fila-1)/2)*w+r.uniform(-8,8); rt=r.uniform(-.07,.07); k=r.randrange(6); p=pp(t,t0+i*dt,.22) if t0>-5 else 1
            if p>.01: c.save(); c.translate(xx,yy); c.scale(p,p); pacco(c,0,0,a,h,k,rt); c.restore()
            i+=1
        yy-=84*s; fila-=2 if fila>5 else 1
def fiocchi(c,t,n=40):
    r=random.Random(8)
    for j in range(n): x=(r.uniform(0,1080)+40*math.sin(t+j))%1080; y=(r.uniform(0,1900)+t*r.uniform(90,170))%1900; ell(c,x,y,7,7); col(c,'#ffffff',.9); c.fill()
def beep(c,x,y,t,T='PÈÈÈ!',s=74,rot=-.1,f=0):
    c.save(); c.translate(x,y); c.rotate(rot); z=1+.08*math.sin(t*16+f); c.scale(z,z); txt(c,T,0,0,s,Yl,st=INK,sw=s*.26); c.restore()
