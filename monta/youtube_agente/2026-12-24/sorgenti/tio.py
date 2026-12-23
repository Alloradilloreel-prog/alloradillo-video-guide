"""«Il tronco che fa i regali»: Tió de Nadal, Catalogna. Uso: VOCI=/home/claude/lav/v python3 tio.py s|r"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..','posti_impossibili'))
from serie import *
F=VOCI+'/tio/narr.flac'
vo=Racconto([
 (F,[(.02,2.31,"In Catalogna, la vigilia di Natale,"),(2.55,4.50,"prendono a bastonate un tronco."),(4.98,5.90,"Con il cappello.")]),
 (F,[(6.60,9.12,"E dire che fino a ieri lo trattavano benissimo!"),(9.64,11.52,"Arriva in casa a inizio dicembre,"),(11.76,13.11,"e gli mettono la coperta…"),(13.38,14.54,"così non prende freddo.")]),
 (F,[(15.22,17.09,"Ogni sera gli danno da mangiare:"),(17.44,19.34,"bucce, pane, biscotti.")]),
 (F,[(22.33,23.62,"Poi arriva la vigilia."),(23.93,25.46,"E i bambini tornano…"),(25.62,26.48,"col bastone.")]),
 (F,[(26.95,28.55,"Gli cantano una canzone,"),(28.69,29.75,"lo bastonano,"),(29.84,31.10,"e alzano la coperta.")]),
 (F,[(31.58,32.16,"Sotto…"),(32.34,33.32,"ci sono i regali!"),(33.80,34.92,"E come li ha fatti?"),(35.19,35.48,"Be'."),(35.83,37.27,"Ha mangiato per settimane.")]),
 (F,[(37.94,38.78,"E l'anno dopo?"),(39.18,40.45,"Di nuovo la coperta."),(40.96,42.73,"E lui… ci casca sempre.")])],v=1.10,gap=.2,coda=.6)
S=vo.seg; T=vo.T
def stanza(c,t,notte=0,albero=1):
    grad(c,0,1240,('#8f3a35','#b5523f','#c96a4c') if not notte else ('#1f2647','#2f3663','#3d4273'))
    for x in range(-40,1100,120): col(c,'#ffffff',.05); c.rectangle(x,0,58,1240); c.fill()
    # finestra con neve
    c.save(); c.translate(250,650); rr(c,-150,-170,300,340,16); col(c,'#22315e'); c.fill_preserve(); c.save(); c.clip()
    col(c,'#dfe9f7'); c.arc(-40,250,170,0,7); c.fill(); c.new_path(); c.arc(130,260,160,0,7); c.fill()
    for n in range(16): c.new_sub_path(); c.arc((n*67)%300-150+10*math.sin(t+n),(n*83+t*70)%360-180,6,0,7)
    col(c,'#ffffff'); c.fill(); c.restore(); rr(c,-150,-170,300,340,16); st(c,26,'#6b3d26'); c.move_to(0,-170); c.line_to(0,170); c.move_to(-150,0); c.line_to(150,0); st(c,16,'#6b3d26'); c.restore()
    if albero:
        c.save(); c.translate(860,1240); col(c,'#6b3d26'); c.rectangle(-24,-70,48,70); c.fill_preserve(); st(c,8)
        for y,w in((-60,190),(-190,155),(-310,115)): c.move_to(-w,y); c.line_to(0,y-230); c.line_to(w,y); c.close_path(); col(c,'#2f7d57' if not notte else '#24594b'); c.fill_preserve(); st(c,10)
        for n,(x,y) in enumerate(((-110,-90),(10,-110),(100,-85),(-60,-220),(60,-230),(-20,-340),(36,-390))):
            a=.55+.45*math.sin(t*4+n*1.7); c.arc(x,y,26,0,7); col(c,'#ffe27a',.25*a); c.fill(); c.arc(x,y,14,0,7); col(c,('#f7c948','#e23a45','#6fc3e8')[n%3]); c.fill_preserve(); st(c,5)
        stella(c,0,-548,44,'#f7c948'); c.restore()
    col(c,'#a8683d' if not notte else '#4a3a55'); c.rectangle(-50,1240,1200,800); c.fill(); c.move_to(-50,1240); c.line_to(1150,1240); st(c,9)
    for j in range(1,6): c.move_to(-50,1240+j*j*22); c.line_to(1150,1240+j*j*22); col(c,INK,.18); c.set_line_width(6); c.stroke()
    c.save(); c.translate(540,1420); c.scale(1,.24); c.arc(0,0,500,0,7); c.restore(); col(c,'#e9c48a' if not notte else '#6d5f86'); c.fill_preserve(); st(c,8)
def stella(c,x,y,r,k):
    for i in range(10): a=-math.pi/2+i*math.pi/5; q=r if i%2==0 else r*.45; (c.move_to if i==0 else c.line_to)(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path(); col(c,k); c.fill_preserve(); st(c,7)
def coperta(c,p,g,t):
    """p=1 posata; p<1 scende dall'alto"""
    dy=-(1-p)*620; c.save(); c.translate(30,dy); w=30*math.sin(t*9)*(1-p)
    c.move_to(0,-122*g); c.curve_to(120,-150*g,280,-120*g,372,-60*g); c.curve_to(404,40,400,120,392+w,190); 
    for k in range(6): x=392-k*66; c.curve_to(x-16+w,212,x-48+w,212,x-66+w,184)
    c.curve_to(-26,90,-24,-40,0,-122*g); c.close_path(); col(c,'#3f8f8a'); c.fill_preserve(); c.save(); c.clip()
    for k in range(6): c.move_to(20+k*72,-220); c.line_to(-10+k*72,230); col(c,'#f3e3b8'); c.set_line_width(14); c.stroke()
    for k in range(5): c.move_to(-60,-90+k*70); c.line_to(440,-60+k*70); col(c,'#e0633f',.85); c.set_line_width(14); c.stroke()
    c.restore(); c.move_to(0,-122*g); c.curve_to(120,-150*g,280,-120*g,372,-60*g); c.curve_to(404,40,400,120,392+w,190)
    for k in range(6): x=392-k*66; c.curve_to(x-16+w,212,x-48+w,212,x-66+w,184)
    c.curve_to(-26,90,-24,-40,0,-122*g); c.close_path(); st(c,10); c.restore()
