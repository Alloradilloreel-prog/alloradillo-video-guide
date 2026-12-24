"""I cinque quadri a misura vera, ridisegnati da noi (opere di pubblico dominio). 1 unità = 1 metro, S = pixel per metro."""
import sys,os
_Q=os.path.dirname(os.path.abspath(__file__))
sys.path[:0]=[os.path.join(_Q,'..','..','2026-12-23','sorgenti'),os.path.join(_Q,'..','..','..','motore_short')]
from kit import *
import cana
def tela(w,h,s): sf=C.ImageSurface(C.FORMAT_ARGB32,int(w*s),int(h*s)); c=C.Context(sf); c.scale(s,s); return sf,c
def nozze(s=100):
    sf,c=tela(9.94,6.77,s); c.scale(9.94/cana.FW,6.77/cana.FH); cana.architettura(c)
    cana.gente(c,0,'n',0,lambda x:0,0,None); cana.musici(c,0,'n',1,0); cana.nobile_x=0; return sf
def gioconda(s=700):
    sf,c=tela(.53,.77,s); c.save(); c.translate(.265,.385); c.scale(.53/120,.77/168); cana.lisa(c,0,0,1,0); c.restore(); return sf
def ronda(s=180):
    sf,c=tela(4.36,3.79,s); c.scale(.01,.01); W,H=436,379          # centimetri
    lg(c,0,0,W,H,(0,'#1d1710'),(.5,'#33281a'),(1,'#120d08')); c.paint()
    # arco e gradini
    c.move_to(120,250); c.line_to(120,110); c.curve_to(120,20,300,20,300,110); c.line_to(300,250); c.close_path(); lg(c,120,30,300,250,(0,'#0d0a07'),(1,'#241b11')); c.fill()
    c.move_to(108,250); c.line_to(108,108); c.curve_to(108,2,312,2,312,108); c.line_to(312,250); c.set_line_width(12); col(c,'#4b3c27'); c.stroke()
    lg(c,0,300,0,H,(0,'#3f3120'),(1,'#6b5535')); c.rectangle(0,318,W,70); c.fill()
    rg(c,150,190,150,(0,'#ffdf8acc'),(1,'#ffdf8a00')); c.paint(); rg(c,250,230,150,(0,'#ffd98a77'),(1,'#ffd98a00')); c.paint()
    # picche e bandiera
    for x0,x1 in((300,340),(322,372),(345,396),(368,412),(60,30),(276,300)): linea(c,[(x0,210),(x1,28)],3.4,'#8a6a3c'); linea(c,[(x1,28),(x1+(x1-x0)*.07,12)],5,'#cfc7ae')
    c.move_to(70,150); c.curve_to(84,90,100,60,132,44); c.line_to(156,120); c.curve_to(130,124,104,136,92,164); c.close_path(); lg(c,70,44,156,160,(0,'#c79a3e'),(.5,'#35507a'),(1,'#b78a36')); c.fill(); linea(c,[(66,200),(140,24)],4,'#a5803f')
    AB=['#5b3a22','#7a2f22','#3c4636','#6a5433','#472b3a','#59482e','#2f3a48','#74502c']; TE=['#d9a274','#c98f60','#e2b083']
    def uomo(x,y,s,i,capp='b',luce=.62,ab=None,barba=True):
        c.save(); c.translate(x,y); c.scale(s,s); a=ab or AB[i%8]
        c.move_to(-34,90); c.curve_to(-40,10,-24,-12,-8,-14); c.line_to(8,-14); c.curve_to(24,-12,40,10,34,90); c.close_path(); lg(c,-34,0,34,60,(0,cana._sc(a,1.35*luce/.62)),(1,cana._sc(a,.55))); c.fill()
        ell(c,0,-10,19,8,'#e9dcc0',.9*luce/.62); ell(c,0,-32,14.5,18); lg(c,-14,-48,14,-14,(0,cana._sc(TE[i%3],luce*1.75)),(1,cana._sc(TE[i%3],luce))); c.fill()
        if barba: c.move_to(-13,-28); c.curve_to(-12,-4,12,-4,13,-28); c.curve_to(6,-20,-6,-20,-13,-28); col(c,cana._sc('#7a4a28',luce*1.4)); c.fill()
        for q in(-1,1): ell(c,q*5.5,-34,1.9,2,'#1a1009')
        linea(c,[(-4,-21),(4,-21)],1.8,'#5a1f16')
        if capp=='b': ell(c,0,-47,25,7,'#17120d'); c.move_to(-14,-47); c.curve_to(-14,-68,14,-68,14,-47); c.close_path(); col(c,'#1f1812'); c.fill()
        if capp=='e': c.arc(0,-42,16.5,math.pi,0); c.close_path(); lg(c,-16,-58,16,-40,(0,'#d8d2bd'),(1,'#5a5344')); c.fill(); ell(c,0,-42,21,4,'#8b836e')
        if capp=='p': ell(c,0,-47,25,7,'#17120d'); c.move_to(-14,-47); c.curve_to(-14,-68,14,-68,14,-47); c.close_path(); col(c,'#1f1812'); c.fill(); c.move_to(4,-58); c.curve_to(16,-86,38,-80,40,-64); c.curve_to(28,-68,16,-62,4,-58); col(c,'#e9dcc0'); c.fill()
        c.restore()
    for k,(x,y,s,h) in enumerate(((182,150,.85,'e'),(222,140,.85,'b'),(262,146,.85,'e'),(150,138,.8,'p'),(300,160,.9,'b'),(338,168,.92,'e'),(374,176,.95,'b'))): uomo(x,y,s,k,h,.5)
    for k,(x,y,s,h) in enumerate(((36,196,1.05,'e'),(86,206,1.05,'b'),(318,214,1.05,'p'),(362,220,1.05,'b'),(408,232,1.1,'b'))): uomo(x,y,s,k+3,h,.6)
    # gambe seconda fila
    for x in(26,46,78,98,310,330,354,374): linea(c,[(x,290),(x,338)],13,'#2c2218'); ell(c,x+2,342,11,5,'#1a130d')
    # archibugio
    uomo(94,226,1.25,1,'b',.8,'#a8322a'); linea(c,[(80,330),(78,352)],15,'#8a2820'); linea(c,[(110,330),(114,352)],15,'#8a2820'); linea(c,[(50,276),(150,196)],6,'#8a6a3c')
    # bambina nella luce
    rg(c,150,232,52,(0,'#fff0b0ee'),(1,'#ffe08a00')); c.paint()
    c.move_to(128,318); c.curve_to(126,250,138,232,150,232); c.curve_to(164,232,174,250,172,318); c.close_path(); lg(c,126,232,174,318,(0,'#fff3bf'),(1,'#c9973a')); c.fill(); ell(c,150,214,14,16,'#c9913f'); ell(c,150,217,10.5,12.5,'#f6d3a0'); ell(c,146,216,1.6,1.7,'#2a1a10'); ell(c,154,216,1.6,1.7,'#2a1a10')
    # tamburino a destra
    ell(c,404,300,30,34); lg(c,376,270,432,330,(0,'#c79a3e'),(1,'#4a3216')); c.fill(); ell(c,398,274,29,10,'#e9dcc0')
    # capitano in nero con fascia rossa
    def gambe(x,k,st_):
        for q in(-1,1): linea(c,[(x+q*13,280),(x+q*17,346)],15,k); ell(c,x+q*17+5,352,15,6,'#15100b'); linea(c,[(x+q*17-7,318),(x+q*17+7,318)],5,st_)
    gambe(214,'#26201a','#8a2820'); uomo(214,212,1.5,0,'b',1.,'#231d19'); c.move_to(178,222); c.line_to(190,206); c.line_to(256,272); c.line_to(246,288); c.close_path(); lg(c,178,206,256,288,(0,'#e2503c'),(1,'#9a2418')); c.fill()
    linea(c,[(172,236),(152,262),(168,284)],15,'#1c1713'); ell(c,170,286,7,7,'#e2b083'); linea(c,[(168,250),(162,352)],4,'#8a6a3c'); linea(c,[(250,232),(276,262),(292,250)],15,'#1c1713'); ell(c,296,248,8,7,'#f0c090')
    # luogotenente in giallo
    gambe(276,'#e6cf92','#e9dcc0'); uomo(278,222,1.38,2,'p',1.,'#e8c862'); linea(c,[(244,276),(312,268)],9,'#f3ead0'); linea(c,[(316,250),(330,272),(318,292)],13,'#d9b44e'); linea(c,[(286,300),(352,272)],4.5,'#d9d2bb')
    # cane e vernice scura ai bordi
    c.save(); c.translate(352,336); ell(c,0,0,24,11,'#4a3a26'); ell(c,-24,-8,9,8,'#4a3a26'); linea(c,[(22,-4),(36,-18)],4,'#4a3a26'); [linea(c,[(q,6),(q,18)],5,'#4a3a26') for q in(-14,12)]; c.restore()
    rg(c,215,215,300,(0,'#00000000'),(.55,'#0a060200'),(1,'#0a0602dd')); c.paint(); return sf
