"""«Chi è il ladro?» n. 5: quattro pupazzi di neve, uno respira. Uso: python3 neve.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune31 import *
vo=Parlato(_H+'/voce_neve',[
 ('a',["Un ladro si è nascosto|fra questi quattro|pupazzi di neve.","Quale?"]),
 ('a',["Ha rubato una corona,","e adesso è lì,|fermo immobile."]),
 ('a',["Guarda bene.","Hai sei secondi."]),
 ('muto',6.2),
 ('b',["È il numero quattro!","Gli altri|sono di neve…","lui respira!"]),
 ('b',["E con questo freddo…","etciù!"]),
 ('b',["Ecco la corona!"]),
 ('b',["«Scusate…|avete un fazzoletto?»"]),
 ('b',["Stasera un altro ladro:","ha nascosto|un diamante|in un bicchiere."])],v=1.17,gap=.14,coda=.7)
_g=vo.gruppi
def _gr():   # il riascolto non aggancia bene questa riga: tempi a mano (nessuna pausa vera dentro la frase)
    G=_g(); a=vo.I(7)
    for g in G:
        if g[2]=='«Scusate…': g[1]=a+.52
        if g[2].startswith('avete'): g[0]=a+.52
    return G
vo.gruppi=_gr
I,T=vo.I,vo.T; FIN=vo.dur; LAD=3; XS=[130,354,578,802]; PY=[1372,1340,1372,1340]; TE=T(5,1)
def fiocchi(c,t,n=70,a=.9):
    for j in range(n):
        x=(j*173+40*math.sin(t*.8+j))%1140-30; y=(j*251+t*(70+j%5*22))%1960; c.arc(x,y,4+j%4*1.6,0,7); col(c,'#ffffff',a); c.fill()
def abete(c,x,y,s):
    c.rectangle(x-14*s,y-30*s,28*s,40*s); f_(c,'#5a3a28',7)
    for j in range(3): w=(130-30*j)*s; b=y-(30+j*92)*s; c.move_to(x-w,b); c.line_to(x,b-150*s); c.line_to(x+w,b); c.close_path(); f_(c,'#2f6b5a',8); c.move_to(x-w*.45,b-83*s); c.line_to(x,b-150*s); c.line_to(x+w*.45,b-83*s); c.curve_to(x+w*.2,b-66*s,x-w*.2,b-66*s,x-w*.45,b-83*s); c.close_path(); f_(c,'#ffffff',6)
def fondale(c,t):
    grad(c,0,1010,('#5a3a7a','#b0557f','#f08a6a','#ffc48a'))
    c.arc(820,690,74,0,7); col(c,'#fff0c4'); c.fill()
    for (a,h) in((-80,330),(250,240),(560,300),(900,260)): c.move_to(a-60,1030); c.line_to(a+170,1030-h); c.line_to(a+420,1030); c.close_path(); f_(c,'#7c5a94',7); c.move_to(a+100,1030-h*.70); c.line_to(a+170,1030-h); c.line_to(a+246,1030-h*.70); c.line_to(a+200,1030-h*.62); c.line_to(a+165,1030-h*.72); c.line_to(a+130,1030-h*.62); c.close_path(); f_(c,'#ffffff',5)
    # castello
    for x,w,h in((300,300,190),(262,86,300),(560,86,300),(406,96,370)): c.rectangle(x,1010-h,w,h+20); f_(c,'#4a3f6b',9)
    for x,w,h in((262,86,300),(560,86,300),(406,96,370)): c.move_to(x-16,1010-h); c.line_to(x+w/2,1010-h-110); c.line_to(x+w+16,1010-h); c.close_path(); f_(c,'#d8323c',9); rr(c,x+w/2-15,1010-h+40,30,50,14); f_(c,'#ffd97a',6)
    c.move_to(-20,1000); c.curve_to(250,940,480,1010,700,980); c.curve_to(860,960,1000,960,1100,990); c.line_to(1100,1960); c.line_to(-20,1960); c.close_path(); g=C.LinearGradient(0,960,0,1960); [g.add_color_stop_rgb(a,*rgb(k)) for a,k in((0,'#cfe0f7'),(.5,'#eef5ff'),(1,'#b9cdeb'))]; c.set_source(g); c.fill_preserve(); st(c,8)
    abete(c,60,1090,.9); abete(c,925,1130,1.0); abete(c,1050,1070,.8)
N1,N2='#ffffff','#c8d8f0'
def palla(c,x,y,r,ry=None):
    ry=ry or r; c.save(); c.translate(x,y); c.scale(1,ry/r); c.new_path(); c.arc(0,0,r,0,7); c.restore(); f_(c,N1,10); c.save(); c.translate(x,y); c.scale(1,ry/r); c.new_path(); c.arc(0,0,r-5,-.5,2.0); c.curve_to(r*.1,r*.7,r*.62,r*.2,r*.86,-r*.46); c.close_path(); c.restore(); col(c,N2); c.fill()
def capp(c,k):
    if k==0: c.rectangle(-52,-196,104,104); f_(c,'#2b2f45'); c.rectangle(-52,-124,104,24); col(c,'#d8323c'); c.fill(); rr(c,-86,-102,172,22,10); f_(c,'#2b2f45')
    if k==1: c.move_to(-60,-186); c.line_to(60,-186); c.line_to(78,-84); c.line_to(-78,-84); c.close_path(); f_(c,'#4f8fd0'); c.move_to(-76,-96); c.line_to(76,-96); st(c,8,'#2f5f98'); c.move_to(-62,-180); c.curve_to(-40,-250,40,-250,62,-180); st(c,7)
    if k==2: c.move_to(-82,-70); c.curve_to(-84,-190,84,-190,82,-70); c.close_path(); f_(c,'#2f9e6f'); rr(c,-90,-92,180,34,16); f_(c,'#ffe08a'); c.arc(0,-176,26,0,7); f_(c,'#ffe08a',8)
    if k==3: c.move_to(-90,-74); c.curve_to(-70,-170,70,-170,90,-74); c.close_path(); f_(c,'#e08a2f'); rr(c,-124,-90,248,24,12); f_(c,'#e08a2f'); c.move_to(-82,-96); c.line_to(82,-96); st(c,12,'#8a3f1a')
SC=['#d8323c','#ffd23c','#8a5bd1','#2f9ec0']
def pupazzo(c,k,t,occ=0):
    c.save(); c.translate(XS[k],PY[k]); s=.97; c.scale(s,s)
    c.save(); c.scale(1,.18); c.arc(0,20,128,0,7); c.restore(); col(c,'#7f97c4',.6); c.fill()
    for q in(-1,1): c.move_to(q*66,-236); c.line_to(q*112,-296); c.line_to(q*108,-334); c.move_to(q*112,-296); c.line_to(q*122,-322); st(c,11,'#5a3a28')
    palla(c,0,-88,112,100); palla(c,0,-230,84); 
    for z in(-196,-150,-104): c.arc(0,z+ (0),0.1,0,7); c.new_path()
    palla(c,0,-360,72)
    c.save(); c.translate(0,-360)
    for q in(-1,1): c.arc(q*26,-16,10,0,7); col(c,INK); c.fill(); c.arc(q*26+3,-20,3.4,0,7); col(c,'#ffffff'); c.fill()
    for j in range(5): a=.55+j*.51; c.arc(math.cos(a)*38,4+math.sin(a)*38,5,0,7); col(c,INK); c.fill()
    c.move_to(-9,-4); c.line_to(-8,14); c.line_to(54,12); c.close_path(); f_(c,'#ff8a2e',6); c.save(); c.translate(0,18); capp(c,k); c.restore(); c.restore()
    c.move_to(-62,-304); c.curve_to(-30,-280,30,-280,62,-304); st(c,40); c.move_to(-62,-304); c.curve_to(-30,-280,30,-280,62,-304); st(c,25,SC[k])
    c.move_to(-34,-286); c.line_to(-46,-196+5*math.sin(t*3+k)); st(c,36); c.move_to(-34,-286); c.line_to(-46,-198+5*math.sin(t*3+k)); st(c,21,SC[k])
    c.restore(); numero(c,XS[k]+14,PY[k]-206,k+1,occ)
def fiato(c,x,y,t,f=1.):
    """nuvoletta di respiro: una ogni 1,9 secondi"""
    e=(t%1.9)/1.25
    if e<1:
        for j,(a,b,r) in enumerate(((0,0,20),(-26,-12,26),(-54,-18,21),(-32,8,19))):
            u=out(e); X,Y=x+34+u*46-a*(.5+u*.8),y-u*34+b*(.5+u*.8); c.new_path(); c.arc(X,Y,r*(.45+u*.85),0,7); col(c,'#ffffff',f*.97*(1-e)**.7); c.fill()
def ladro(c,t,e):
    x,p=XS[3],PY[3]; s=.62; g=t>=I(7)-.05
    persona(c,x,p,s,t,'#3a3f5a',(.05,.1),cap=False,occhi='f' if e<.25 else 'g',bocca=.8*(1-cl(e/.5)) if e<.5 else .4*abs(math.sin(t*10)) if g and t<vo.F(7) else 0,gx=-.6)
    c.save(); c.translate(x,p-640*s); c.scale(s,s); [ (c.move_to(-128,q),c.line_to(128,q),st(c,22,'#e9edf6')) for q in(120,190,260)]; numero(c,0,186,4,1,54); c.restore()
    def tt(c): c.move_to(-9,-6); c.arc(0,14,24,0,7); f_(c,'#e2464f',6); [ (c.new_sub_path(),c.arc(a,b,r,0,7),f_(c,'#ffffff',6)) for a,b,r in((-96,-66,26),(100,-60,22))]; corona(c) if 0 else None
    sulla_testa(c,x,p,s,tt,t=t); c.save(); c.translate(x,p-640*s-150*s+4*s*math.sin(t*3)); c.scale(s,s); c.translate(0,-96); c.scale(1.05,1.05); corona(c); c.restore()
    for a,b,r in((-86,-6,40),(-30,0,54),(44,-2,50),(98,0,34)): c.new_path(); c.arc(x+a,p+b,r,math.pi,0); c.close_path(); f_(c,N1,8)
def draw(c,t):
    i=max(j for j in range(9) if t>=I(j)-(.05 if j else 1)); i=i if i<6 else i-1; e=t-I(i if i<6 else i+1); fuori=t>=TE
    z=0 if i<4 else .7*ease((t-T(4,1))/.5); k_=1+.02*min(t,10)/10+.75*z; fx,fy=lerp(530,740,z),lerp(1000,1090,z)
    c.save(); c.translate(530,1000); sh=0
    if T(5,0)<t<TE and i==5: sh=5*math.sin(t*46)*ease((t-T(5,0))/.8)
    c.scale(k_,k_); c.translate(-fx,-fy); fondale(c,t)
    for k in(1,3,0,2):
        if k==LAD and fuori: continue
        c.save(); 
        if k==LAD: c.translate(sh,0)
        pupazzo(c,k,t,k==LAD and i>=4); c.restore()
    if not fuori and t>.9: fiato(c,XS[LAD]+26,PY[LAD]-330,t-.9 if t<T(4,2)-.6 else (t-T(4,2)+.6 if t<T(4,2) else t-T(4,2)-.1)+(1.3 if t<T(4,2)+.1 else 0),1. if i>1 else .8)
    if fuori:
        u=t-TE; ladro(c,t,u)
        for n in range(26):
            a=n*2.4; v=300+(n*97)%420; x=XS[3]+math.cos(a)*v*u; y=PY[3]-250+math.sin(a)*v*u-260*u+900*u*u
            if u<1.1: c.new_path(); c.arc(x,y,16+n%4*9,0,7); f_(c,'#ffffff',6)
        if u<.75: p=back(u/.15); c.save(); c.translate(XS[3]-255,PY[3]-580); c.rotate(-.12); c.scale(p*.62,p*.62); txt(c,'ETCIÙ!',0,0,170,'#ff5a4f',st='#ffffff',sw=34); c.restore()
    c.restore(); fiocchi(c,t)
    if i==4 and t>T(4,1):   # scurisce il resto? no: basta l'ingrandimento e un cerchio
        if t>T(4,2): p=back((t-T(4,2))/.3); X=530+(XS[LAD]+100-fx)*k_; Y=1000+(PY[LAD]-352-fy)*k_; [ (c.new_path(),c.arc(X,Y,118*p,0,7),st(c,w,h)) for w,h in((26,INK),(13,'#ff5a4f'))]
    if i<4: serie_tag(c,'CHI È IL LADRO? N. 5')
    if i==0: titolo2(c,['UNO DI LORO','È VIVO'],322,104,1,['#ffffff',Yl]) if t<T(0,1) else titolo2(c,['QUALE?'],322,150,back((t-T(0,1))/.2),[Yl])
    if i==1: titolo2(c,['HA RUBATO','UNA CORONA'],322,100,1,['#ffffff',Yl])
    if i==2: titolo2(c,['GUARDA BENE'],322,112,1,[Yl])
    if i==3:
        conto(c,e,330)
        if e>3.4: p=back((e-3.4)/.25); c.save(); c.translate(520,1510); c.scale(p,p); txt(c,'indizio: fa molto freddo',0,20,66,Yl,st=INK,sw=18); c.restore()
    if i==4: titolo2(c,['È IL NUMERO 4!'] if t<T(4,2) else ['LUI RESPIRA!'],300,110,1,[Yl])
    if i==5: titolo2(c,['ECCO LA CORONA!'],300,100,back((t-T(6,0))/.2),[Yl]) if t>T(6,0) else None
    if i==6: titolo2(c,["IN QUANTI SECONDI",'L\'HAI VISTO?'],300,84,1,['#ffffff',Yl])
    if i==7:
        def d(c): grad(c,560,1300,('#3a1f4a','#7a2f5c')); c.rectangle(100,1190,900,200); f_(c,'#8a5230',10); [bicchiere(c,230+q*200,1240,.74,t+q) for q in range(4)]; txt(c,'?',530,820,230,Yl,st=INK,sw=34)
        invito(c,t,e,['STASERA','CHI È IL LADRO? N. 6'],['#ffffff',Yl],d)
def soffio():
    n=int(.7*SR); r=np.random.default_rng(2); x=np.cumsum(r.normal(size=n)); x-=np.convolve(x,np.ones(60)/60,'same'); x/=np.abs(x).max(); return (.10*x*np.sin(np.linspace(0,np.pi,n))**2).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: soffio() if k=='soffio' else _v(k)
eff=[(T(0,1),'pop'),(I(2),'thud')]+[(I(3)+k,'tick') for k in range(6)]+[(.9+1.9*n,'soffio') for n in range(12) if I(3)-.2<.9+1.9*n<TE-.3]+[(I(3)+3.4,'pop'),(I(4),'ding'),(T(4,1),'whoosh'),(T(4,2),'pop'),(TE,'thud'),(TE+.05,'whoosh'),(T(6,0),'ding'),(I(7),'pop'),(I(8),'whoosh')]
if __name__=='__main__':
    cornice('neve',draw,vo,eff,'Little Samba',4,[.02,T(0,1)+.3,T(1,0)+.5,I(3)+.9,I(3)+2.2,I(3)+4.6,T(4,0)+.5,T(4,2)+.6,T(5,0)+.6,TE+.25,T(6,0)+.6,I(7)+.9,T(8,0)+.7,FIN-.3],{'quale','corona','sei','quattro','respira','etciù','fazzoletto','diamante','ladro','stasera','neve','bene'})