def tronco(c,x,y,s,t,um='f',cop=None,g=1.,sq=0,gx=0,gy=0,rosso=0,regali=0):
    """um: f felice, o occhioni sorriso, p preoccupato, m mastica, x colpito, s sollevato"""
    c.save(); c.translate(x,y); c.scale(s*(1+.10*sq),s*(1-.12*sq)); c.rotate(.02*math.sin(t*3))
    c.save(); c.scale(1,.2); c.arc(110,1010,330,0,7); c.restore(); col(c,INK,.22); c.fill()
    for q in(-70,40): c.move_to(-60+q*.9,70); c.line_to(-80+q*1.5,200); st(c,46); c.move_to(-60+q*.9,70); c.line_to(-80+q*1.5,200); st(c,28,'#8a5a33')
    # corpo
    def b(): c.move_to(-60,-124); c.curve_to(110,-135*g,250,-105*g,360,-50*g); c.curve_to(410,10,410,130,360,190); c.curve_to(240,200*(.9+.1*g),90,170,-60,124); c.close_path()
    b(); col(c,'#9a6638'); c.fill_preserve(); c.save(); c.clip()
    for k in range(5): c.move_to(0,-90+k*52); c.curve_to(120,-100+k*58,250,-60+k*56,390,-20+k*48); col(c,'#6f4524'); c.set_line_width(9); c.stroke()
    col(c,'#6f4524',.35); c.rectangle(-60,90,480,160); c.fill(); c.restore(); b(); st(c,11)
    if regali: pass
    if cop is not None and cop>0: coperta(c,cop,g,t)
    # faccia: taglio del tronco
    c.save(); c.translate(-70,0); c.arc(0,0,128,0,7); col(c,'#e9c08a'); c.fill_preserve(); st(c,12); c.arc(0,0,106,0,7); col(c,'#c9955a'); c.set_line_width(6); c.stroke()
    if rosso:
        for q in(-1,1): c.arc(q*66,26,24,0,7); col(c,'#e8605c',.75*rosso); c.fill()
    for q in(-1,1):
        if um=='f' : c.arc(q*42,-10,19,math.pi*1.1,math.pi*1.9); st(c,9); continue
        if um=='x': c.move_to(q*42-15,-30); c.line_to(q*42+15,-4); c.move_to(q*42+15,-30); c.line_to(q*42-15,-4); st(c,9); continue
        r=30 if um=='p' else 25; c.arc(q*42,-18,r,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,7); c.arc(q*42+gx*12,-18+gy*12,9 if um=='p' else 12,0,7); col(c,INK); c.fill()
        if um=='p': c.move_to(q*20,-68); c.line_to(q*66,-54); st(c,9)
    c.arc(0,14,16,0,7); col(c,'#d0453b'); c.fill_preserve(); st(c,7)
    if um in 'fos': c.arc(0,30,44,.25,math.pi-.25); st(c,9)
    elif um=='m': c.save(); c.translate(0,58); c.scale(1.3,.45+.5*abs(math.sin(t*11))); c.arc(0,0,24,0,7); c.restore(); col(c,'#7a1f2b'); c.fill_preserve(); st(c,7)
    elif um=='p': c.move_to(-34,66); c.curve_to(-14,50,-10,76,8,62); c.curve_to(18,54,24,72,36,62); st(c,8)
    else: c.arc(0,64,20,0,7); col(c,'#7a1f2b'); c.fill_preserve(); st(c,7)
    # barretina
    c.move_to(-104,-74); c.curve_to(-96,-190,-10,-232,60,-206); c.curve_to(130,-196,166,-140,158,-92); c.curve_to(132,-126,108,-126,98,-78); c.close_path(); col(c,'#d3322f'); c.fill_preserve(); st(c,11)
    c.move_to(-110,-72); c.curve_to(-50,-112,50,-112,106,-72); st(c,40); c.move_to(-110,-72); c.curve_to(-50,-112,50,-112,106,-72); st(c,22,'#2a2430'); c.restore(); c.restore()
