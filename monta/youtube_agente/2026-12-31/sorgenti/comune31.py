"""Pezzi comuni dei tre Short del 29/12/2026: etichetta di serie, bicchiere, gemma, pinguino reale, guardia, invito finale."""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from allinea import Parlato
Yl='#ffe08a'
def f_(c,k,w=9,a=1.): col(c,k,a); c.fill_preserve(); st(c,w)
def titolo2(c,ls,y,s,p,ks):
    if p<=0: return
    c.save(); c.translate(530,y); c.scale(p,p)
    for j,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>880: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(j-(len(ls)-1)/2)*s*1.12+s*.35,q,ks[j],st=INK,sw=q*.28)
    c.restore()
def serie_tag(c,l,y=142):
    font(c,'Inter ExtraBold',40); w=wid(c,l)+56; rr(c,530-w/2,y-40,w,66,33); f_(c,'#d8323c',7); txt(c,l,530,y+8,40)
def conto(c,e,y=316):
    r=max(1,6-int(e)); f=e%1; p=1+.18*(1-out(f/.3)); c.save(); c.translate(530,y); c.scale(p,p); c.arc(0,0,100,0,7); col(c,INK); c.fill(); c.arc(0,0,84,-math.pi/2,-math.pi/2+2*math.pi*(1-cl(e/6))); c.set_line_width(15); col(c,Yl); c.stroke(); txt(c,str(r),0,40,112); c.restore()
def numero(c,x,y,n,on=0,r=36): c.arc(x,y,r,0,7); f_(c,'#ffd23c' if on else '#ffffff',7); txt(c,str(n),x,y+r*.5,r*1.4,INK)
def gemma(c,x,y,s,r=0,a=1.,k=('#e9fbff','#9fdcf2','#5fb4dc','#ffffff')):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    P=lambda *p:(c.new_path(),c.move_to(*p[0]),[c.line_to(*q) for q in p[1:]],c.close_path())
    P((-60,-18),(-34,-50),(34,-50),(60,-18),(0,58)); col(c,k[0],a); c.fill()
    P((-60,-18),(-24,-18),(0,58)); col(c,k[1],a); c.fill(); P((60,-18),(24,-18),(0,58)); col(c,k[2],a); c.fill()
    P((-34,-50),(-24,-18),(0,-50)); col(c,k[3],a); c.fill(); P((34,-50),(24,-18),(0,-50)); col(c,k[1],a); c.fill()
    for A,B in(((-60,-18),(60,-18)),((-24,-18),(0,58)),((24,-18),(0,58)),((-24,-18),(-34,-50)),((24,-18),(34,-50)),((-24,-18),(0,-50)),((24,-18),(0,-50))): c.move_to(*A); c.line_to(*B); col(c,INK,.55*a); c.set_line_width(4); c.stroke()
    P((-60,-18),(-34,-50),(34,-50),(60,-18),(0,58)); col(c,INK,a); c.set_line_width(8); c.stroke(); c.restore()
def cubo(c,x,y,s,r):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-44,-44,88,88,18); f_(c,'#dff5ff',7,.9); rr(c,-28,-30,34,20,8); col(c,'#ffffff'); c.fill(); c.move_to(26,-20); c.line_to(26,24); c.line_to(-16,28); st(c,5,'#8fc9e6'); c.restore()
def brilla(c,x,y,s,t,n=6):
    for j in range(n):
        a=j*2*math.pi/n+t*.7; r=s*(1.05+.12*math.sin(t*7+j*2)); u=.5+.5*math.sin(t*6+j*1.9); q=22*u+6; X,Y=x+math.cos(a)*r,y+math.sin(a)*r
        c.move_to(X,Y-q); c.curve_to(X+3,Y-3,X+3,Y-3,X+q,Y); c.curve_to(X+3,Y+3,X+3,Y+3,X,Y+q); c.curve_to(X-3,Y+3,X-3,Y+3,X-q,Y); c.curve_to(X-3,Y-3,X-3,Y-3,X,Y-q); f_(c,'#ffffff',3)
