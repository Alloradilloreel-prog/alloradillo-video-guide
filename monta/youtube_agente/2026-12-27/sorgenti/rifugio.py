"""«Posti impossibili»: il rifugio che il confine ha attraversato (Guide del Cervino, Italia-Svizzera). Uso: python3 rifugio.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from com import titolo
A,B_,CC,D,E_=[_H+f'/voce_rifugio/{q}.flac' for q in 'abcde']
vo=Racconto([
 (A,[(.26,1.57,"Ti addormenti|in Italia…"),(1.90,3.13,"e ti svegli|in Svizzera!"),(3.64,4.93,"Senza scendere|dal letto.")]),
 (A,[(6.55,8.69,"È successo a un rifugio|sopra Cervinia.")]),
 (B_,[(.18,2.49,"Nel 1984"),(2.71,4.48,"lo costruiscono|tutto in Italia.")]),
 (B_,[(8.83,9.60,"Ma lassù"),(9.83,12.10,"il confine segue|la cresta del ghiacciaio.")]),
 (CC,[(0.,1.75,"Il ghiacciaio|si ritira…"),(2.15,3.78,"e il confine|cammina."),(4.25,5.84,"Fin dentro|il rifugio!")]),
 (CC,[(9.18,11.05,"Due terzi finiscono|in Svizzera.")]),
 (CC,[(13.44,16.06,"Compresi il ristorante|e gran parte dei letti.")]),
 (D,[(.22,3.21,"Un turista ordina|una fetta di torta|e chiede:"),(3.50,4.0,"«Scusi…"),(4.22,5.16,"siamo in Italia"),(5.41,6.26,"o in Svizzera?»")]),
 (D,[(11.99,13.94,"I due Paesi un accordo|l'hanno trovato:"),(14.25,16.27,"il rifugio dovrebbe|restare italiano.")]),
 (E_,[(.23,2.0,"Il prossimo posto|lo scegliete voi."),(2.54,2.76,"A:"),(3.13,4.70,"la città|che si sta spostando,"),(4.95,5.78,"chiesa compresa.")]),
 (E_,[(10.12,10.43,"B:"),(10.76,12.48,"l'isola dove si parla|fischiando."),(12.88,13.17,"A…"),(13.46,13.88,"o B?")])],v=1.19,gap=.12,coda=1.3)
S=vo.seg; T=vo.T; FIN=vo.dur; Yl='#ffe08a'
def gruppi():
    g=[]
    for i,(f,fr) in enumerate(vo.righe):
        for a,b,tx in fr:
            gr=tx.split('|'); pes=[len(x)+2 for x in gr]; k=S[i][0]+(a-fr[0][0])/vo.v; d=(b-a)/vo.v
            for x,q in zip(gr,pes): g.append([k,k+d*q/sum(pes),x]); k+=d*q/sum(pes)
    for n in range(len(g)-1):
        if g[n+1][0]-g[n][1]<.6: g[n][1]=g[n+1][0]
    return g
vo.gruppi=gruppi; _cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,510,1492,s,m,acc,ks)
_p=serie._piatta
def piatta(c,k,w,h):
    def r(x,y,a,b,q): col(c,q); c.rectangle(x,y,a,b); c.fill()
    if k=='it': [r(i*w/3,0,w/3+1,h,q) for i,q in enumerate(('#1f9a56','#ffffff','#d8323c'))]
    elif k=='ch': r(0,0,w,h,'#d8232f'); q=h*.62; r(w/2-q/2,h/2-q*.16,q,q*.32,'#ffffff'); r(w/2-q*.16,h/2-q/2,q*.32,q,'#ffffff')
    else: _p(c,k,w,h)
serie._piatta=piatta
def f_(c,k,w=9): col(c,k); c.fill_preserve(); st(c,w)
def tit(c,ls,y=300,s=100,t0=-1,t=0,ks=None):
    if t>=t0: c.save(); c.translate(510-540*.9,y*.1); c.scale(.9,.9); titolo(c,ls,y,s,back((t-t0)/.22),ks); c.restore()
def confine(c,x,y0,y1,t,passi=0,occhi=0):
    """il confine è un personaggio: riga a strisce, con due piedi quando cammina"""
    c.rectangle(x-15,y0,30,y1-y0); f_(c,'#ffffff',9); c.save(); c.rectangle(x-11,y0+4,22,y1-y0-8); c.clip(); col(c,'#ff5a4f')
    for n in range(int((y1-y0)/70)+2): c.rectangle(x-20,y0+n*70,40,35)
    c.fill(); c.restore()
    if passi:
        for q in(-1,1):
            a=math.sin(t*13)*q; c.move_to(x+q*8,y1-6); c.line_to(x+q*10+a*30,y1+44-max(0,a)*14); st(c,16); c.save(); c.translate(x+q*10+a*30-10,y1+48-max(0,a)*14); c.scale(1.5,1); c.arc(0,0,17,math.pi,0); c.close_path(); c.restore(); f_(c,'#3b3b4a',6)
    if occhi:
        for q in(-1,1): c.arc(x+q*24,y0+64,25,0,7); f_(c,'#ffffff',7); c.arc(x+q*24-9,y0+66,10,0,7); col(c,INK); c.fill()
def monti(c,t,y=980,k=('#4f9fe0','#a6d6f5','#eaf8ff')):
    grad(c,0,y,k); grad(c,y-4,1960,('#e9f3fb','#cfe3f2'))
    for x,yy,s in((180+t*8,560,.8),(900-t*6,480,.65)): nuvola(c,x,yy,s)
    # piramide di roccia e neve
    c.move_to(110,y+10); c.line_to(330,y-250); c.line_to(400,y-400); c.line_to(470,y-520); c.line_to(530,y-500); c.line_to(600,y-330); c.line_to(700,y-210); c.line_to(900,y+10); c.close_path(); f_(c,'#8fa3bb',10)
    c.move_to(470,y-520); c.line_to(530,y-500); c.line_to(600,y-330); c.line_to(700,y-210); c.line_to(900,y+10); c.line_to(560,y+10); c.line_to(520,y-200); c.close_path(); col(c,'#6f86a3'); c.fill()
    for P in(((470,y-515),(526,y-496),(570,y-400),(520,y-420),(490,y-360),(450,y-430),(415,y-400)),((330,y-245),(390,y-290),(430,y-200),(370,y-210),(300,y-150),(250,y-150)),((640,y-265),(700,y-206),(780,y-120),(700,y-150),(660,y-190))): c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); col(c,'#ffffff'); c.fill()
    c.move_to(-40,1960); c.line_to(-40,y-20); c.curve_to(160,y-90,300,y-10,470,y-50); c.curve_to(640,y-90,800,y-20,1120,y-70); c.line_to(1120,1960); c.close_path(); f_(c,'#edf5fc',9)
def rifugio(c,x,y,s,t,luci=1,band=None,su=1.):
    """facciata: base in (x,y)"""
    c.save(); c.translate(x,y); c.scale(s,s)
    c.move_to(-280,0); c.line_to(-260,-46); c.line_to(260,-46); c.line_to(280,0); c.close_path(); f_(c,'#8d8f9c',10)
    c.rectangle(-240,-290,480,246); f_(c,'#b8733f',11)
    for n in range(1,6): c.move_to(-236,-290+n*41); c.line_to(236,-290+n*41); st(c,5,'#8f5429')
    for q in(-160,-10,140): 
        rr(c,q-38,-240,76,86,6); f_(c,'#ffe9a0' if luci else '#5d7390',8); c.move_to(q,-240); c.line_to(q,-154); st(c,5)
        for v in(-1,1): rr(c,q+v*56-16,-244,32,94,4); f_(c,'#c8322e',6)
    rr(c,-48,-136,96,92,6); f_(c,'#6b3d26',8); c.arc(28,-86,7,0,7); col(c,Yl); c.fill()
    c.move_to(-300,-270); c.line_to(0,-440); c.line_to(300,-270); c.line_to(268,-250); c.line_to(0,-396); c.line_to(-268,-250); c.close_path(); f_(c,'#ffffff',11)
    c.move_to(-232,-286); c.line_to(0,-396); c.line_to(232,-286); c.close_path(); f_(c,'#a5632f',9); rr(c,-104,-350,208,54,8); f_(c,'#fff6df',7); txt(c,'RIFUGIO',0,-309,40,INK)
    c.restore()
    if band: asta(c,x-250*s,y-300*s,300*s,band,t,su,150,100)
def roccia(c,y,P=None):
    c.move_to(-40,1960); c.line_to(-40,y+30); c.line_to(120,y-6); c.line_to(420,y); c.line_to(700,y+6); c.line_to(1120,y+40); c.line_to(1120,1960); c.close_path(); g=C.LinearGradient(0,y,0,1920); g.add_color_stop_rgb(0,*rgb('#a7998b')); g.add_color_stop_rgb(1,*rgb('#5f544d')); c.set_source(g); c.fill_preserve(); st(c,11)
    for n in range(14): x=60+(n*211)%980; yy=y+90+(n*97)%430; c.move_to(x-46,yy+16); c.line_to(x-10,yy-10); c.line_to(x+44,yy+8); st(c,7,'#6e625a')
def ghiaccio(c,cx,y,h,w,t):
    """cupola di ghiaccio con la cresta in (cx, y-h)"""
    def p(): c.move_to(cx-w,1960); c.curve_to(cx-w,y+40,cx-w*.42,y-h,cx,y-h); c.curve_to(cx+w*.42,y-h,cx+w,y+40,cx+w+200,1960); c.close_path()
    p(); g=C.LinearGradient(0,y-h,0,1700); g.add_color_stop_rgb(0,1,1,1); g.add_color_stop_rgb(.4,*rgb('#cfeaf8')); g.add_color_stop_rgb(1,*rgb('#7fbfe2')); c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    for n in range(9): x=cx-w+n*w*.27; c.move_to(x,y-h+120+(n%3)*70); c.line_to(x+34,y-h+230+(n%3)*80); c.line_to(x+10,y-h+340+(n%3)*80); st(c,7,'#8fc4e0')
    c.restore(); p(); st(c,11)
BC='#3a6fb0'
def letto(c,x,y,s,t,k,um='z',ber='it'):
    """letto di lato con chi dorme; origine = pavimento sotto il centro"""
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-300,300): c.rectangle(q-22,-150 if q>0 else -330,44,150 if q>0 else 330); f_(c,'#8a5a33',10)
    rr(c,-300,-130,600,66,12); f_(c,'#a5703f',10); rr(c,-286,-190,572,76,30); f_(c,'#ffffff',9)
    c.save(); c.translate(-196,-236); c.rotate(-.16); rr(c,-84,-46,168,92,40); f_(c,'#dfeaf7',9); c.restore()
    c.save(); c.translate(-150,-276); c.scale(.78,.78); c.rotate(-.35 if um=='z' else -.02)
    testa(c,SK,t,bocca=.35+.25*math.sin(t*3) if um=='z' else .55,occhi='f' if um=='z' else 'g',cap=False,gx=.6)
    # berretto da notte coi colori della nazione
    c.move_to(-122,-46); c.curve_to(-118,-190,40,-220,150,-150); c.curve_to(190,-120,196,-80,190,-50); c.curve_to(150,-110,120,-100,120,-46); c.close_path(); f_(c,'#1f9a56' if ber=='it' else '#d8232f',9)
    if ber=='ch': col(c,'#ffffff'); c.rectangle(-46,-152,20,64); c.rectangle(-68,-130,64,20); c.fill()
    rr(c,-134,-76,268,42,20); f_(c,'#ffffff',8); c.arc(190,-42,24,0,7); f_(c,'#ffffff' if ber=='ch' else '#d8323c',7); c.restore()
    b=1+.03*math.sin(t*3); c.move_to(-96,-128); c.curve_to(-110,-236*b,-20,-262*b,90,-254*b); c.curve_to(200,-250*b,300,-230,304,-128); c.close_path(); f_(c,'#5a86c8',10); c.move_to(-98,-160); c.curve_to(-60,-196,-40,-214,-20,-248*b); st(c,26,'#ffffff')
    for n in range(4): c.arc(40+n*66,-176-10*(n%2),15,0,7); col(c,'#ffffff',.8); c.fill()
    c.restore()
def camera(c,t,x):
    """stanza: a sinistra del confine Italia, a destra Svizzera"""
    grad(c,0,1330,('#c98a52','#dba069','#e8b882'))
    for n in range(10): c.move_to(0,130*n+60); c.line_to(1080,130*n+60); st(c,6,'#a8683d')
    col(c,'#d8232f',.26); c.rectangle(x,0,1200,1330); c.fill(); col(c,'#1f9a56',.24); c.rectangle(0,0,max(0,x),1330); c.fill()
    grad(c,1330,1920,('#8a5a33','#5d3a20')); c.move_to(-10,1330); c.line_to(1100,1330); st(c,10)
    # finestra con la montagna
    rr(c,410,560,260,250,12); c.save(); c.clip(); grad(c,560,810,('#1d2d63','#4b5f9b')); c.move_to(420,820); c.line_to(530,630); c.line_to(560,650); c.line_to(680,820); c.close_path(); col(c,'#e8f1fb'); c.fill(); col(c,Yl); c.arc(620,610,18,0,7); c.fill(); c.restore(); rr(c,410,560,260,250,12); st(c,22,'#6b3d26'); c.move_to(540,560); c.line_to(540,810); st(c,12,'#6b3d26')
def casa(c,t,e,arr=0,letti=0):
    """spaccato del rifugio: 1/3 Italia, 2/3 Svizzera"""
    monti(c,t,1100); roccia(c,1330)
    x0,x1,y0,y1=70,1010,690,1330; xb=x0+(x1-x0)/3
    c.rectangle(x0,y0,x1-x0,y1-y0); f_(c,'#f3dcb4',14)
    col(c,'#1f9a56',.42); c.rectangle(x0,y0,xb-x0,y1-y0); c.fill(); p=ease(e/.5); col(c,'#d8232f',.42); c.rectangle(xb,y0,(x1-xb)*p,y1-y0); c.fill()
    c.move_to(x0,1010); c.line_to(x1,1010); st(c,16,'#8a5a33'); c.rectangle(x0,y0,x1-x0,y1-y0); st(c,14)
    c.move_to(x0,y0+8); c.line_to(540,490); c.line_to(x1,y0+8); c.close_path(); f_(c,'#b8733f',10)
    c.move_to(x0-60,y0+16); c.line_to(540,470); c.line_to(x1+60,y0+16); c.line_to(x1+20,y0+44); c.line_to(540,528); c.line_to(x0-20,y0+44); c.close_path(); f_(c,'#ffffff',12)
    # sinistra: porta e sci
    rr(c,150,1130,120,196,8); f_(c,'#6b3d26',9); c.arc(246,1236,9,0,7); col(c,Yl); c.fill()
    for q in(0,34): rr(c,320+q-10,1090,20,236,9); f_(c,('#3f6fc4','#f2b93b')[q>0],6)
    piccolo_letto(c,225,1002,.62)
    if arr:
        a=back((t-arr)/.25)
        if a>.02:
            for q in(560,820):
                c.save(); c.translate(q,1330); c.scale(a,a); c.rectangle(-84,-120,168,20); f_(c,'#a5703f',8); [ (c.rectangle(v-9,-100,18,94),f_(c,'#8a5a33',6)) for v in(-60,60)]; c.save(); c.translate(0,-124); c.scale(1,.34); c.arc(0,0,48,0,7); c.restore(); f_(c,'#ffffff',6); c.move_to(-30,-130); c.line_to(26,-156); c.line_to(34,-130); c.close_path(); f_(c,'#e8a44a',6); c.restore()
    if letti:
        for n,q in enumerate((520,710,900)):
            a=back((t-letti-n*.12)/.25)
            if a>.02: c.save(); c.translate(q,1002); c.scale(a,a); piccolo_letto(c,0,0,.62); c.restore()
    return xb
def piccolo_letto(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-125,125): c.rectangle(q-12,-150 if q<0 else -96,24,150 if q<0 else 96); f_(c,'#8a5a33',9)
    rr(c,-122,-92,244,60,12); f_(c,'#ffffff',9); rr(c,-112,-126,84,46,20); f_(c,'#dfeaf7',8); rr(c,-30,-108,154,74,16); f_(c,'#5a86c8',9); c.restore()
def torta(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.scale(1,.3); c.arc(0,0,104,0,7); c.restore(); f_(c,'#ffffff',8); c.move_to(-74,-14); c.line_to(66,-14); c.line_to(66,-70); c.line_to(-74,-40); c.close_path(); f_(c,'#e8b05c',8); c.move_to(-76,-40); c.line_to(66,-72); c.line_to(20,-92); c.close_path(); f_(c,'#c8322e',8); c.restore()
def gestore(c,x,p,s,t,br,spec=1,**k):
    persona(c,x,p,s,t,'#f3ead8',br,spec=spec,cap=False,**k); c.save(); c.translate(x,p-640*s); c.scale(s,s); rr(c,-88,110,176,262,20); f_(c,'#1f7a4a',8); c.move_to(-80,116); c.line_to(-46,20); c.move_to(80,116); c.line_to(46,20); st(c,10); c.restore()
    def capo(c):
        c.move_to(0,44); c.curve_to(-24,20,-70,26,-92,60); c.curve_to(-50,78,-16,72,0,54); c.curve_to(16,72,50,78,92,60); c.curve_to(70,26,24,20,0,44); c.close_path(); f_(c,'#6b6570',7)
        c.move_to(-120,-56); c.curve_to(-116,-176,116,-176,120,-56); c.close_path(); f_(c,'#7a4a2b'); rr(c,-128,-88,256,40,18); f_(c,'#5a3420',8)
    sulla_testa(c,x,p,s,capo,spec,t)
def turista(c,x,p,s,t,br,spec=1,**k):
    persona(c,x,p,s,t,'#f2b93b',br,spec=spec,cap=False,**k)
    def capo(c):
        c.move_to(-122,-46); c.curve_to(-124,-190,124,-190,122,-46); c.close_path(); f_(c,'#3f6fc4'); rr(c,-132,-86,264,46,20); f_(c,'#ffffff',8); c.arc(0,-168,30,0,7); f_(c,'#ffffff',8)
    sulla_testa(c,x,p,s,capo,spec,t)
def signore(c,x,p,s,t,k,spec,b):
    persona(c,x,p,s,t,k,(.05,b),spec=spec,cap=False,bocca=-2,gx=1)
    def capo(c): c.move_to(-122,-46); c.curve_to(-124,-190,124,-190,122,-46); c.close_path(); f_(c,k); rr(c,-132,-92,264,54,22); f_(c,'#ffffff',8); c.arc(0,-168,28,0,7); f_(c,'#ffffff',8)
    sulla_testa(c,x,p,s,capo,spec,t)
def chiesa(c,x,y,s,t):
    """chiesa di legno su un carrello, invenzione nostra"""
    c.save(); c.translate(x,y+3*math.sin(t*22)); c.scale(s,s)
    rr(c,-170,-46,340,34,8); f_(c,'#f2b93b',8)
    for q in range(6): c.save(); c.translate(-140+q*56,0); c.rotate(-t*4); c.arc(0,0,22,0,7); f_(c,'#3b3b4a',7); c.move_to(-12,0); c.line_to(12,0); st(c,5,'#ffffff'); c.restore()
    c.rectangle(-110,-190,220,144); f_(c,'#a83a2e',9); c.move_to(-140,-184); c.line_to(0,-320); c.line_to(140,-184); c.close_path(); f_(c,'#7a261f',9)
    c.rectangle(-26,-380,52,70); f_(c,'#a83a2e',8); c.move_to(-38,-376); c.line_to(0,-440); c.line_to(38,-376); c.close_path(); f_(c,'#7a261f',8); c.move_to(0,-440); c.line_to(0,-486); c.move_to(-15,-468); c.line_to(15,-468); st(c,8,'#ffe08a')
    rr(c,-26,-122,52,76,24); f_(c,'#ffe9a0',7); [ (rr(c,q-15,-150,30,46,12),f_(c,'#ffe9a0',6)) for q in(-72,72)]; c.restore()
def carta(c,x,y,w,h,l,p,k,f):
    if p<=.02: return
    c.save(); c.translate(x,y); c.scale(p,p); rr(c,-w/2,-h/2,w,h,44); col(c,k); c.fill_preserve(); c.save(); c.clip(); f(c); c.restore(); rr(c,-w/2,-h/2,w,h,44); st(c,13); c.arc(-w/2+84,-h/2+84,64,0,7); f_(c,'#ff5a4f',11); txt(c,l,-w/2+84,-h/2+116,92); c.restore()
def cartaA(c,t):
    grad(c,-230,120,('#a9c9e8','#e6f1fb'),-600,1200); 
    for n in range(5): h=90+(n*53)%90; c.rectangle(-430+n*96,110-h,74,h); f_(c,('#d9a65a','#8fb0c8','#c8745a','#e2cf9a','#9ab08a')[n],6)
    c.rectangle(-600,110,1200,240); f_(c,'#f4f8ff',8); u=(t*.35)%1; chiesa(c,170-40*math.sin(t*.8),176,.86,t)
    for n in range(3): c.move_to(330+n*30,20+n*36); c.line_to(390+n*30,20+n*36); st(c,9,'#ffffff')
def cartaB(c,t):
    grad(c,-230,60,('#4fb0e6','#b9e4f7'),-600,1200); c.rectangle(-600,60,1200,300); f_(c,'#2f7fb0',8); c.move_to(-420,230); c.curve_to(-330,-60,-150,-130,-20,-90); c.curve_to(120,-60,220,-150,330,40); c.line_to(420,230); c.close_path(); f_(c,'#5aa04a',10)
    c.save(); c.translate(-170,236); persona(c,0,130,.42,t,'#e8573f',(.0,.62),bocca=.22,occhi='n',gx=1); c.restore()
    c.save(); c.translate(250,236); persona(c,0,130,.42,t+.7,'#2f5fa8',(.0,.62),spec=-1,bocca=0,occhi='g',gx=1); c.restore()
    for n in range(4):
        u=(t*.8+n/4)%1; x=lerp(-80,190,u); y=-50-60*math.sin(u*math.pi)+14*math.sin(t*6+n); a=min(1,6*u,6*(1-u)); c.arc(x,y,15,0,7); col(c,INK,a); c.fill(); c.move_to(x+13,y); c.line_to(x+13,y-56); c.line_to(x+38,y-44); c.set_line_width(8); col(c,INK,a); c.stroke()
def draw(c,t):
    i=max(j for j in range(11) if t>=S[j][0]-(0 if j else 1)); e=t-S[i][0]; G=1330
    if i==0:
        x=lerp(800,190,ease((t-.15)/(T(0,1,.75)-.15))) if t<T(0,1,.75) else lerp(190,150,ease((t-T(0,1,.75))/1.2)); sve=t>T(0,1,.62)
        camera(c,t,x); bandiera(c,70,470,170,114,'it',t) if x>330 or 1 else 0; bandiera(c,820,470,170,114,'ch',t); [ (c.rectangle(a,452,10,150),col(c,'#5d3a20'),c.fill()) for a in(62,812)]
        letto(c,540,G+36,1.16,t,0,'s' if sve else 'z','ch' if sve else 'it')
        if not sve:
            for n in range(3): u=(t*.7+n/3)%1; txt(c,'z',470+u*90,900-u*190,44+50*u,'#ffffff',st=INK,sw=12,a=min(1,4*(1-u)))
        elif t<T(0,1,.62)+.5: txt(c,'!',520,850,170*back((t-T(0,1,.62))/.2),'#ff5a4f',st='#ffffff',sw=24)
        confine(c,x,640,G+60,t,1 if t<T(0,1,.75) else 0,1)
        tit(c,['DORMI IN ITALIA','TI SVEGLI IN SVIZZERA'],270,88,-1,t,['#8ff0b4','#ff9a90'])
    if i==1:
        entra(c,e); monti(c,t,1040); roccia(c,1300); rifugio(c,330,1302,.98,t,1,'it'); p=back((e-.5)/.25); cartello(c,778,1080,'METRI','3.480',p,w=310,palo=160); tit(c,['È SUCCESSO QUI'],290,104,-1,t,[Yl])
    if i==2:
        entra(c,e); monti(c,t,1040); ghiaccio(c,880,1180,430,330,t); roccia_s(c); su=ease((e-.1)/.7); rifugio(c,330,1302,.98*back((e+.15)/.35),t,1,'it',su); confine(c,880,590,760,t,0,0); tratti(c,[(880,760),(880,1960)],1,16)
        tit(c,['1984: TUTTO IN ITALIA'],290,100,-1,t,['#8ff0b4'])
    if i==3:
        entra(c,e); grad(c,0,1920,('#4f9fe0','#a6d6f5','#eaf8ff')); z=1+.05*ease(e/3); c.translate(540,1000); c.scale(z,z); c.translate(-540,-1000); ghiaccio(c,540,1250,420,620,t)
        p=ease((t-T(3,1))/.5); tratti(c,[(540,830),(540,lerp(832,1400,p))],1,18); confine(c,540,600,850,t,0,1)
        asta(c,170,1240,420,'it',t,1,210,140); asta(c,790,1240,420,'ch',t,1,210,140)
        q=back((t-T(3,1,.45))/.25)
        if q>.02: c.save(); c.translate(540,1120); c.scale(q,q); rr(c,-190,-52,380,104,24); f_(c,INK,8); txt(c,'LA CRESTA',0,24,62,Yl); c.restore(); c.move_to(540,1060); c.line_to(540,900); st(c,14,Yl)
        tit(c,['IL CONFINE STA','SULLA CRESTA'],290,98,-1,t,['#ffffff',Yl])
    if i==4:
        entra(c,e); monti(c,t,1040); p=ease(e/(T(4,1)-S[4][0])); ghiaccio(c,lerp(880,930,p),1180,lerp(430,60,p),lerp(330,280,p),t); roccia_s(c)
        rifugio(c,330,1302,.98,t,1,'it'); w=ease((t-T(4,1,.1))/(T(4,2,.75)-T(4,1,.1))); x=lerp(880,258,w); y1=float(np.interp(x,[258,600,690,720,800,880],[1262,1262,1300,1262,1150,1100])) if w>0 else lerp(766,1100,p)
        for n in range(5):
            u=(t*1.6+n/5)%1
            if e<1.6: c.arc(700+n*80,1240+u*120,12*(1-u)+4,0,7); col(c,'#4fa9e6',1-u*.6); c.fill()
        confine(c,x,lerp(lerp(560,680,p),760,w),y1,t,0<w<1,1)
        if w>=1: poof(c,258,1290,(t-T(4,2,.75))/.45,100)
        tit(c,['IL GHIACCIO SI RITIRA…'] if t<T(4,1) else ['IL CONFINE CAMMINA'] if t<T(4,2) else ['FIN DENTRO!'],290,104,-1,t,['#ffffff'] if t<T(4,1) else [Yl])
    if i in(5,6):
        if i==5: entra(c,e)
        xb=casa(c,t,t-S[5][0],T(6,0,.18) if i==6 else 0,T(6,0,.62) if i==6 else 0); confine(c,xb,640,1380,t)
        bandiera(c,150,560,130,88,'it',t); bandiera(c,620,560,160,108,'ch',t)
        if i==5:
            for x,l,k,t0 in((228,'1/3','#8ff0b4',S[5][0]+.1),(700,'2/3','#ff9a90',T(5,0,.05))):
                if t>t0: p=back((t-t0)/.25); c.save(); c.translate(x,840 if l=='1/3' else 900); c.scale(p,p); txt(c,l,0,0,130 if l=='1/3' else 210,k,st=INK,sw=38); c.restore()
        tit(c,['DUE TERZI: SVIZZERA'] if i==5 else ['ANCHE IL RISTORANTE!'] if t<T(6,0,.58) else ['E I LETTI!'],270,100,-1,t,['#ff9a90'] if i==5 else [Yl])
    if i==7:
        entra(c,e); grad(c,0,1330,('#c98a52','#dba069','#e8b882')); [ (c.move_to(0,130*n+60),c.line_to(1080,130*n+60),st(c,6,'#a8683d')) for n in range(10)]; grad(c,1330,1920,('#8a5a33','#5d3a20'))
        ch=t>T(7,2); arr=ease(e/.9)
        gestore(c,lerp(960,820,arr),1560,.90,t,(.12,.34) if not ch else (.95,.95),-1,bocca=-2 if not ch else 0,occhi='n' if not ch else 'g',gx=.7,gy=0)
        turista(c,235,1560,.90,t,(.05,.32),1,bocca=.5*abs(math.sin(t*12)) if t>T(7,1) and t<T(7,3,1.) else 0,occhi='n',gx=1)
        rr(c,-40,1290,1160,60,14); f_(c,'#a5703f',11); c.rectangle(-30,1350,1140,600); f_(c,'#8a5a33',10); torta(c,lerp(960,480,arr),1282,1.15)
        if t>T(7,2):
            for x,k,t0,w in((300,'it',T(7,2),200),(700,'ch',T(7,3),200)):
                if t>t0: p=back((t-t0)/.22); c.save(); c.translate(x,560); c.scale(p,p); bandiera(c,-w/2,-68,w,134,k,t); c.restore()
            if t>T(7,3,.5): txt(c,'?',505,620,190*back((t-T(7,3,.5))/.2),'#ffffff',st=INK,sw=30)
        tit(c,['UNA TORTA,','E UNA DOMANDA'] if t<T(7,1) else ['«SCUSI, DOVE SIAMO?»'],290,98,-1,t,['#ffffff',Yl] if t<T(7,1) else [Yl])
    if i==8:
        entra(c,e); fin=t>T(8,1)
        if not fin:
            col(c,'#3f8f8a'); c.paint(); c.save(); c.translate(540,950); c.rotate(t*.05)
            for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
            col(c,'#ffffff',.14); c.fill(); c.restore(); bandiera(c,150,400,230,150,'it',t); bandiera(c,680,400,230,150,'ch',t); g=ease((e-.2)/.5)
            signore(c,lerp(210,378,g),1405,.88,t,'#2f7d57',1,lerp(.05,.40,g)); signore(c,lerp(860,694,g),1405,.88,t+.5,'#c8322e',-1,lerp(.05,.40,g))
            tit(c,['ACCORDO TROVATO'],290,108,-1,t,[Yl])
        else:
            monti(c,t,1040); roccia(c,1300); u=ease((t-T(8,1))/.6); rifugio(c,500,1302,1.25,t,1); asta(c,500,752,150,'it',t,u,230,150); confine(c,lerp(610,1010,ease((t-T(8,1,.1))/.9)),700,1290,t,1 if t<T(8,1,.1)+.9 else 0,1)
            tit(c,['DOVREBBE RESTARE','ITALIANO'],280,100,-1,t,['#ffffff','#8ff0b4'])
    if i in(9,10):
        if i==9: entra(c,e)
        col(c,'#5b4b9a'); c.paint(); c.save(); c.translate(540,950); c.rotate(t*.05)
        for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
        col(c,'#ffffff',.10); c.fill(); c.restore(); pa=back((t-T(9,0,.55))/.25) if t>T(9,0,.55) else 0; pb=back((t-T(10,0)+.05)/.25) if t>T(10,0)-.05 else 0
        if pa<=0: txt(c,'?',540,1060,460+20*math.sin(t*8),Yl,st=INK,sw=50)
        sa=1+.05*(T(10,2)<t<T(10,3)); sb=1+.05*(t>T(10,3)); carta(c,510,650,880,440,'A',pa*sa,'#e6f1fb',lambda c:cartaA(c,t)); carta(c,510,1150,880,440,'B',pb*sb,'#b9e4f7',lambda c:cartaB(c,t))
        tit(c,['SCEGLIETE VOI'] if t<T(10,2) else ['A O B?','SCRIVILO NEI COMMENTI'],262,100,-1,t,[Yl,'#ffffff'])
def roccia_s(c):
    """sperone di roccia sotto il rifugio, a sinistra"""
    c.move_to(-40,1960); c.line_to(-40,1320); c.line_to(60,1300); c.line_to(600,1300); c.line_to(690,1400); c.line_to(760,1560); c.line_to(860,1960); c.close_path(); g=C.LinearGradient(0,1300,0,1920); g.add_color_stop_rgb(0,*rgb('#a7998b')); g.add_color_stop_rgb(1,*rgb('#5f544d')); c.set_source(g); c.fill_preserve(); st(c,11)
    for n in range(8): x=60+(n*137)%560; yy=1390+(n*97)%430; c.move_to(x-46,yy+16); c.line_to(x-10,yy-10); c.line_to(x+44,yy+8); st(c,7,'#6e625a')
def fischio(): t=np.arange(int(.5*SR))/SR; return (.10*np.sin(2*np.pi*(1500*t+260*np.sin(2*np.pi*2*t)/(2*np.pi*2)*1.6))*np.sin(np.pi*t/.5)).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: fischio() if k=='fis' else _v(k)
eff=[(T(0,1,.62),'pop'),(S[1][0],'whoosh'),(S[1][0]+.5,'pop'),(S[2][0],'thud'),(S[3][0],'whoosh'),(T(3,1,.45),'ding'),(S[4][0],'whoosh')]+[(T(4,1,.1)+k*.24,'tick') for k in range(11)]+[(T(4,2,.75),'thud'),(S[5][0],'pop'),(T(5,0,.05)+.1,'pop'),(T(6,0,.18),'pop'),(T(6,0,.62),'pop'),(S[7][0],'whoosh'),(T(7,2),'pop'),(T(7,3),'pop'),(S[8][0],'whoosh'),(T(8,0,.4),'ding'),(T(8,1),'pop'),(S[9][0],'whoosh'),(T(9,1),'pop'),(T(10,0),'pop'),(T(10,1,.7),'fis'),(T(10,3),'ding')]+[(.2+k*.22,'tick') for k in range(9)]
KS={'italia','svizzera','svizzera!','letto','rifugio','1984','tutto','cresta','ghiacciaio','cammina','ritira','terzi','due','ristorante','letti','torta','accordo','italiano','voi','fischiando','spostando','chiesa'}
serie.firma=lambda *a:None
if __name__=='__main__':
    monta('rifugio',draw,vo,eff,'Mas Cafe',5,[0.02,T(0,0,.8),T(0,2,.5),T(1,0,.8),T(2,1,.6),T(3,1,.8),T(4,0,.7),T(4,1,.7),T(4,2,.95),T(5,0,.7),T(6,0,.5),T(6,0,.95),T(7,0,.8),T(7,3,.8),T(8,0,.7),T(8,1,.7),T(9,2,.8),FIN-.2],KS)
