"""«Quanto sono grandi davvero»: cinque quadri a misura vera, in fila sullo stesso pavimento. Uso: python3 misure.py s|r (voci in VOCI)"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from quadri import *
import serie
from serie import Racconto,monta
exec(open(os.path.join(_H,'misure_tempi.py')).read())      # RIGHE con i tempi veri della voce
vo=Racconto(RIGHE,v=1.16,gap=.14,coda=.9); S=vo.seg; T=vo.T; FIN=vo.dur
PAN,ZO,TD=T(5,1,.92),T(6,0,.55),T(7,1)-.2      # corsa lungo il panorama, allargo, giro in tondo
Q={'g':(.62,.53,.77),'r':(1.95,4.36,3.79),'n':(8.6,9.94,6.77),'p':(21.,24.5,7.65),'m':(50.,120.,14.)}
TELE={'g':gioconda(),'r':ronda(),'n':nozze(),'p':paradiso(),'m':mesdag()}
PAV=1235
class Cam:
    def __init__(s,cx,z,py=PAV): s.cx,s.z,s.py=cx,z,py
    def X(s,x): return 540+(x-s.cx)*s.z
def mix_(a,b,q): q=ease(q); return Cam(lerp(a.cx,b.cx,q) if abs(a.z/b.z-1)<.02 else _cx(a,b,q),math.exp(lerp(math.log(a.z),math.log(b.z),q)),lerp(a.py,b.py,q))
def _cx(a,b,q):          # zoom con punto fisso: movimento regolare
    z=math.exp(lerp(math.log(a.z),math.log(b.z),q)); w=(1/a.z-1/z)/(1/a.z-1/b.z); return lerp(a.cx,b.cx,w)
def stanza(c,k,campo=0):
    lg(c,0,0,0,k.py,(0,'#123c3a'),(.55,'#1f5a55'),(1,'#2b6f67')); c.rectangle(0,0,1080,k.py); c.fill()
    # boiserie: una riga ogni metro finché si legge
    if k.z>30:
        a=cl((k.z-30)/60); x0=math.floor(k.cx-540/k.z)-1
        for i in range(int(1080/k.z)+4): x=k.X(x0+i); c.move_to(x,0); c.line_to(x,k.py)
        col(c,'#ffffff',.045*a); c.set_line_width(max(1.5,k.z*.03)); c.stroke()
    h=max(10,min(46,.12*k.z)); c.rectangle(0,k.py-h,1080,h); col(c,'#f1e4c4'); c.fill(); c.rectangle(0,k.py-h,1080,4); col(c,'#b79f6c'); c.fill()
    lg(c,0,k.py,0,1920,(0,'#b9824a'),(.35,'#8f5d31'),(1,'#4c2f18')); c.rectangle(0,k.py,1080,1920-k.py); c.fill()
    for i in range(-14,15): c.move_to(540+i*95,k.py); c.line_to(540+i*300,1920)
    col(c,'#2a170a',.28); c.set_line_width(4); c.stroke()
    for j in range(1,7): c.rectangle(0,k.py+j*j*15,1080,3)
    col(c,'#2a170a',.22); c.fill()
def quadro(c,k,q,alza=0.,telo=0.,t=0,chiaro=1.):
    x,w,h=Q[q]; X,W,H=k.X(x),w*k.z,h*k.z
    if X>1140 or X+W<-60: return
    b=max(3,min(30,(.03 if q=='g' else .16)*k.z)); y=k.py-H-b-alza*k.z
    c.save(); c.translate(X,y)
    col(c,'#000000',.28); c.rectangle(-b+b*.5,-b+b*.7,W+2*b,H+2*b); c.fill()
    lg(c,0,-b,min(W,900),H,(0,'#f7dc8c'),(.5,'#c08a34'),(1,'#f0c866')); c.rectangle(-b,-b,W+2*b,H+2*b); c.fill(); col(c,'#5e4115'); c.set_line_width(max(1.5,b*.16)); c.rectangle(-b,-b,W+2*b,H+2*b); c.stroke(); c.rectangle(-b*.18,-b*.18,W+b*.36,H+b*.36); c.stroke()
    sf=TELE[q]; c.save(); c.rectangle(0,0,W,H); c.clip(); c.scale(W/sf.get_width(),H/sf.get_height()); c.set_source_surface(sf,0,0); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
    if telo>0:
        dy=H*(1-telo)*1.25; c.save(); c.rectangle(-b*2,-b*1.6,W+4*b,H+b*2.8); c.clip(); c.translate(0,dy); lg(c,0,0,0,H,(0,'#c8313e'),(1,'#7d1822')); c.rectangle(-b,-b*1.2,W+2*b,H+2.2*b); c.fill()
        n=26
        for i in range(n): u=W*(i+.5)/n; c.move_to(u,-b); c.curve_to(u+W*.006*math.sin(i+t*2),H*.3,u-W*.006,H*.6,u,H+b)
        col(c,'#4f0d15',.5); c.set_line_width(max(1.5,W*.006)); c.stroke(); c.restore()
    c.restore()
PELLI=['#e8b48e','#8a5a3c','#f0c8a6','#b9825a','#e2a87e']; VES=['#e8573f','#3d68a8','#d9a13b','#7a4f9a','#2f8f62','#c9456f','#4a90b8']; CAP=['#2b1c14','#4a2c1a','#c98f3c','#33241d','#8a3f1f']
def tizio(c,k,x,t,i=0,m=1.75,verso=1,passo=0.,su=0.,tel=0,sguardo=0,y=0.,felice=1):
    """persona in proporzione vera: 1,75 m; passo = velocità della camminata; su = braccia in alto"""
    X=k.X(x)
    if X<-120 or X>1200: return
    s=k.z*m/100; c.save(); c.translate(X,k.py+.10*k.z*0+max(4,.02*k.z)-y*k.z); 
    if s>.6: ell(c,0,0,30*s,4.5*s,'#1a0f06',.35)
    c.scale(s*verso,s); sk,v,h=PELLI[i%5],VES[i%7],CAP[i%5]; w=math.sin(t*passo*1.0+i)*(14 if passo else 0); L=lambda ps,lw,kk: linea(c,ps,lw,kk)
    bob=abs(math.cos(t*passo+i))*1.6 if passo else .5*math.sin(t*3+i); c.translate(0,-bob); o=INK if s>1.6 else '#241a14'
    for d,kk in((2.4,o),(0,'#2f3f66' if i%2==0 else '#4a4038')):
        L([(-3.5,-57),(-4-w*.5,-28),(-4.5-w,-3)],10+d,kk); L([(3.5,-57),(4+w*.5,-28),(4.5+w,-3)],10+d,kk)
    for q in(-1,1): c.move_to(q*4.5+q*w-4,-.5); c.curve_to(q*4.5+q*w-4,-7,q*4.5+q*w+4,-7,q*4.5+q*w+10,-.5); c.close_path(); col(c,'#1f1a22'); c.fill()
    def br(q,a):
        if a>0: p=[(q*9,-77),(q*17,-88-6*a),(q*(18+2*math.sin(t*9+q)),-88-17*a)]
        else: p=[(q*9,-77),(q*14,-65),(q*13-w*q*.4,-53)]
        for d,kk in((2.4,o),(0,cana._sc(v,.88))): L(p,6.6+d,kk)
        ell(c,*p[2],3.7,3.7,sk)
    br(-1,su)
    c.move_to(-12,-55); c.curve_to(-13,-66,-14,-80,-7,-82); c.line_to(7,-82); c.curve_to(14,-80,13,-66,12,-55); c.close_path(); lg(c,-13,-80,13,-47,(0,cana._sc(v,1.18)),(1,cana._sc(v,.72))); c.fill_preserve(); col(c,o); c.set_line_width(1.5); c.stroke()
    c.rectangle(-12,-58.5,24,4); col(c,'#3a2114'); c.fill(); c.rectangle(-2.4,-58.9,4.8,4.8); col(c,'#f2c84b'); c.fill()      # cintura
    if tel:
        for d,kk in((2.4,o),(0,cana._sc(v,.88))): L([(9,-77),(17,-78),(21,-91)],6.6+d,kk)
        rr(c,17.5,-104,8.5,14,1.6); col(c,'#0f1420'); c.fill(); rr(c,18.4,-102.8,6.7,11.4,1); col(c,'#bcd2ee'); c.fill()
    else: br(1,su)
    c.translate(0,-90.3); c.rectangle(-3,5,6,6); col(c,cana._sc(sk,.75)); c.fill(); lungo=i%5 in(1,2)
    if lungo: rr(c,-9.6,-9,19.2,21,7); col(c,cana._sc(h,.8)); c.fill()
    ell(c,0,0,8.2,9.6,o); ell(c,0,0,7.5,8.9); lg(c,-7,-8,8,8,(0,cana._sc(sk,1.1)),(1,cana._sc(sk,.8))); c.fill()
    c.move_to(-8,1); c.curve_to(-10,-14,10,-14,8,0); c.curve_to(5,-6,-3,-7,-5,-4); c.close_path(); col(c,h); c.fill()
    if s>1.1:
        gx=1.5+sguardo
        for q in(-1,1): ell(c,q*3+gx,-.4,1.75,2.1,'#ffffff'); ell(c,q*3+gx+.6,-.4-su*.6,.95,1.2,'#1a1410')
        if felice>1: ell(c,gx,5,1.9,2.3,'#7a1f2b')
        else: c.new_path(); c.arc(gx,3.2,2.6,.2,math.pi-.2); col(c,'#7a1f2b'); c.set_line_width(1.1); c.stroke()
    c.restore()
def auto(c,k,x,kk,t,v=0):
    """4,5 x 1,5 metri"""
    c.save(); c.translate(k.X(x),k.py+.09*k.z); c.scale(k.z,k.z); ell(c,2.25,0,2.4,.13,'#1a0f06',.4)
    c.move_to(.05,-.32); c.curve_to(0,-.8,.2,-.88,.75,-.93); c.curve_to(1.15,-1.45,1.5,-1.52,2.2,-1.52); c.curve_to(3.,-1.52,3.3,-1.35,3.65,-.95); c.curve_to(4.4,-.88,4.5,-.75,4.47,-.32); c.close_path(); lg(c,0,-1.5,0,-.3,(0,cana._sc(kk,1.3)),(1,cana._sc(kk,.65))); c.fill_preserve(); col(c,INK); c.set_line_width(.05); c.stroke()
    for a in(((1.0,-.94),(1.3,-1.36),(2.1,-1.4),(2.1,-.94)),((2.22,-.94),(2.22,-1.4),(3.0,-1.36),(3.38,-.94))): c.move_to(*a[0]); [c.line_to(*p) for p in a[1:]]; c.close_path(); col(c,'#bfe0ee'); c.fill()
    ell(c,.22,-.68,.13,.1,'#fff3b0'); c.rectangle(4.3,-.75,.14,.18); col(c,'#c3172d'); c.fill()
    for u in(.95,3.55): ell(c,u,-.31,.35,.35,INK); ell(c,u,-.31,.19,.19,'#cfd6de'); [linea(c,[(u,-.31),(u+.17*math.cos(t*v+g),-.31+.17*math.sin(t*v+g))],.04,'#6a7280') for g in(0,2.1,4.2)]
    c.restore()
def bus(c,k,x,kk,t,v=0):
    """12 x 3 metri"""
    c.save(); c.translate(k.X(x),k.py+.12*k.z); c.scale(k.z,k.z); ell(c,6,0,6.2,.16,'#1a0f06',.4); rr(c,.02,-3.0,11.96,2.65,.35); lg(c,0,-3,0,-.3,(0,cana._sc(kk,1.2)),(1,cana._sc(kk,.7))); c.fill_preserve(); col(c,INK); c.set_line_width(.09); c.stroke()
    for j in range(8): rr(c,.35+j*1.43,-2.6,1.2,1.0,.12); col(c,'#cfe8f2'); c.fill(); (ell(c,.95+j*1.43,-1.95,.2,.24,PELLI[j%5]),rr(c,.65+j*1.43,-1.75,.6,.16,.06),col(c,VES[j%7]),c.fill())
    c.rectangle(.05,-1.25,11.9,.2); col(c,'#fff6df'); c.fill()
    for u in(2.2,9.6): ell(c,u,-.45,.5,.5,INK); ell(c,u,-.45,.25,.25,'#cfd6de')
    ell(c,.2,-.75,.14,.14,'#fff3b0'); c.restore()
def quota(c,x0,y0,x1,y1,tx,p,s=62,lato=1,kk='#ffd23f'):
    """freccia di misura con il numero"""
    if p<=0: return
    p=out(p); mx,my=(x0+x1)/2,(y0+y1)/2; a,b=(lerp(mx,x0,p),lerp(my,y0,p)),(lerp(mx,x1,p),lerp(my,y1,p)); vert=abs(x1-x0)<2; d=(18,0) if vert else (0,18)
    for lw,k_ in((20,INK),(9,kk)): 
        linea(c,[a,b],lw,k_)
        for q in(a,b): linea(c,[(q[0]-d[0],q[1]-d[1]),(q[0]+d[0],q[1]+d[1])],lw,k_)
    font(c,'Inter ExtraBold',s); w=wid(c,tx)+s*.8; X,Y=((mx+lato*(w/2+34),my) if lato else (mx,min(y0,y1)-80)) if vert else (mx,my-s*1.1)
    X=cl(X,w/2+24,940-w/2 if not vert else 1056-w/2); c.save(); c.translate(X,Y); c.scale(p,p); rr(c,-w/2,-s*.72,w,s*1.4,s*.35); col(c,INK); c.fill(); rr(c,-w/2+6,-s*.72+6,w-12,s*1.4-12,s*.3); col(c,kk); c.fill(); txt(c,tx,0,s*.33,s,INK); c.restore()
def targa(c,a,b,p,y=300):
    if p<=.12: return
    c.save(); c.translate(500,y); c.scale(p,p); s=78; font(c,'Fraunces',s)
    while wid(c,a)>820: s-=2; font(c,'Fraunces',s)
    w=wid(c,a); font(c,'Inter',40); w=max(w,wid(c,b))+96; rr(c,-w/2,-88,w,180,18); col(c,'#1a120a'); c.fill(); rr(c,-w/2+7,-81,w-14,166,13); col(c,'#fff3d6'); c.fill(); txt(c,a,0,4,s,'#2a1a10',f='Fraunces'); txt(c,b,0,60,40,'#7a4a1c',f='Inter'); c.restore()
def campo(c,k,x,p):
    """campo da calcio visto di taglio: 105 metri"""
    if p<=0: return
    X,W=k.X(x),105*k.z*p; y=k.py+30; h=150; c.move_to(X+34,y); c.line_to(X+W-34,y); c.line_to(X+W,y+h); c.line_to(X,y+h); c.close_path(); lg(c,0,y,0,y+h,(0,'#3f9a4f'),(1,'#5cc06a')); c.fill_preserve(); col(c,'#ffffff'); c.set_line_width(6); c.stroke()
    if p>.9:
        c.move_to(X+W/2,y); c.line_to(X+W/2,y+h); c.stroke(); c.save(); c.translate(X+W/2,y+h/2); c.scale(1,.4); c.arc(0,0,78,0,7); c.restore(); c.stroke()
        for q in(0,1): 
            u=X+17 if q==0 else X+W-17; f=1 if q==0 else -1; c.move_to(u+8*f,y+36); c.line_to(u+96*f,y+36); c.line_to(u+90*f,y+112); c.line_to(u-6*f,y+112); c.stroke()
        txt(c,'campo da calcio: 105 m',X+W/2,y+h+62,46,'#ffffff',st=INK,sw=14)
def tondo(c,t,e,d):
    """dentro il panorama: il dipinto gira intorno, tu stai al centro"""
    sf=TELE['m']; H=sf.get_height(); W_=sf.get_width(); col(c,'#1c130c'); c.paint(); giro=(e*.115+.30)%1
    n=60; y0,y1=330,1190
    for j in range(n):       # cilindro visto da dentro: strisce curve
        a=lerp(-1.12,1.12,(j+.5)/n); a0,a1=lerp(-1.12,1.12,j/n),lerp(-1.12,1.12,(j+1)/n); x0,x1=540+620*math.sin(a0)/math.sin(1.12)*1.0,540+620*math.sin(a1)/math.sin(1.12)
        z=1+.34*(1-math.cos(a))/(1-math.cos(1.12)); yy0=760-(760-y0)*z; yy1=760+(y1-760)*z
        u=((giro+a/(2*math.pi))%1)*W_; s=(yy1-yy0)/H; wu=(a1-a0)/(2*math.pi)*W_
        c.save(); c.rectangle(x0-.6,yy0,x1-x0+1.4,yy1-yy0); c.clip(); c.translate(x0,yy0); c.scale((x1-x0)/wu,s); 
        c.set_source_surface(sf,-u,0); c.paint()
        if u+wu>W_: c.set_source_surface(sf,W_-u,0); c.paint()
        c.restore()
    # velo in alto (luce dal tetto) e sabbia vera in basso
    lg(c,0,0,0,420,(0,'#2a1c12'),(.55,'#4b3522'),(1,'#4b352200')); c.rectangle(0,0,1080,430); c.fill()
    c.move_to(-60,1250); c.curve_to(260,1130,820,1130,1140,1250); c.line_to(1140,1920); c.line_to(-60,1920); c.close_path(); lg(c,0,1130,0,1500,(0,'#cfae76'),(1,'#8a673a')); c.fill()
    # pedana
    ell(c,540,1360,430,120,'#1f130a'); ell(c,540,1340,430,120); lg(c,110,1220,970,1460,(0,'#a87443'),(1,'#6a4322')); c.fill()
    k=Cam(0,185,1330); tizio(c,k,0,t,0,su=1,felice=2)
    for i in range(13): a=math.pi*(i/12); x,y=540+430*math.cos(a),1340+120*math.sin(a); linea(c,[(x,y),(x,y-105)],9,'#3a2412')
    c.save(); c.translate(540,1235); c.scale(430,120); c.arc(0,0,1,0,math.pi); c.restore(); col(c,'#3a2412'); c.set_line_width(20); c.stroke(); c.save(); c.translate(540,1232); c.scale(430,120); c.arc(0,0,1,0,math.pi); c.restore(); col(c,'#c98a4a'); c.set_line_width(9); c.stroke()
K0=Cam(.62,400); KT=Cam(82,6.0,900); KR=Cam(4.05,150); KN=Cam(13.57,95); KP0=Cam(26.6,92); KP=Cam(33.25,42); KM0=Cam(60,50); KM1=Cam(160,50); KM=Cam(110,8.3,960); KF0=Cam(17,70); KF=Cam(.02,270)
def camera(t):
    a=lambda b,d:(t-b)/d
    if t<T(1,0)-.05: return Cam(.62+.10*ease(t/S[1][0]),400*(1+.05*ease(t/S[1][0])))
    if t<S[2][0]-.35: return mix_(Cam(.72,420),KT,a(T(1,0)-.05,1.0))
    if t<S[3][0]-.25: return mix_(KT,KR,a(S[2][0]-.35,.75))
    if t<S[4][0]-.25: return mix_(KR,KN,a(S[3][0]-.25,.7))
    if t<S[5][0]-.25: return mix_(KN,KP0,a(S[4][0]-.25,.6)) if t<T(4,1) else mix_(KP0,KP,a(T(4,1),.9))
    if t<PAN: return mix_(KP,KM0,a(S[5][0]-.25,.65))
    if t<ZO: return mix_(KM0,KM1,a(PAN,ZO-PAN))
    if t<S[8][0]-.1: return mix_(KM1,KM,a(ZO,.6))
    return mix_(KF0,KF,a(S[8][0]+.35,T(8,1,.55)-S[8][0]-.35))
FILA=[(-.28+j*.50+.06*math.sin(j*2.1),j) for j in range(64)]
def draw(c,t):
    if TD<=t<S[8][0]-.08: tondo(c,t,t-TD,1); return
    k=camera(t); fine=t>=S[8][0]-.1; stanza(c,k)
    tl=1-ease((t-T(5,1)+.05)/.55) if t<PAN else 0
    Q['g']=(-1.25 if fine else .62,.53,.77); quadro(c,k,'g',alza=.85 if fine else 0)
    for q in 'rnp': quadro(c,k,q)
    quadro(c,k,'m',telo=tl,t=t)
    if t<S[2][0]-.1:
        tizio(c,k,.24,t,0,verso=1,sguardo=0,felice=2 if t<.9 else 1)
        if t<T(1,0): 
            y=k.py; quota(c,k.X(1.26),y,k.X(1.26),y-.77*k.z,'77 cm',1,60)
            scritta(c,['QUANTO È GRANDE','DAVVERO?'],240,104,1,['#ffffff','#ffd23f'],x=530)
        elif t>T(1,0)+.55:
            campo(c,k,57.5,ease((t-T(1,1)+.05)/.35)); x=k.X(110); p=back((t-T(1,0)-.6)/.3); c.save(); c.translate(x,k.py-7*k.z); c.scale(p,p); txt(c,'?',0,58,160,'#ffe08a',st=INK,sw=30); c.restore()
            txt(c,'tu sei qui',k.X(.2)+90,k.py-190,54,'#ffffff',st=INK,sw=16); X=k.X(.2); linea(c,[(X+20,k.py-165),(X+4,k.py-40)],16,INK); linea(c,[(X+20,k.py-165),(X+4,k.py-40)],7,'#ffd23f'); c.new_path(); c.arc(X+3,k.py-4,24,0,7); c.set_line_width(7); c.stroke()
    elif t<S[3][0]-.1:
        x,w,h=Q['r']; gr=t-T(2,1); tg=t-T(2,2); X,Y=k.X(x),k.py-h*k.z-.16*k.z; W,H=w*k.z,h*k.z
        if gr>-.05 and tg<1.1:       # le strisce che mancano (Rijksmuseum: 64,4 a sinistra, 7 a destra, 23,3 sopra, 11,3 sotto)
            p=ease((gr+.05)/.3); cad=max(0,tg-.45); a=1-cl((cad-.12)/.3)
            for (x0,y0,ww,hh,vx,rot) in((X-.644*k.z,Y-.233*k.z,.644*k.z,H+.233*k.z,-60,-.5),(X+W,Y-.233*k.z,.07*k.z,H+.233*k.z,60,.5),(X,Y-.233*k.z,W,.233*k.z,0,.08)):
                c.push_group(); c.save(); c.translate(x0+ww/2+vx*cad*3,y0+hh/2+1500*cad*cad); c.rotate(rot*cad*2); c.scale(p,p); c.rectangle(-ww/2,-hh/2,ww,hh); lg(c,-ww/2,0,ww/2,0,(0,'#4b3a24'),(1,'#2c2115')); c.fill_preserve(); col(c,'#ffd23f',a); c.set_line_width(7); c.set_dash([20,14]); c.stroke(); c.set_dash([]); c.restore(); c.pop_group_to_source(); c.paint_with_alpha(a)
        if tg>.35:
            for q,xx in((0,1.08),(1,7.04)):
                p=back((tg-.95-.12*q)/.3)
                if p>.03: c.save(); c.translate(k.X(xx),k.py); c.scale(p,p); z=k.z; ww=.95*z; rr(c,-ww/2-14,-2.35*z,ww+28,2.35*z,8); col(c,'#f1e4c4'); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke(); rr(c,-ww/2,-2.27*z,ww,2.27*z,5); lg(c,-ww/2,0,ww/2,0,(0,'#8a5a33'),(1,'#5a371c')); c.fill(); ell(c,(ww/2-22)*(1 if q==0 else -1),-1.05*z,9,9,'#f2c84b'); c.restore()
        if -.1<tg<.5:                # forbici
            u=cl((tg+.1)/.55); xx=X-4; yy=lerp(Y-60,Y+H,u); ap=.35*abs(math.sin(t*16)); c.save(); c.translate(xx,yy); c.rotate(math.pi/2); c.scale(1.5,1.5)
            for q in(-1,1): c.save(); c.rotate(q*ap); linea(c,[(-10,0),(64,0)],13,INK); linea(c,[(-10,0),(62,0)],7,'#dfe6ee'); c.arc(-34,q*12,19,0,7); col(c,INK); c.set_line_width(14); c.stroke_preserve(); col(c,'#e23a45'); c.set_line_width(8); c.stroke(); c.restore()
            c.restore()
        tizio(c,k,5.3,t,0,passo=0,su=1 if gr<-.1 else 0,verso=-1,felice=2 if 0<tg<1.4 else 1)
        targa(c,'La Ronda di notte','Rembrandt, 1642 · Amsterdam',back((t-S[2][0]-.25)/.25))
        if t<T(2,1)-.05: quota(c,k.X(1.35),k.py,k.X(1.35),k.py-3.79*k.z,'3,79 m',(t-T(2,0,.62))/.3,58,0)
    elif t<S[4][0]-.1:
        u=t-T(3,1); 
        for j,(xx,kk) in enumerate(((8.72,'#e23a45'),(13.95,'#3f7fc4'))):
            q=out((u+.15-.12*j)/.55); 
            if q>0: auto(c,k,lerp(xx+13,xx,q),kk,t,-18*(1-q))
        q_=ease((t-S[3][0]+.1)/.7); tizio(c,k,lerp(5.3,13.58,q_),t,0,passo=18 if q_<1 else 0,su=1 if u>0 else 0,felice=2)
        targa(c,'Le nozze di Cana','Veronese, 1563 · Louvre, Parigi',back((t-S[3][0]-.25)/.25)); quota(c,k.X(8.6),k.py-7.25*k.z,k.X(18.54),k.py-7.25*k.z,'9,94 m',(t-T(3,0,.6))/.3,58)
    elif t<S[5][0]-.1:
        u=t-T(4,2)
        for j,(xx,kk) in enumerate(((21.1,'#f28c3a'),(33.4,'#2f9e6f'))):
            q=out((u+.2-.12*j)/.6)
            if q>0: bus(c,k,lerp(xx+27,xx,q),kk,t)
        q_=ease((t-S[4][0]+.1)/.7); w_=ease((t-T(4,1))/.8); tizio(c,k,lerp(lerp(13.58,24.2,q_),33.25,w_),t,0,passo=18 if q_<1 or 0<w_<1 else 0,su=1 if q_==1 and w_ in(0,1) else 0,felice=2)
        targa(c,'Il Paradiso','Tintoretto · Palazzo Ducale, Venezia',back((t-S[4][0]-.25)/.25)); quota(c,k.X(21),k.py-8.4*k.z,k.X(45.5),k.py-8.4*k.z,'24,5 m',(t-T(4,1,.45))/.3,58)
    elif not fine:
        if t<ZO:
            p=ease((t-PAN)/(ZO-PAN)); q_=ease((t-S[5][0]+.1)/.8); x=lerp(33.25,k.cx,q_); tizio(c,k,x-1.0*q_,t,0,verso=1,passo=17 if p>0 or q_<1 else 0,su=1 if T(5,1)<t<PAN else 0,felice=2)
            if t>PAN:
                txt(c,f'{int(round(120*p))} m',520,330,170,'#ffd23f',st=INK,sw=36)
            else: targa(c,'Panorama Mesdag','H. W. Mesdag, 1881 · L’Aia, Paesi Bassi',back((t-T(5,1)-.1)/.25))
        else:
            e=t-ZO; campo(c,k,57.5,ease((e-.35)/.3)); quota(c,k.X(50),k.py-14*k.z-50,k.X(170),k.py-14*k.z-50,'120 metri',(e-.5)/.3,56)
    else:
        for x,j in reversed(FILA): tizio(c,k,x,t*(1+.1*(j%3)),j+1,m=1.62+.05*(j%5),verso=-1,tel=1 if j<14 or j%3==0 else 0,passo=0)
        if t>T(8,1,.55): 
            c.save(); X=k.X(-.985); c.translate(X,k.py-(.85+.40)*k.z); c.scale(1,1.3); c.arc(0,0,135*back((t-T(8,1,.55))/.3)*1.1,0,7); c.restore(); c.set_line_width(24); col(c,INK); c.stroke_preserve(); c.set_line_width(12); col(c,'#ffd23f'); c.stroke()
eff=[(0,'pop'),(T(0,1),'ding'),(T(1,0),'whoosh'),(T(1,0)+.6,'thud'),(S[2][0]-.35,'whoosh'),(T(2,0,.62),'pop'),(T(2,1),'pop'),(T(2,2)-.05,'tick'),(T(2,2)+.15,'tick'),(T(2,2)+.35,'tick'),(T(2,2)+.85,'thud'),(T(2,2)+1.1,'pop'),(S[3][0]-.2,'whoosh'),(T(3,1)-.1,'whoosh'),(T(3,1)+.45,'thud'),(S[4][0]-.2,'whoosh'),(T(4,2)-.15,'whoosh'),(T(4,2)+.45,'thud'),(S[5][0]-.25,'whoosh'),(T(5,1),'whoosh'),(PAN,'whoosh'),(ZO,'whoosh'),(ZO+.55,'ding'),(TD-.1,'whoosh'),(S[8][0]+.3,'whoosh'),(T(8,1,.55),'ding')]
KS={'gioconda','cintura','calcio','metri','quattro','dieci','tagliata','ventiquattro','centoventi','automobili','autobus','piccola','mare','fila','porte'}
_f=serie.firma; serie.firma=lambda c,W,x,y,*a:_f(c,W,60,110)
if __name__=='__main__':
    monta('misure',draw,vo,eff,'Little Samba',4,[0.02,T(0,1,.6),T(1,0,.8),T(2,0,.8),T(2,1,.8),T(2,2,.25),T(2,2,.95),T(3,1,.8),T(4,1,.3),T(4,2,.9),T(5,0,.6),T(5,1,.8),(PAN+ZO)/2,TD-.1,T(7,1,.7),T(7,2,.7),T(8,0,.6),FIN-.2],KS)