def mano(q,a): x1=q*(112+60+40*a); return x1+q*20*a-q*20*(1-a),70+130-150*a+110-210*a
KID=[('#3b6db3','#5a3420'),('#e0a02f','#1f1a1a'),('#2f8f6b','#b5642c')]
def bimbo(c,x,piedi,s,t,n,br=(.1,.1),st_=None,**k):
    """st_=(lato, angolo) bastone in mano"""
    v,h=KID[n%3]
    if n==1:
        def dietro(c): 
            for q in(-1,1): c.arc(q*138,-6,44,0,7); col(c,h); c.fill_preserve(); st(c,9)
        sulla_testa(c,x,piedi,s,dietro,t=t)
    if st_:
        q,ang=st_; mx,my=mano(q,br[0 if q<0 else 1]); c.save(); c.translate(x,piedi-640*s); c.scale(s,s); c.translate(mx,my); c.rotate(ang); 
        for lw,kk in((44,INK),(26,'#c98a4a')): c.move_to(0,60); c.line_to(0,-330); st(c,lw,kk)
        c.restore()
    persona(c,x,piedi,s,t,v,br,cap=False,**k)
    def cap(c): c.move_to(-120,-20); c.curve_to(-136,-170,136,-170,120,-20); c.curve_to(80,-84,30,-96,-10,-84); c.curve_to(-50,-96,-96,-70,-120,-20); c.close_path(); col(c,h); c.fill_preserve(); st(c,9)
    sulla_testa(c,x,piedi,s,cap,t=t)
def pacco(c,x,y,s,k,kn,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-60,-90,120,90,10); col(c,k); c.fill_preserve(); st(c,9); c.rectangle(-12,-90,24,90); col(c,kn); c.fill(); rr(c,-70,-112,140,34,8); col(c,k); c.fill_preserve(); st(c,9); c.rectangle(-12,-112,24,34); col(c,kn); c.fill()
    for q in(-1,1): c.save(); c.translate(q*26,-128); c.rotate(q*.5); c.scale(1.4,.9); c.arc(0,0,19,0,7); c.restore(); col(c,kn); c.fill_preserve(); st(c,7)
    c.restore()