def paradiso(s=84):
    W,H=24.5,7.65; sf,c=tela(W,H,s); r=np.random.default_rng(5)
    lg(c,0,0,0,H,(0,'#e9c873'),(.4,'#a9773f'),(1,'#3a2a3a')); c.paint(); X,Y=W/2,1.25
    rg(c,X,Y,6.5,(0,'#fff6cfff'),(.35,'#ffe08aaa'),(1,'#ffe08a00')); c.paint()
    K=['#a8322a','#2f5a8a','#c98a3a','#6a3f6a','#3f6a4f','#d9b98a','#8a4a2a','#39476f','#b5563c']
    def fig(x,y,q,k,sk):
        c.save(); c.translate(x,y); c.scale(q,q); c.rotate(float(r.uniform(-.5,.5)))
        c.move_to(-.5,1.05); c.curve_to(-.66,.2,-.3,-.05,0,-.08); c.curve_to(.3,-.05,.66,.2,.5,1.05); c.close_path(); lg(c,-.5,0,.5,1,(0,cana._sc(k,1.35)),(1,cana._sc(k,.5))); c.fill()
        m=r.uniform(-1,1); linea(c,[(.3*np.sign(m),.2),(.62*np.sign(m),-.1-.3*abs(m))],.17,cana._sc(sk,.95)); ell(c,0,-.3,.23,.28,cana._sc('#5a3a22',r.uniform(.6,1.5))); ell(c,.02,-.27,.185,.23,sk); c.restore()
    righe=[]
    for ring in range(9,0,-1):          # cori concentrici di santi sulle nuvole
        rx,ry=1.0+ring*1.36,.55+ring*.70; n=int(9+ring*8.2)
        for k in range(n):
            a=math.pi*(-.12+1.24*(k+.5)/n)+float(r.normal(0,.012)); x=X+math.cos(a)*rx+float(r.normal(0,.08)); y=Y+math.sin(a)*ry+float(r.normal(0,.08)); righe.append((ring,x,y))
        for k in range(16): a=math.pi*(k+.5)/16; righe.append((ring+.5,X+math.cos(a)*(rx+.5),Y+math.sin(a)*(ry+.42)))
    for ring,x,y in sorted(righe,key=lambda v:-v[0]):
        if not(-1<x<W+1 and -.6<y<H+1): continue
        if ring%1: ell(c,x,y,1.15,.36); lg(c,x,y-.36,x,y+.36,(0,'#f2d9a055'),(1,'#4a354055')); c.fill(); continue
        q=.34+.034*ring; fig(x,y,q*float(r.uniform(.9,1.12)),K[int(r.integers(9))],['#e2b083','#d0986a','#f0c9a0'][int(r.integers(3))])
    for q,k in((-.62,'#2f5a9a'),(.62,'#b5322a')):
        ell(c,X+q,.92,.44,.44,'#fff3bf',.85); fig(X+q,1.12,.86,k,'#f0c9a0')
    c.move_to(X-.9,0)
    rg(c,X,2.2,14,(0,'#00000000'),(.5,'#1a0d1400'),(1,'#1a0d14bb')); c.paint(); return sf
