from befana_svg import P,S,N,L,ROSSO
import cairosvg,random,math
def esci(nome,w,h,b,sc=1.0):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{b}</svg>'; cairosvg.svg2png(bytestring=s.encode(),write_to=f't/{nome}.png',scale=sc)
NEVE='#f3f5fa'
def neve_tetto(x,y,w,s=1):
    d=f'M{x} {y} '; k=x
    d+=f'L{x} {y-16*s} Q{x+w*.25} {y-34*s} {x+w*.5} {y-26*s} Q{x+w*.8} {y-38*s} {x+w} {y-16*s} L{x+w} {y} '
    n=max(3,int(w/46)); st=w/n
    for i in range(n): d+=f'q{-st*.25} {random.choice((16,26,34))*s} {-st*.5} {6*s} q{-st*.25} {-10*s} {-st*.5} {-6*s} '
    return P(d+'Z',NEVE,5)
def casa(x,w,h,H,col,om,seme,luci):
    random.seed(seme); y=H-h; b='';m=''
    b+=P(f'M{x} {H} L{x} {y} L{x+w} {y} L{x+w} {H} Z',col,6)+S(f'M{x} {H} L{x} {y} L{x+w*.24} {y} L{x+w*.24} {H} Z',om,.5)
    b+=P(f'M{x-14} {y+4} L{x+w*.5} {y-52} L{x+w+14} {y+4} Z','#8a4a35',6)
    if random.random()<.6: b+=P(f'M{x+w*.68} {y-14} L{x+w*.68} {y-84} L{x+w*.68+30} {y-84} L{x+w*.68+30} {y-4} Z','#7a5a4a',5)+P(f'M{x+w*.68-6} {y-84} q20 -22 42 0 Z',NEVE,5)
    b+=P(f'M{x-18} {y+6} L{x-14} {y-10} L{x+w*.5} {y-70} L{x+w+14} {y-10} L{x+w+18} {y+6} q-10 14 -22 4 q-14 18 -30 -4 L{x+w*.5} {y-38} L{x+40} {y+4} q-16 22 -30 4 q-14 14 -28 -2 Z',NEVE,5)
    nc=2 if w<230 else 3; passo=w/nc; r=0
    yy=y+52
    while yy<H-120:
        for c in range(nc):
            cx=x+passo*(c+.5); lit=random.random()<luci
            b+=P(f'M{cx-26} {yy} L{cx+26} {yy} L{cx+26} {yy+74} L{cx-26} {yy+74} Z','#ffd27a' if lit else '#2c3a55',5)
            b+=N(f'M{cx} {yy} L{cx} {yy+74} M{cx-26} {yy+34} L{cx+26} {yy+34}',4)
            if lit: m+=f'<rect x="{cx-24}" y="{yy+2}" width="48" height="70" fill="#ffd27a"/>'
            for s in(-1,1): b+=P(f'M{cx+s*28} {yy-3} L{cx+s*50} {yy-3} L{cx+s*50} {yy+77} L{cx+s*28} {yy+77} Z','#3f6e5a',4)+''.join(N(f'M{cx+s*31} {yy+q} L{cx+s*47} {yy+q}',2,'#264638') for q in range(8,74,11))
            b+=P(f'M{cx-32} {yy+76} q32 -14 64 0 l0 10 l-64 0 Z',NEVE,3)
        yy+=126
    return b,m
def fila(nome,cfg,H,luci,sc=1):
    b=m='';x=30
    for k,(w,h,c,o) in enumerate(cfg):
        B,M=casa(x,w,h,H,c,o,k*7+len(cfg),luci); b+=B;m+=M;x+=w-4
    W=x+30; esci(nome,W,H,b,sc); esci(nome+'_l',W,H,f'<rect width="{W}" height="{H}" fill="#000"/>'+m,sc); print(nome,W,H)