PK=[('#e23a45','#ffe27a'),('#3fa7d6','#ffffff'),('#8a5bd1','#f7c948'),('#2f9e6f','#ffffff'),('#f28c3a','#fff6df')]
def cibo(c,k,x,y,s,r):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    if k==0: c.arc(0,0,50,.2,3.6); st(c,44); c.arc(0,0,50,.2,3.6); st(c,26,'#f28c3a')
    if k==1: rr(c,-62,-40,124,80,34); col(c,'#d99a4e'); c.fill_preserve(); st(c,9); [(c.move_to(q-10,-24),c.line_to(q+10,12),st(c,8,'#f6dca6')) for q in(-30,0,30)]
    if k==2:
        c.arc(0,0,48,0,7); col(c,'#c98a4a'); c.fill_preserve(); st(c,9)
        for a,b in((-18,-14),(16,-20),(4,14),(-22,18),(26,12)): c.arc(a,b,7,0,7); col(c,'#4a2a1a'); c.fill()
    c.restore()
def calend(c,x,y,n,p,m='DICEMBRE',s=1.):
    if p<=0: return
    c.save(); c.translate(x,y); c.scale(p*s,p*s); c.rotate(-.05); rr(c,-125,-130,250,260,20); col(c,'#fffaf0'); c.fill_preserve(); st(c,10); rr(c,-125,-130,250,74,20); col(c,'#d3322f'); c.fill_preserve(); st(c,10); txt(c,m,0,-80,36); txt(c,n,0,88,140,INK); c.restore()
def cuore(c,x,y,s,a): c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,30); c.curve_to(-60,-14,-34,-56,0,-24); c.curve_to(34,-56,60,-14,0,30); c.close_path(); col(c,'#ff6f7d',a); c.fill_preserve(); c.set_line_width(7); col(c,INK,a); c.stroke(); c.restore()
def cuori(c,x,y,t,n=4):
    for i in range(n): u=(t*.6+i/n)%1; cuore(c,x+math.sin(u*6+i*2)*50+(i-1.5)*46,y-u*240,1.1,1-u)
def nota(c,x,y,s,a):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.rotate(-.3); c.scale(1.3,1); c.arc(0,0,20,0,7); c.restore(); col(c,'#ffe27a',a); c.fill(); c.move_to(22,-4); c.line_to(22,-90); c.line_to(58,-70); c.set_line_width(11); col(c,'#ffe27a',a); c.stroke(); c.restore()
def botta(c,x,y,u,tx='TOC!',s=1.):
    if 0<=u<.42:
        p=back(u/.14)*s; c.save(); c.translate(x,y); c.scale(p,p); c.rotate(-.12)
        for i in range(20): a=i*math.pi/10; r=150 if i%2 else 95; (c.move_to if i==0 else c.line_to)(r*1.3*math.cos(a),r*math.sin(a))
        c.close_path(); col(c,'#ffe27a'); c.fill_preserve(); st(c,10); txt(c,tx,0,24,78,'#d3322f'); c.restore()
PER=.62
def colpi(t,fase=0):
    """ritorna quota di discesa 0..1 e tempo dall'impatto"""
    f=((t+fase)%PER)/PER
    if f<.55: return 1-ease(f/.55),(f+1-.72)*PER
    if f<.72: return ease((f-.55)/.17),9
    return 1,(f-.72)*PER
def scena_botte(c,t,cop=1,notte=0,um=None,quiete=0):
    d0,u0=colpi(t,.12); d1,u1=colpi(t,.12+PER/2)
    if quiete: d0=d1=0; u0=u1=9
    u=min(u0,u1)
    tronco(c,500,1270,1.16,t,um or ('x' if u<.16 else 'p'),cop,1.12,sq=max(0,1-u/.16),gx=0,gy=-1)
    bimbo(c,175,1500,.55,t,0,(.1,lerp(1.05,.35,d0)),(1,lerp(-.25,1.15,d0)),bocca=.7,occhi='n',gx=1)
    bimbo(c,935,1500,.55,t,1,(lerp(1.05,.35,d1),.1),(-1,lerp(.25,-1.15,d1)),bocca=.7,occhi='n',gx=-1)
    botta(c,350,985,u0,'TOC!',.72); botta(c,720,1070,u1,'TOC!',.72)