def taglio(c,x,y,s,r=0):
    """diamante a taglio quadrato: stessa sagoma del cubetto, ma con le facce"""
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); O=lambda a,b:[(-a,-b),(-b,-a),(b,-a),(a,-b),(a,b),(b,a),(-b,a),(-a,b)]
    A,B=O(50,28),O(28,15); K=('#bfeaff','#ffffff','#8fd3f2','#5fb0dc','#4a9ccc','#7cc6ea','#d9f5ff','#a5def6')
    for j in range(8): q=(j+1)%8; c.new_path(); c.move_to(*A[j]); c.line_to(*A[q]); c.line_to(*B[q]); c.line_to(*B[j]); c.close_path(); col(c,K[j]); c.fill_preserve(); col(c,'#2f7fae'); c.set_line_width(2.5); c.stroke()
    c.new_path(); [c.line_to(*p) for p in B]; c.close_path(); f_(c,'#eefbff',3); c.move_to(-14,8); c.line_to(10,-16); st(c,5,'#ffffff'); c.new_path(); [c.line_to(*p) for p in A]; c.close_path(); st(c,8); c.restore()
def bicchiere(c,x,y,s,t,fondo=0,k='#ff9d2e',vuoto=0,rot=0,niente=0,liv=206):
    """(x,y) = centro della base; alto 300, largo 200. fondo=1: dentro c'è la pietra, sul fondo"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    def sag(): c.new_path(); c.move_to(-104,-300); c.line_to(-84,-14); c.curve_to(-82,0,-74,0,-64,0); c.line_to(64,0); c.curve_to(74,0,82,0,84,-14); c.line_to(104,-300); c.close_path()
    sag(); col(c,'#ffffff',.20); c.fill()
    lv=-liv+3*math.sin(t*2.3)
    if not vuoto:
        c.save(); sag(); c.clip(); c.rectangle(-120,lv,240,400); g=C.LinearGradient(0,lv,0,0); g.add_color_stop_rgba(0,*rgb(k),.92); g.add_color_stop_rgba(1,*rgb(mixhex(k,'#c9511a',.35)),.95); c.set_source(g); c.fill()
        c.restore()
        c.save(); c.translate(0,lv); c.scale(1,.13); c.new_path(); c.arc(0,0,96,0,7); c.restore(); col(c,'#ffc27a'); c.fill()
        if niente: pass
        elif not fondo: cubo(c,4+5*math.sin(t*1.7+x),lv+20+4*math.sin(t*2.6+x),1.0,.16*math.sin(t*1.9+x)+.14)
        else: cubo(c,6,-64,1.0,.12)
    c.rectangle(-86,-16,172,14); col(c,'#ffffff',.35); c.fill(); sag(); st(c,10)
    c.move_to(-82,-262); c.line_to(-70,-70); st(c,9,'#ffffff')
    c.save(); c.translate(0,-300); c.scale(1,.13); c.new_path(); c.arc(0,0,104,0,7); c.restore(); st(c,7); c.restore()
def mixhex(a,b,t): return '#'+''.join('%02x'%int(255*v) for v in mixc(a,b,t))
def _bnor(c,x,y,w,h):
    for (a,b,d,e),k in (((0,0,1,1),'#c8232f'),((.27,0,.19,1),'#ffffff'),((0,.36,1,.28),'#ffffff'),((.32,0,.09,1),'#1f3f86'),((0,.44,1,.12),'#1f3f86')): c.rectangle(x+a*w,y+b*h,d*w,e*h); col(c,k); c.fill()
def norvegia(c,x,y,w,h,t):
    n=16; o=lambda u:7*u*math.sin(t*5-u*5)
    for i in range(n): c.save(); c.translate(0,o((i+.5)/n)); c.rectangle(x+i*w/n-.5,y-2,w/n+1.2,h+4); c.clip(); _bnor(c,x,y,w,h); c.restore()
    c.move_to(x,y); [c.line_to(x+i*w/n,y+o(i/n)) for i in range(n+1)]; [c.line_to(x+i*w/n,y+h+o(i/n)) for i in range(n,-1,-1)]; c.close_path(); st(c,6)
def pinguino(c,x,y,s,t,grado=0,ali=(0,0),gx=0,gy=0,becco=0,occhi='n',barba=0,cam=0,med=0,corona_=0,spec=1):
    """pinguino reale: (x,y) = fra i piedi, alto 600. grado: 0 niente, 1 spalline; med: medaglie 0-3"""
    c.save(); c.translate(x,y); c.rotate(.05*math.sin(t*6)*cam); c.scale(s*spec,s)
    for q in(-1,1):
        dy=-14*max(0,math.sin(t*6+(0 if q>0 else math.pi)))*cam
        c.save(); c.translate(q*52,-10+dy); c.scale(1.5,.62); c.arc(0,0,40,math.pi,0); c.close_path(); c.restore(); f_(c,'#3a3f4d',8)
        for z in(-26,0,26): c.move_to(q*52+z,-8+dy); c.line_to(q*52+z,-20+dy); st(c,5)
    c.move_to(-16,-14); c.line_to(-60,12); c.line_to(-30,-60); c.close_path(); 
    # corpo
    def b(): c.new_path(); c.move_to(0,-20); c.curve_to(-150,-20,-176,-160,-150,-290); c.curve_to(-132,-380,-90,-420,-70,-460); c.line_to(70,-460); c.curve_to(90,-420,132,-380,150,-290); c.curve_to(176,-160,150,-20,0,-20); c.close_path()
    b(); f_(c,'#56657e',11)
    c.save(); b(); c.clip(); c.move_to(0,-26); c.curve_to(-124,-26,-136,-160,-118,-280); c.curve_to(-104,-370,-60,-410,0,-420); c.curve_to(60,-410,104,-370,118,-280); c.curve_to(136,-160,124,-26,0,-26); c.close_path(); g=C.LinearGradient(0,-430,0,-250); g.add_color_stop_rgb(0,*rgb('#ff9f2e')); g.add_color_stop_rgb(.5,*rgb('#ffe3a3')); g.add_color_stop_rgb(1,*rgb('#ffffff')); c.set_source(g); c.fill_preserve(); st(c,7,'#2b3140'); c.restore()
    # ali
    for q in(-1,1):
        a=ali[0 if q<0 else 1]; c.save(); c.translate(q*136,-352); c.rotate(-q*(.12+a)); c.move_to(-q*16,-20); c.curve_to(q*50,20,q*44,150,q*16,226); c.curve_to(-q*8,220,-q*26,120,-q*26,20); c.close_path(); f_(c,'#46536b',9)
        c.restore()
    # testa
    c.save(); c.translate(0,-500); 
    c.move_to(-88,50); c.curve_to(-116,-110,116,-110,88,50); c.curve_to(60,84,-60,84,-88,50); c.close_path(); f_(c,'#232836',10)
    for q in(-1,1): c.save(); c.translate(q*72,18); c.rotate(-q*.25); c.scale(.62,1.25); c.arc(0,0,34,0,7); c.restore(); f_(c,'#ff9f2e',6)
    for q in(-1,1):
        if occhi=='f': c.arc(q*34,-14,16,math.pi*1.1,math.pi*1.9); st(c,7,'#ffffff'); continue
        bl=((t+.7)%3.1)<.09
        if bl: c.move_to(q*34-16,-14); c.line_to(q*34+16,-14); st(c,7,'#ffffff'); continue
        c.arc(q*34,-16,20 if occhi=='n' else 25,0,7); f_(c,'#ffffff',5); c.arc(q*34+gx*8,-16+gy*8,9,0,7); col(c,INK); c.fill()
        if occhi=='s': c.move_to(q*12,-46); c.line_to(q*58,-54+16*0); st(c,9,'#ffffff')
    ap=becco*20; c.move_to(-24,14); c.curve_to(-10,2,10,2,24,14); c.curve_to(14,40,6,56,0,64); c.curve_to(-6,56,-14,40,-24,14); c.close_path(); f_(c,'#2b2f3c',6)
    if ap>2: c.move_to(-16,36); c.line_to(16,36); c.line_to(0,62+ap); c.close_path(); f_(c,'#e2703a',5)
    c.move_to(-12,34); c.line_to(12,34); st(c,6,'#ff9f2e')
    if barba: c.move_to(-70,40); c.curve_to(-60,150,-20,190,0,210); c.curve_to(20,190,60,150,70,40); c.curve_to(40,76,-40,76,-70,40); c.close_path(); f_(c,'#eef1f6',8)
    c.restore()
    if grado:
        for q in(-1,1):
            c.save(); c.translate(q*128,-392); c.rotate(q*.42)
            for z in range(5): c.rectangle(-46+z*20,10,12,30+6*math.sin(t*5+z)); f_(c,'#f2b632',4)
            rr(c,-54,-20,108,36,16); f_(c,'#ffd23c',7); c.restore()
    for j in range(med):
        X=(-46,0,46)[j] if med>1 else 0; Y=-300; c.move_to(X-14,Y-40); c.line_to(X+14,Y-40); c.line_to(X+8,Y); c.line_to(X-8,Y); c.close_path(); f_(c,('#c8232f','#2f6fc0','#2f9e6f')[j],5); c.arc(X,Y+16,20,0,7); f_(c,'#ffd23c',6); txt(c,'★',X,Y+25,24,'#a8701a',f='DejaVu Sans')
    c.restore()
def corpo1(c,pelle,vest,mano='#ffffff'):
    """come corpo(), ma con il solo braccio sinistro"""
    for s in(-1,1): c.move_to(s*50,330); c.line_to(s*54,574); st(c,62); c.move_to(s*50,330); c.line_to(s*54,574); st(c,46,'#34507a'); c.save(); c.translate(s*66,618); c.scale(1.5,1.0); c.arc(0,0,38,math.pi,0); c.close_path(); c.restore(); col(c,INK); c.fill()
    rr(c,-34,-60,68,90,20); f_(c,pelle,8); c.move_to(-118,350); c.curve_to(-140,120,-130,20,-40,10); c.line_to(40,10); c.curve_to(130,20,140,120,118,350); c.close_path(); f_(c,vest,9)
    for w,k in((54,INK),(38,vest)): c.move_to(-112,70); c.curve_to(-172,170,-172,200,-152,310); st(c,w,k)
    c.arc(-152,310,27,0,7); f_(c,mano,7)
def guardia(c,x,p,s,t,saluto=1,spec=1,gx=0,occ='n',k='#27355e',pelle=SK,baffo=0,bocca=0):
    """guardia: divisa blu scura con bottoni, bombetta nera con ciuffo"""
    if saluto and spec>0: spec=-1; gx=-gx   # si saluta con la destra: per chi guarda, a sinistra
    c.save(); c.translate(x,p-640*s); c.scale(s*spec,s); corpo1(c,pelle,k) if saluto else corpo(c,pelle,k,(0,0))
    c.restore(); c.save(); c.translate(x,p-640*s); c.scale(s*spec,s)
    if saluto:   # copre il braccio di servizio e ridisegna il corpo
        pass
    for j in range(5): c.arc(0,60+j*56,10,0,7); f_(c,'#ffd23c',4)
    c.move_to(-118,300); c.line_to(118,300); st(c,30); c.move_to(-116,300); c.line_to(116,300); st(c,18,'#ffffff')
    for q in(-1,1): rr(c,q*112-34,30,68,26,12); f_(c,'#2f8f5b',6)
    dy=3*math.sin(t*3); c.save(); c.translate(0,-150+dy); testa(c,pelle,t,bocca=bocca,occhi=occ,cap=False,gx=gx)
    if baffo: c.move_to(0,42); c.curve_to(-24,20,-70,24,-92,40); c.curve_to(-70,66,-24,70,0,54); c.curve_to(24,70,70,66,92,40); c.curve_to(70,24,24,20,0,42); c.close_path(); f_(c,'#7a4a2b',6)
    c.move_to(-104,-62); c.curve_to(-104,-196,104,-196,104,-62); c.close_path(); f_(c,'#1d2130'); rr(c,-138,-80,276,26,13); f_(c,'#1d2130'); 
    c.move_to(70,-90); c.curve_to(150,-150,150,-60,120,10); c.curve_to(100,-10,84,-40,70,-90); c.close_path(); f_(c,'#3a4158',7); c.restore()
    if saluto:
        A=((112,72),(238,64),(122,-168+dy))
        for w,h in((54,INK),(38,k)): c.move_to(*A[0]); c.line_to(*A[1]); c.line_to(*A[2]); st(c,w,h)
        c.save(); c.translate(116,-176+dy); c.rotate(-.75); rr(c,-46,-15,72,30,14); f_(c,'#ffffff',7); c.restore()
    c.restore()
def invito(c,t,e,l1,l2,disegno):
    """riquadro finale: che cosa arriva, piu' «segui» piccolo"""
    p=back(e/.3); c.save(); c.translate(530,900); c.scale(p,p); c.translate(-530,-900)
    rr(c,110,560,840,760,44); f_(c,'#fff6df',14); c.save(); rr(c,136,586,788,708,26); c.clip(); disegno(c); c.restore(); rr(c,136,586,788,708,26); st(c,9); c.restore()
    titolo2(c,l1,360,92,p,l2); (rr(c,190,1344,680,84,42),f_(c,'#d8323c',8),txt(c,'segui per la prossima',530,1403,54)) if e>.35 else None
def cornice(nome,draw,vo,eff,brano,ss,tempi,KS,y=1500):
    serie.firma=lambda *a:None; _c=serie.captions; serie.captions=lambda c,G,t,x,y_,s,m,acc,ks:_c(c,G,t,520,y,s,m,acc,ks)
    monta(nome,draw,vo,eff,brano,ss,tempi,KS)