C=[('#d98a5f','#8c4a30'),('#e3b566','#96702e'),('#c96f64','#7c3633'),('#dcc6a0','#8f7a55'),('#8fb0a2','#4d6f63'),('#e0a07c','#96583a'),('#b9826f','#6d4234')]
random.seed(11)
fila('case1',[(random.choice((190,230,260,210)),random.choice((420,500,560,470,620)),*C[k%7]) for k in range(11)],760,.42,1.2)
fila('case2',[(random.choice((170,200,220)),random.choice((360,440,520)),*C[(k*3+2)%7]) for k in range(13)],700,.3,.9)
# campanile
b=P('M60 1000 L60 300 L240 300 L240 1000 Z','#d8b98c',7)+S('M60 1000 L60 300 L110 300 L110 1000 Z','#7c6238',.5)+P('M44 300 L256 300 L256 270 L44 270 Z','#c79f6c',6)+P('M70 270 L70 150 L230 150 L230 270 Z','#d8b98c',7)+P('M112 270 L112 200 Q150 160 188 200 L188 270 Z','#24304a',6)+P('M126 250 Q128 206 150 204 Q172 206 174 250 Z','#c79a2e',5)+P('M52 150 L150 20 L248 150 Z','#8a4a35',7)+P('M46 156 L150 10 L254 156 q-14 12 -26 -2 L150 60 L74 152 q-14 16 -28 4 Z',NEVE,5)+P('M60 560 L240 560 L240 580 L60 580 Z','#c79f6c',5)
b+=f'<circle cx="150" cy="420" r="52" fill="#f6efdc" stroke="{L}" stroke-width="7"/>'+N('M150 420 L150 384 M150 420 L172 400',7)
esci('campanile',300,1000,b,1.2)
# facciata con porta (900x700 per 6x4.67 unità -> 150 px/unità)*2
W,H=1800,1400
D=(760,1100,700)  # x0,x1,ytop della porta
muro=f'M0 {H} L0 170 L{W} 170 L{W} {H} L{D[1]} {H} L{D[1]} {D[2]+60} Q{(D[0]+D[1])/2} {D[2]-50} {D[0]} {D[2]+60} L{D[0]} {H} Z'
b=P(muro,'#d98a5f',8)
random.seed(5)
for k in range(70):
    x,y=random.randint(20,W-120),random.randint(200,H-40)
    if D[0]-130<x<D[1]+40 and y>D[2]-90: continue
    b+=f'<rect x="{x}" y="{y}" width="{random.randint(40,90)}" height="{random.randint(18,30)}" rx="5" fill="{random.choice(("#c87850","#e59c72","#cf8158"))}" opacity=".55"/>'
arco=f'M{D[0]-62} {H} L{D[0]-62} {D[2]+40} Q{(D[0]+D[1])/2} {D[2]-140} {D[1]+62} {D[2]+40} L{D[1]+62} {H} L{D[1]} {H} L{D[1]} {D[2]+60} Q{(D[0]+D[1])/2} {D[2]-50} {D[0]} {D[2]+60} L{D[0]} {H} Z'
b+=P(arco,'#cdbfa8',7)
for y in range(D[2]+150,H,110): b+=N(f'M{D[0]-62} {y} L{D[0]} {y}',5)+N(f'M{D[1]} {y} L{D[1]+62} {y}',5)
b+=N(f'M{(D[0]+D[1])/2-30} {D[2]-94} L{(D[0]+D[1])/2-20} {D[2]-2} M{(D[0]+D[1])/2+30} {D[2]-94} L{(D[0]+D[1])/2+20} {D[2]-2}',5)
m=''
for x in(330,1500):
    b+=P(f'M{x-110} 620 L{x+110} 620 L{x+110} 940 L{x-110} 940 Z','#ffd27a',8)+N(f'M{x} 620 L{x} 940 M{x-110} 760 L{x+110} 760',8)
    b+=P(f'M{x-110} 620 C{x-80} 720 {x-90} 800 {x-110} 860 Z','#c0453f',5)+P(f'M{x+110} 620 C{x+80} 720 {x+90} 800 {x+110} 860 Z','#c0453f',5)
    m+=f'<rect x="{x-106}" y="624" width="212" height="312" fill="#ffc766"/><rect x="{x-5}" y="620" width="10" height="320" fill="#000"/><rect x="{x-110}" y="755" width="220" height="10" fill="#000"/>'
    for s in(-1,1):
        b+=P(f'M{x+s*116} 610 L{x+s*226} 610 L{x+s*226} 950 L{x+s*116} 950 Z','#2f6a62',7)+''.join(N(f'M{x+s*130} {q} L{x+s*212} {q}',4,'#1c423d') for q in range(640,940,26))
    b+=P(f'M{x-130} 946 q60 -40 130 -20 q70 -24 130 20 l0 26 q-14 22 -30 0 q-20 26 -40 2 L{x-90} 972 q-20 24 -40 0 Z',NEVE,6)