def luce(c,t,q):
    c.save(); c.translate(760,1330)
    for k in range(14): a=k*math.pi/7+t; c.move_to(0,0); c.line_to(430*math.cos(a),430*math.sin(a)); c.line_to(430*math.cos(a+.2),430*math.sin(a+.2)); c.close_path()
    col(c,'#ffe27a',.6*q); c.fill(); c.restore()
def draw(c,t):
    i=max(j for j in range(7) if t>=S[j][0]-(.10 if j else 1)); e=t-S[i][0]+(.10 if i else 0)
    if i==0:
        z=ease((t-T(0,2)+.12)/.3); 
        if z: c.translate(540,900); c.scale(1+.75*z,1+.75*z); c.translate(-lerp(540,480,z),-lerp(900,1150,z))
        stanza(c,t); scena_botte(c,t,1,um='o' if z>.3 else None,quiete=z>.05)
        if z>.6: c.save(); c.translate(440,1078); c.scale(1.35,.9); c.arc(0,0,150,0,7*min(1,(z-.6)/.4)); c.restore(); st(c,12,'#ffe27a')
        if z<.1: txt(c,'PRENDONO A BASTONATE',520,310,65,st=INK,sw=26); txt(c,'UN TRONCO DI NATALE',520,400,68,'#ffe08a',st=INK,sw=26)
    if i==1:
        entra(c,e); stanza(c,t); p=ease((t-T(1,2,.1))/.7); arr=T(1,1)
        if t<arr:
            tronco(c,470,1280,1.2,t,'f',1,1.); bimbo(c,880,1500,.55,t,1,(.75,.1),bocca=-2,occhi='f'); bimbo(c,150,1500,.55,t,0,(.1,.75),bocca=-2,occhi='f'); cuori(c,440,1030,t,5)
        else:
            x=lerp(-500,470,out((t-arr)/.7)); tronco(c,x,1280-abs(math.sin((t-arr)*12))*26*(t-arr<.7),1.2,t,'f' if p>.8 else 'o',p if p>0 else None,1.,gx=.2,gy=-.8 if 0<p<1 else 0)
            calend(c,560,610,'8',back((t-arr-.15)/.3) if t>arr+.15 else 0)
            if t>arr+.5: q=back((t-arr-.5)/.25); c.save(); c.translate(500,370); c.scale(q,q); txt(c,'si chiama «Tió de Nadal»',0,0,68,'#ffe08a',st=INK,sw=26); c.restore()
            if p>.9: cuori(c,430,1040,t,4)
            bimbo(c,900,1500,.55,t,1,(.8 if 0<p<1 or p==0 and t>T(1,2)-.1 else .3,.1),bocca=-2,occhi='n',gx=-1)
    if i==2:
        entra(c,e); stanza(c,t,1); g=1+.30*cl((t-T(2,0))/(S[2][1]-T(2,0)))
        tronco(c,430,1280,1.25,t,'m' if t>T(2,0,.6) else 'o',1,g,gx=-.3)
        bimbo(c,900,1500,.62,t,2,(.6,.1),bocca=-2,occhi='n',gx=-1)
        c.save(); c.translate(776,1150); c.scale(1,.26); c.arc(0,0,98,0,7); c.restore(); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
        # il cibo vola in bocca, uno per parola
        for k,q in enumerate((.02,.36,.66)):
            u=(t-T(2,1,q)+.25)/.55
            if u<0: cibo(c,k,776+(k-1)*6,1108-k*74,.92,.12*(k-1))
            elif u<1: v=ease(u); cibo(c,k,lerp(770,345,v),lerp(1130-k*96,1345,v)-240*math.sin(v*math.pi)*(1-.3*k),lerp(1.05,.55,v),v*5)
        for k in range(3):
            u=t-T(2,1,(.02,.36,.66)[k])-.3
            if 0<u<.5: p=back(u/.15); c.save(); c.translate(230+k*150,960+((k%2)*50)); c.scale(p,p); txt(c,'GNAM',0,0,66,'#ffffff',st=INK,sw=20); c.restore()
    if i==3:
        entra(c,e); stanza(c,t,1); on=T(3,1); b=T(3,2)
        # porta che si apre
        o=ease((t-on)/.45); c.rectangle(610,690,330,550); col(c,'#ffd98a' if o>0 else '#4a2f25'); c.fill_preserve(); st(c,14)
        if o>0:
            c.move_to(610,1240); c.line_to(940,1240); c.line_to(1120,1800); c.line_to(260,1800); c.close_path(); col(c,'#ffd98a',.30*o); c.fill()
            c.save(); c.rectangle(610,690,330,550); c.clip()
            for n,x in enumerate((695,850)):
                h=ease((t-b+.05)/.22); s_=.42 if n<2 else .36; q=1 if n!=1 else -1
                c.push_group(); bimbo(c,x,1240,s_,t,n,(.1,lerp(.1,1.1,h)) if q>0 else (lerp(.1,1.1,h),.1),(q,q*lerp(2.6,-.2,h))); g_=c.pop_group(); col(c,'#20182b'); c.mask(g_)
                for w in(-1,1): c.arc(x+w*18,1240-(640+158)*s_,8,0,7); col(c,'#ffffff'); c.fill()
            c.restore()
        c.save(); c.translate(610,0); c.scale(1-.82*o,1); c.rectangle(0,690,330,550); col(c,'#7a4a2b'); c.fill_preserve(); st(c,14); c.arc(290,980,15,0,7); col(c,'#f7c948'); c.fill_preserve(); st(c,6); c.restore()
        tronco(c,300,1340,1.12,t,'f' if t<on+.1 else 'o' if t<b else 'p',1,1.3,gx=1,gy=-.4)
        if t<on+.5: calend(c,775,560,'24',back(e/.3))
        if t>b+.1: 
            c.save(); c.translate(95,1130+8*math.sin(t*12)); c.move_to(0,-34); c.curve_to(30,8,20,30,0,30); c.curve_to(-20,30,-30,8,0,-34); c.close_path(); col(c,'#8fd0f0'); c.fill_preserve(); st(c,6); c.restore()
            p=back((t-b-.1)/.2); c.save(); c.translate(540,470); c.scale(p,p); txt(c,'AH.',0,0,170,'#ffe08a',st=INK,sw=38); c.restore()
    if i==4:
        entra(c,e); stanza(c,t); b=T(4,1); l=T(4,2,.25)
        if t<b:
            tronco(c,480,1270,1.16,t,'o',1,1.3,gx=math.sin(t*4)); w=.35+.2*math.sin(t*9)
            bimbo(c,160,1500,.55,t,0,(.1,w),(1,.15*math.sin(t*9)),bocca=.35+.35*abs(math.sin(t*8)),occhi='f'); bimbo(c,935,1500,.55,t,1,(w,.1),(-1,.15*math.sin(t*9)),bocca=.35+.35*abs(math.sin(t*8+1)),occhi='f')
            for n in range(6): u=(t*.7+n/6)%1; nota(c,140+n*160+20*math.sin(t*3+n),1010-u*420,1.1,1-u)
        elif t<l: scena_botte(c,t)
        else:
            q=ease((t-l)/.45); 
            luce(c,t,q); tronco(c,470,1270,1.16,t,'x' if q<.4 else 's',1-.46*q,1.3); bimbo(c,935,1500,.55,t,1,(lerp(.4,1.,q),.1),bocca=.6,occhi='g',gx=-1,gy=.6); bimbo(c,130,1500,.55,t,0,(.1,.3),bocca=.6,occhi='g',gx=1,gy=.3)
    if i==5:
        entra(c,e); stanza(c,t); r=T(5,1); d=T(5,2); m=T(5,4)
        z=ease((t-d)/.35)*(1-ease((t-m+.1)/.3)); 
        if z: c.translate(540,900); c.scale(1+.7*z,1+.7*z); c.translate(-lerp(540,380,z),-lerp(900,1130,z))
        if t<r+.3: luce(c,t,1)
        su=ease((t-r+.2)/.35)
        tronco(c,430,1230,1.12,t,'s' if t<d else 'o' if t<T(5,3) else 'f',.54-1.6*su if su<1 else None,lerp(1.3,1.,ease((t-r)/.5)),gx=-1 if t>d+.5 else 1,gy=-.7,rosso=cl((t-d)/.4))
        for n,(x,y,s_) in enumerate(((770,1475,1.25),(930,1470,1.05),(610,1480,1.),(845,1372,1.05),(700,1352,.9))):
            u=(t-r-n*.11+.15)/.35
            if u>0: v=cl(u); pacco(c,lerp(720,x,v),lerp(1380,y,v)-170*math.sin(v*math.pi),s_*back(u),*PK[n],r=(1-v)*2)
        if r-.05<t<d: p=back((t-r+.05)/.2); c.save(); c.translate(730,1010); c.rotate(.08); c.scale(p,p); txt(c,'PLOP! PLOP!',0,0,88,'#ffe08a',st=INK,sw=26); c.restore()
        if t>m-.05:
            for k in range(3):
                p=back((t-m-k*.16)/.25) if t>m+k*.16 else 0
                if p>0: c.save(); c.translate(200+k*165,390); c.scale(p,p); cibo(c,k,0,0,1.15,.3*k); c.restore()
            if t>m+.6: 
                p=back((t-m-.6)/.25); c.save(); c.translate(690,390); c.scale(p,p); c.move_to(-50,0); c.line_to(30,0); c.move_to(4,-28); c.line_to(34,0); c.line_to(4,28); st(c,34); c.move_to(-50,0); c.line_to(30,0); c.move_to(4,-28); c.line_to(34,0); c.line_to(4,28); st(c,16,'#ffe27a'); pacco(c,150,52,1.05,*PK[0]); c.restore()
    if i==6:
        entra(c,e); stanza(c,t); p=ease((t-T(6,1))/.6); f=T(6,2,.55)
        calend(c,590,560,'8',back(e/.3),s=.95); txt(c,'UN ANNO DOPO',500,340,76,'#ffe08a',st=INK,sw=24)
        tronco(c,440,1280,1.2,t,'f' if p>.8 else 'o',p if p>0 else None,1.,gy=-.8 if 0<p<1 else 0); 
        if p>.9: cuori(c,410,1040,t,5)
        bimbo(c,900,1500,.62,t,1,(.7 if p<1 else .15,lerp(.05,.95,ease((t-f+.2)/.35))),(1,lerp(2.4,-.12,ease((t-f+.2)/.35))) if t>f-.25 else None,bocca=-2,occhi='n' if t<f else 'f',gx=-1)