def lontano(x,SP):
    for q in SP:
        if abs(x-q)<2.6: return q+(2.9 if x>=q else -2.9)
    return x
def mesdag(s=60):
    W,H=120,14; sf,c=tela(W,H,s); r=np.random.default_rng(8); O=6.1      # orizzonte
    lg(c,0,0,0,O,(0,'#7fa9c9'),(.6,'#c3d6dc'),(1,'#f1e8d2')); c.rectangle(0,0,W,O); c.fill()
    for k in range(70):
        x,y,w=r.uniform(0,W),r.uniform(.4,4.9),r.uniform(1.6,5); 
        for j in range(5): ell(c,x+(j-2)*w*.3,y+abs(j-2)*.12,w*.32,.24+.12*(2-abs(j-2)),'#ffffff',.42)
    lg(c,0,O,0,9.4,(0,'#5f8c99'),(.5,'#7fa8a8'),(1,'#b9cbb9')); c.rectangle(0,O,W,3.6); c.fill()
    for k in range(420): x,u=r.uniform(0,W),r.uniform(0,1); y=O+.12+3.1*u**1.4; linea(c,[(x,y),(x+.4+1.9*u,y)],.03+.07*u,'#ffffff',.55)
    c.move_to(0,H); c.line_to(0,9.0); 
    for k in range(121): c.line_to(k,9.1+.28*math.sin(k*.31)+.16*math.sin(k*.83))
    c.line_to(W,H); c.close_path(); lg(c,0,8.8,0,H,(0,'#dcc79a'),(.5,'#cfae76'),(1,'#a47f4c')); c.fill()
    for k in range(500): x,y=r.uniform(0,W),r.uniform(9.6,H); linea(c,[(x,y),(x+r.uniform(.2,.9),y+.04)],.05,'#8a6a3c',.35)
    def barca(x,y,q,k,vela=1):
        c.save(); c.translate(x,y); c.scale(q,q); linea(c,[(0,0),(0,-3.1)],.1,'#4a3220')
        if vela: c.move_to(.12,-3); c.line_to(1.5,-.6); c.line_to(.12,-.6); c.close_path(); lg(c,0,-3,1.5,-.6,(0,cana._sc(k,1.25)),(1,cana._sc(k,.8))); c.fill(); c.move_to(-.12,-2.7); c.line_to(-1.1,-.6); c.line_to(-.12,-.6); c.close_path(); col(c,'#eadfc4'); c.fill()
        c.move_to(-1.7,-.5); c.line_to(1.8,-.5); c.curve_to(1.6,.3,1.2,.45,0,.45); c.curve_to(-1.1,.45,-1.5,.3,-1.7,-.5); c.close_path(); lg(c,0,-.5,0,.45,(0,'#7a5232'),(1,'#2f2016')); c.fill(); linea(c,[(-1.65,-.42),(1.75,-.42)],.1,'#c98a3a'); c.restore()
    SP=(9,16,23,47,55,63,71,95,103)
    for k in range(17): barca(lontano(3+k*7.1+r.uniform(-1.5,1.5),SP),O+.55+r.uniform(0,1.3),.42+.2*r.uniform(0,1),['#a8522e','#b5763c','#8a3f2a'][k%3])
    for k,x in enumerate((9,16,23,47,55,63,71,95,103)): barca(x,9.95+.35*(k%2),1.05,['#a8522e','#b5763c','#8a3f2a'][k%3],k%3!=1)
    # dune, paese e faro
    def dune(x0,x1,h):
        c.move_to(x0,10.4); 
        for k in range(31): u=k/30; c.line_to(lerp(x0,x1,u),10.4-math.sin(u*math.pi)*h-.25*math.sin(u*17))
        c.close_path(); lg(c,0,10.4-h,0,10.4,(0,'#a9ad72'),(1,'#d3b980')); c.fill()
    dune(28,46,3.7); dune(76,95,4.4); dune(104,121,3.4)
    for k in range(11):
        x=30+k*1.35; y=8.0-1.0*math.sin((k+1)/12*math.pi)+.3*(k%2); h=1.1+.35*(k%3); c.rectangle(x,y-h,1.2,h+.7); lg(c,x,0,x+1.2,0,(0,'#d08a63'),(1,'#8a4a34')); c.fill(); c.move_to(x-.12,y-h); c.line_to(x+.6,y-h-.85); c.line_to(x+1.32,y-h); c.close_path(); col(c,['#8a3a2a','#5a4a52'][k%2]); c.fill(); [(c.rectangle(x+q,y-h+.3,.26,.36),col(c,'#fff0c0'),c.fill()) for q in(.2,.7)]
    c.move_to(84.4,6.2); c.line_to(84.7,1.7); c.line_to(85.5,1.7); c.line_to(85.8,6.2); c.close_path(); lg(c,84.4,0,85.8,0,(0,'#fff6e2'),(1,'#b7a68a')); c.fill(); c.rectangle(84.62,2.9,.96,.8); col(c,'#b5452f'); c.fill(); c.rectangle(84.75,1.1,.7,.62); col(c,'#ffe08a'); c.fill(); c.move_to(84.55,1.12); c.line_to(85.1,.55); c.line_to(85.65,1.12); col(c,'#7a2f22'); c.fill()
    for k in range(46):
        x,y=r.uniform(1,W-1),r.uniform(10.6,13.2); q=.55+.32*(y-10.6)/2.6; k_=['#3a3f55','#7a3a2f','#4f5f45','#5a4636'][k%4]
        c.move_to(x-.3*q,y); c.line_to(x-.17*q,y-1.2*q); c.line_to(x+.17*q,y-1.2*q); c.line_to(x+.3*q,y); c.close_path(); col(c,k_); c.fill(); ell(c,x,y-1.4*q,.15*q,.18*q,'#e2b083'); ell(c,x,y-1.52*q,.2*q,.1*q,'#fff6e2')
    return sf
if __name__=='__main__':
    for n,f in(('ronda',ronda),('nozze',nozze),('gioconda',gioconda),('paradiso',paradiso),('mesdag',mesdag)): f().write_to_png(f'/home/claude/lav/q_{n}.png')