# insegna numero civico
b+=P('M1180 740 L1250 740 L1250 800 L1180 800 Z','#f6efdc',5)+f'<text x="1215" y="786" font-family="DejaVu Serif" font-weight="bold" font-size="42" text-anchor="middle" fill="#26467a">6</text>'
esci('facciata',W,H,b,1.4); esci('facciata_l',W,H,f'<rect width="{W}" height="{H}" fill="#000"/>'+m,1.4)
random.seed(8); d='M0 190 '
d+=f'L0 90 Q200 20 460 60 Q700 10 960 52 Q1260 6 1500 58 Q1700 30 1800 84 L1800 190 '
x=1800
while x>40:
    s=random.randint(34,70); y=random.randint(20,90); d+=f'q{-s*.2} {y} {-s*.5} {y*.25} q{-s*.2} {-y*.3} {-s*.5} {-y*.25} '; x-=s
esci('neve_tetto',1800,320,P(d+'Z',NEVE,7),1.2)
b=P('M10 1000 L10 90 Q250 -70 490 90 L490 1000 Z','#2f6a62',9)
for x in(130,250,370): b+=N(f'M{x} 40 L{x} 1000',5,'#1c423d')
b+=P('M60 860 L440 860 L440 960 L60 960 Z','#285a53',5)+P('M150 240 L350 240 L350 430 L150 430 Z','#ffd27a',7)+N('M250 240 L250 430 M150 335 L350 335',7)+f'<circle cx="430" cy="560" r="22" fill="#d8a93a" stroke="{L}" stroke-width="6"/>'
esci('porta',500,1000,b,1.2)
# interno caldo
b='<rect width="1200" height="1000" fill="#c9713e"/>'+''.join(f'<rect x="{x}" width="26" height="1000" fill="#b9622f"/>' for x in range(0,1200,80))+P('M720 330 L1010 330 L1010 540 L720 540 Z','#caa54a',8)+P('M748 356 L984 356 L984 514 L748 514 Z','#7fa9b5',5)+P('M748 470 L820 400 L870 450 L930 390 L984 450 L984 514 L748 514 Z','#4d7a56',4)+P('M120 1000 L120 560 L420 560 L420 1000 Z','#7a4b2a',8)+P('M100 560 L440 560 L440 530 L100 530 Z','#8d5a34',7)
for x,c in((160,'#c0392b'),(230,'#2f7f79'),(300,'#e0a526')): b+=P(f'M{x} 540 L{x} 620 Q{x} 660 {x+34} 660 Q{x+66} 664 {x+62} 636 Q{x+56} 620 {x+40} 616 L{x+40} 540 Z',c,5)+P(f'M{x-4} 536 L{x+44} 536 L{x+44} 556 L{x-4} 556 Z',NEVE,4)
esci('interno',1200,1000,b,1.0)
# pasticceria vuota
b=P('M20 1100 L20 40 L1180 40 L1180 1100 Z','#8fb0a2',9)+P('M90 60 L1110 60 L1110 190 L90 190 Z','#6b2430',8)+'<text x="600" y="158" font-family="DejaVu Serif" font-weight="bold" font-size="92" text-anchor="middle" fill="#f3d58a" letter-spacing="6">PASTICCERIA</text>'
b+=P('M110 330 L800 330 L800 900 L110 900 Z','#ffe0a0',9)
for y in(500,680): b+=P(f'M130 {y} L780 {y} L780 {y+22} L130 {y+22} Z','#8a5a30',6)
def piatto(x,y): return P(f'M{x-70} {y} L{x+70} {y} L{x+50} {y+16} L{x-50} {y+16} Z','#f3efe6',5)+P(f'M{x-14} {y+14} L{x+14} {y+14} L{x+10} {y+40} L{x-10} {y+40} Z','#f3efe6',4)
for x,y in((240,460),(455,460),(670,460),(240,640),(455,640),(670,640)): b+=piatto(x,y)+''.join(f'<circle cx="{x+random.randint(-46,46)}" cy="{y-5}" r="{random.randint(3,6)}" fill="#a86a32"/>' for _ in range(6))
b+=piatto(455,846)+f'<g transform="translate(300 716) rotate(-4)">'+P('M-30 0 L340 0 L340 96 L-30 96 Z','#fff8e6',6)+'<text x="155" y="66" font-family="DejaVu Sans" font-weight="bold" font-size="42" text-anchor="middle" fill="#a3262b">DOLCI RUBATI</text></g>'
b+=P('M860 330 L1090 330 L1090 1100 L860 1100 Z','#4a2f22',9)+P('M890 370 L1060 370 L1060 760 L890 760 Z','#ffe0a0',7)+'<circle cx="1050" cy="830" r="16" fill="#d8a93a" stroke="#1f1612" stroke-width="6"/>'
d='M70 200 L1130 200 L1170 300 '; x=1170
cols=['#f3efe6','#b5383a']; aw=''
for i in range(10):
    x0=70+i*106; aw+=P(f'M{x0} 200 L{x0+106} 200 L{40+(i+1)*112} 312 Q{40+i*112+56} 356 {40+i*112} 312 Z',cols[i%2],6)