eff=[(0,'pop')]+[(k*PER/2+.72*PER-.12+.0,'thud') for k in range(-1,int(T(0,2)/(PER/2))-1) if k*PER/2+.72*PER-.12>0]+[(T(0,2)-.1,'whoosh'),(T(0,2)+.25,'ding'),(S[1][0],'whoosh'),(T(1,1),'whoosh'),(T(1,1)+.3,'pop'),(T(1,2,.6),'whoosh'),(T(1,3),'ding'),(S[2][0],'whoosh')]+[(T(2,1,q)+.3,'gulp') for q in(.02,.36,.66)]+[(S[3][0],'whoosh'),(T(3,1),'boing'),(T(3,2)+.05,'thud'),(S[4][0],'whoosh'),(T(4,1)+.1,'thud'),(T(4,1)+.42,'thud'),(T(4,2,.25),'whoosh')]+[(T(5,1)-.1+n*.11,'pop') for n in range(5)]+[(T(5,2),'whoosh'),(T(5,3),'tick'),(T(5,4),'pop'),(T(5,4)+.6,'ding'),(S[6][0],'whoosh'),(T(6,1)+.1,'whoosh'),(T(6,2,.5),'boing')]
KS={'bastonate','tronco','cappello','coperta','freddo','bucce','pane','biscotti','bastone','regali','settimane','sempre','benissimo','canzone'}
if __name__=='__main__':
    monta('tio',draw,vo,eff,'Little Samba',4,[0.02,.5,T(0,2,.7),T(1,0,.6),T(1,1,.7),T(1,2,.6),T(1,3,.7),T(2,0,.7),T(2,1,.3),T(2,1,.8),T(3,0,.5),T(3,1,.6),T(3,2,.8),T(4,0,.6),T(4,1,.6),T(4,2,.8),T(5,1,.8),T(5,2,.8),T(5,3,.9),T(5,4,.9),T(6,0,.6),T(6,1,.6),T(6,2,.3),vo.dur-.1],KS)