b+=aw+P('M10 60 Q10 6 120 20 Q300 -14 520 16 Q760 -16 960 18 Q1180 -2 1190 60 q-16 26 -40 0 q-24 34 -60 0 L100 60 q-20 26 -50 0 q-20 20 -40 0 Z',NEVE,6)
esci('pasticceria',1200,1100,b,1.4)
esci('pasticceria_l',1200,1100,'<rect width="1200" height="1100" fill="#000"/><rect x="116" y="336" width="678" height="558" fill="#ffca70"/><rect x="896" y="376" width="158" height="378" fill="#ffca70"/>',1.4)
# lampione
b=P('M112 1200 L112 250 L132 250 L132 1200 Z','#2b2f38',6)+P('M80 1200 Q122 1130 164 1200 Z','#2b2f38',6)+P('M70 120 L174 120 L154 250 L90 250 Z','#ffe6a6',7)+P('M56 122 L122 60 L188 122 Z','#2b2f38',6)+P('M52 124 Q60 70 122 44 Q186 70 192 124 q-20 14 -36 -4 q-30 16 -56 0 q-24 16 -48 4 Z',NEVE,5)
esci('lampione',244,1200,b,1.0); esci('lampione_l',244,1200,'<rect width="244" height="1200" fill="#000"/><path d="M76 126 L168 126 L150 246 L94 246 Z" fill="#ffd27a"/>',1.0)
# colline di neve, onde, nuvole, luna, stelle
def dosso(nome,seme,c,h=260,w=4800,bordo=7):
    random.seed(seme); d=f'M0 {h} L0 {h*.5:.0f} '; x=0
    while x<w:
        s=random.randint(240,460); d+=f'Q{x+s/2} {random.randint(8,int(h*.45))} {min(w,x+s)} {random.randint(int(h*.35),int(h*.6))} '; x+=s
    esci(nome,w,h,P(d+f'L{w} {h} Z',c,bordo),1)
dosso('dosso1',1,'#eef2fb'); dosso('dosso2',2,'#dfe6f5'); dosso('dosso3',9,'#f6f8fd')
def onde(nome,c,seme):
    random.seed(seme); d='M0 260 L0 60 '; x=0
    while x<2600: d+=f'q32 -50 65 0 '; x+=65
    esci(nome,2600,260,P(d+'L2600 260 Z',c,5)+''.join(N(f'M{random.randint(20,2500)} {random.randint(100,230)} q24 -16 48 0',4,'#a9c4e6') for _ in range(40)),1)
onde('mare1','#28497e',1);onde('mare2','#1f3c6c',2);onde('mare3','#182f58',3)
def nuvola(nome,c,s): esci(nome,900,330,P('M90 300 C10 300 10 200 110 196 C110 110 230 80 300 140 C350 30 520 20 570 130 C650 80 760 120 760 200 C880 196 890 300 800 300 Z',c,7)+N('M200 250 q60 -40 120 0 M430 220 q70 -46 140 0',5,s),1)
nuvola('nuv1','#c9d4ec','#93a3c8');nuvola('nuv2','#8d9dc6','#6a7aa6')
random.seed(6); b=f'<circle cx="500" cy="500" r="480" fill="#fbeec2" stroke="#f3dc98" stroke-width="10"/>'
for x,y,r in((330,330,90),(620,260,54),(700,560,120),(420,680,70),(250,560,40),(560,430,34),(560,820,52),(800,360,38),(380,500,26)): b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ecd796"/><path d="M{x-r*.8} {y-r*.5} A{r} {r} 0 0 1 {x+r*.6} {y-r*.75}" stroke="#d2b970" stroke-width="8" fill="none" stroke-linecap="round"/>'
esci('luna',1000,1000,b,1.2)
pt=' '.join(f'{100+(90 if i%2==0 else 38)*math.cos(math.pi*i/5-math.pi/2):.1f},{100+(90 if i%2==0 else 38)*math.sin(math.pi*i/5-math.pi/2):.1f}' for i in range(10))
esci('stella',200,200,f'<polygon points="{pt}" fill="#ffe08a" stroke="#c99a2e" stroke-width="6" stroke-linejoin="round"/>',1)
