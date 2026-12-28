"""«Fuori diluvia»: enigma visivo con UNA sola stranezza (l'ombrello del n. 3 è asciutto). Uso: python3 ombrelli.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from allinea import Parlato
vo=Parlato(_H+'/voce_ombrelli',[
 ('a',["Uno di questi quattro|ha appena rubato|un libro antico|dalla biblioteca.","Quale?"]),
 ('a',["Fuori diluvia,","e giurano tutti|la stessa cosa:","«Io?|Sono appena entrato!»"]),
 ('a',["Ma uno mente.","Hai sei secondi."]),
 ('muto',6.2),
 ('b',["È il numero tre!","Guarda gli ombrelli:","gocciolano tutti…","il suo è asciutto."]),
 ('b',["Altro che|appena entrato:","era qui da un pezzo.","E dentro l'ombrello…","ecco il libro!"]),
 ('b',["«Ehm…","aspettavo|che spiovesse?»"])],v=1.2,gap=.14,coda=1.2)
I,T=vo.I,vo.T; FIN=vo.dur; Yl='#ffe08a'; LAD=2
XS=[150,392,634,876]; PD=1392; Z=.56
def f_(c,k,w=9): col(c,k); c.fill_preserve(); st(c,w)
def titolo2(c,ls,y,s,p,ks):
    if p<=0: return
    c.save(); c.translate(530,y); c.scale(p,p)
    for j,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>880: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(j-(len(ls)-1)/2)*s*1.12+s*.35,q,ks[j],st=INK,sw=q*.28)
    c.restore()
OM=['#e2464f','#f2b93b','#2f9e8f','#5b7fe0']
VE=['#e9a23a','#55608c','#8a3f5e','#3d8f6a']
def ombrello(c,k,t,bagnato,su=0):
    """chiuso: impugnatura in (0,0), punta a +322"""
    c.move_to(0,20); c.line_to(0,318); st(c,14); c.move_to(0,20); c.line_to(0,318); st(c,6,'#d9dce6')
    c.move_to(-30,-22); c.curve_to(-30,-62,14,-62,12,-22); c.line_to(8,30); st(c,22); c.move_to(-30,-22); c.curve_to(-30,-62,14,-62,12,-22); c.line_to(8,30); st(c,11,'#9a5b2e')
    c.move_to(-9,58); c.curve_to(-50,120,-46,190,-34,250); c.line_to(0,300); c.line_to(34,250); c.curve_to(46,190,50,120,9,58); c.close_path(); f_(c,k,9)
    for q in(-14,14): c.move_to(q*.3,70); c.curve_to(q*1.6,140,q*1.5,200,q*.5,284); st(c,5)
    rr(c,-42,150,84,18,8); f_(c,'#fff6df',6)
    if bagnato:
        for q,(x,y) in enumerate(((-22,120),(22,210),(-24,226),(26,130),(0,250))):
            u=(t*.8+q*.23)%1; yy=y+u*36; c.move_to(x,yy-15); c.curve_to(x+13,yy+4,x+8,yy+15,x,yy+15); c.curve_to(x-8,yy+15,x-13,yy+4,x,yy-15); col(c,'#d9f3ff',1-.4*u); c.fill_preserve(); st(c,3,'#3a86b8')
CH=[0]
def pozza(c,x,y,s,t,k=0):
    c.save(); c.translate(x,y); c.scale(s,s*.34); c.new_path(); c.arc(0,0,104,0,7); c.restore(); f_(c,'#8fd6f5' if CH[0] else '#6f86c4',6)
    c.save(); c.translate(x-24*s,y-6*s); c.scale(s,s*.3); c.arc(0,0,38,0,7); c.restore(); col(c,'#e4f8ff' if CH[0] else '#93a8dc'); c.fill()
    for q in(0,.5):
        u=(t*1.1+q+k*.3)%1; c.save(); c.translate(x,y); c.scale(s,s*.34); c.new_path(); c.arc(0,0,14+84*u,0,7); c.restore(); col(c,'#3a86b8',1-u); c.set_line_width(4); c.stroke()
def goccia(c,x,y0,y1,t,k):
    u=(t*1.1+k*.3)%1
    if u<.62: v=u/.62; y=lerp(y0,y1,v*v); c.move_to(x,y-13); c.curve_to(x+11,y+3,x+7,y+13,x,y+13); c.curve_to(x-7,y+13,x-11,y+3,x,y-13); col(c,'#bfeaff'); c.fill_preserve(); st(c,3,'#3a86b8')
def aperto(c,x,y,s,k,p):
    """ombrello aperto sopra la testa; p = apertura"""
    c.save(); c.translate(x,y); c.scale(s,s); w=lerp(50,300,p); h=lerp(230,190,p)
    c.move_to(0,0); c.line_to(0,360); st(c,18); c.move_to(0,0); c.line_to(0,360); st(c,8,'#9a5b2e')
    c.move_to(-w,0); c.curve_to(-w*.9,-h*1.25,w*.9,-h*1.25,w,0)
    n=5
    for j in range(n): a=lerp(w,-w,j/n); b=lerp(w,-w,(j+1)/n); c.curve_to(lerp(a,b,.25),-42*p,lerp(a,b,.75),-42*p,b,0)
    c.close_path(); f_(c,k,11)
    for q in(-.6,-.2,.2,.6): c.move_to(q*w,-6); c.curve_to(q*w*.9,-h*.5,q*w*.4,-h*.8,0,-h*.93); st(c,6)
    c.move_to(0,-h*.93); c.line_to(0,-h*.93-34); st(c,14); c.restore()
def libro(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-92,-66,184,132,12); f_(c,'#8a2f2a',10); c.rectangle(-78,40,160,16); col(c,'#fff3d2'); c.fill(); rr(c,-70,-50,142,82,8); st(c,5,'#f2c75a')
    c.arc(0,-9,24,0,7); f_(c,'#f2c75a',6); [ (c.arc(q,z,7,0,7),col(c,'#f2c75a'),c.fill()) for q in(-60,62) for z in(-40,22)]; c.rectangle(-92,-66,16,132); col(c,'#6a211d'); c.fill(); c.restore()
def cap0(c): # cappello da pescatore e barba rossa
    c.move_to(-114,14); c.curve_to(-120,130,-60,168,0,170); c.curve_to(60,168,120,130,114,14); c.curve_to(90,48,46,42,0,42); c.curve_to(-46,42,-90,48,-114,14); c.close_path(); f_(c,'#c4562c',8); c.arc(0,64,26,.3,math.pi-.3); st(c,8)
    c.move_to(-96,-70); c.curve_to(-90,-196,90,-196,96,-70); c.close_path(); f_(c,'#f7d14b'); c.move_to(-150,-52); c.curve_to(-90,-104,90,-104,150,-52); c.curve_to(90,-66,-90,-66,-150,-52); c.close_path(); f_(c,'#f7d14b')
def cap1(c): # nonna, chignon bianco e occhiali
    c.arc(0,-168,46,0,7); f_(c,'#e9e6f0'); c.move_to(-122,-6); c.curve_to(-136,-160,136,-160,122,-6); c.curve_to(90,-84,-60,-96,-122,-6); c.close_path(); f_(c,'#e9e6f0',8)
    for q in(-1,1): c.new_sub_path(); c.arc(q*46,-18,38,0,7); st(c,8,'#c23f6b')
    c.move_to(-8,-20); c.line_to(8,-20); st(c,8,'#c23f6b')
def cap2(c): # basco e baffi all'insù
    c.move_to(0,46); c.curve_to(-30,30,-66,60,-96,20); c.curve_to(-88,74,-30,84,0,58); c.curve_to(30,84,88,74,96,20); c.curve_to(66,60,30,30,0,46); c.close_path(); f_(c,'#2b2430',5)
    c.save(); c.translate(14,-98); c.rotate(.10); c.scale(1.3,.46); c.arc(0,0,118,0,7); c.restore(); f_(c,'#3a3f6b'); c.move_to(20,-150); c.line_to(26,-178); st(c,12); rr(c,-110,-92,222,28,12); f_(c,'#2b2f52',7)
def cap3(c): # ricci e fascia
    for a,b,r in((-104,-30,44),(-88,-86,48),(-40,-124,52),(20,-132,52),(74,-100,50),(106,-40,44)): c.new_sub_path(); c.arc(a,b,r,0,7); f_(c,'#3a2320',8)
    for a,b,r in((-104,-30,36),(-88,-86,40),(-40,-124,44),(20,-132,44),(74,-100,42),(106,-40,36)): c.new_sub_path(); c.arc(a,b,r,0,7); col(c,'#3a2320'); c.fill()
    c.move_to(-112,-62); c.curve_to(-60,-112,60,-112,112,-62); st(c,30); c.move_to(-112,-62); c.curve_to(-60,-112,60,-112,112,-62); st(c,18,'#f2b93b')
CA=[cap0,cap1,cap2,cap3]; PE=[SK,'#f6d2b4',SK,'#b9794c']
def tipo(c,k,t,occ,gx,gy,b,br=(0,0),con=1):
    x=XS[k]; c.save(); c.translate(x,PD-2); c.scale(1,.2); c.arc(0,0,92,0,7); c.restore(); col(c,'#0d1530',.4); c.fill()
    s=Z; c.save(); c.translate(x,PD-640*s); c.scale(s,s); corpo(c,PE[k],VE[k],br)
    for j in range(3): c.arc(0,232+j*44,8,0,7); col(c,Yl); c.fill()
    c.save(); c.translate(0,-150+4*math.sin(t*3+k)); testa(c,PE[k],t+k*.7,bocca=b,occhi=occ,cap=False,gx=gx,gy=gy); CA[k](c); c.restore(); c.restore()
    if con: 
        ux=x+152*s; uy=PD-640*s+310*s
        if k!=LAD: pozza(c,ux,PD+6,.72,t,k)
        c.save(); c.translate(ux,uy); c.scale(s*1.12,s*1.0); ombrello(c,OM[k],t+k*.4,k!=LAD); c.restore()
        c.arc(ux,uy,27*s,0,7); f_(c,PE[k],6)
        if k!=LAD:
            goccia(c,ux-16,uy+262*s,PD-2,t,k); goccia(c,ux+18,uy+250*s,PD-2,t+.45,k)
def numero(c,k,e): x,y=XS[k],PD-640*Z+150*Z; c.arc(x,y,34,0,7); f_(c,'#ffd23c' if e else '#ffffff',7); txt(c,str(k+1),x,y+17,48,INK)
def sala(c,t):
    grad(c,0,1330,('#22305f','#3b4f8c','#5d74b0'))
    # scaffali
    R=np.random.default_rng(5); KB=('#c8454f','#e9b44c','#3f9c8f','#7a5bb0','#e87f4a','#dfe6f5','#4f7fd0')
    for x0,w in((-20,330),(790,320)):
        c.rectangle(x0,470,w,840); f_(c,'#5a3422',12)
        for r in range(5):
            y=490+r*164; c.rectangle(x0+16,y,w-32,146); col(c,'#38201a'); c.fill(); x=x0+22
            while x<x0+w-50:
                q=R.integers(22,44); h=R.integers(92,136); rr(c,x,y+146-h,q,h,4); f_(c,KB[R.integers(7)],5); x+=q+2
    # finestra con pioggia
    c.rectangle(350,452,400,520); f_(c,'#e8e2d2',14); c.save(); c.rectangle(372,474,356,476); c.clip(); L=max(0,1-abs((t%5.2)-1.0)/.12); grad(c,474,950,('#0f1c3e','#31528a'))
    if L>0: col(c,'#dfeeff',.75*L); c.paint()
    for q in range(5): c.new_sub_path(); c.arc(380+q*88,500+(q%2)*16,66,0,7)
    col(c,'#1a2850'); c.fill()
    if L>.2: c.move_to(610,540); c.line_to(560,640); c.line_to(604,640); c.line_to(556,760); st(c,14,'#fff3a0')
    for q in range(46):
        x=372+(q*97)%380; y=474+((q*131+t*900)%560)-60; c.move_to(x,y); c.line_to(x-12,y+50); st(c,5,'#a9d8ff')
    c.restore(); c.move_to(550,474); c.line_to(550,950); st(c,14,'#e8e2d2'); c.move_to(372,712); c.line_to(728,712); st(c,14,'#e8e2d2'); c.rectangle(334,962,432,26); f_(c,'#e8e2d2',10)
    grad(c,1326,1920,('#4a3a5e','#33284a','#241c38')); c.rectangle(-20,1306,1120,24); f_(c,'#c9b48a',8)
    for n in range(9): c.move_to(540+(n-4)*150,1332); c.line_to(540+(n-4)*330,1920); st(c,5,'#2b2140')
def teca(c):
    # leggio vuoto davanti alla finestra, in alto fra le teste
    c.save(); c.translate(158,-22); rr(c,-128,520,256,130,14); col(c,'#fff6df'); c.fill_preserve(); st(c,9); txt(c,"QUI C'ERA",0,578,42,'#8a3f2a'); txt(c,'UN LIBRO ANTICO',0,626,27,'#8a3f2a'); c.restore()
def draw(c,t):
    G=[I(q) for q in range(7)]; i=max(j for j in range(7) if t>=G[j]-(.05 if j else 1)); e=t-G[i]
    tg=T(4,1); ta=T(4,3); ap=T(5,2)
    z=0
    if i==4: z=.55*ease((t-tg)/.45)
    if i==5: z=lerp(.55,.75,ease((e+.05)/.45))
    if i==6: z=.75
    fx,fy=lerp(530,lerp(560,634,cl(z*1.0)),cl(z*1.4)),lerp(1000,1165,z); k_=1+.015*min(t,8)/8+.62*z
    CH[0]=i>=4
    c.save(); c.translate(lerp(530,530,z),lerp(1000,1010,z)); c.scale(k_,k_); c.translate(-fx,-fy)
    sala(c,t); 
    if i<4: teca(c)
    bu=.62*ease((t-tg)/.3) if i==4 else .62*(1-ease((e+.05)/.3)) if i==5 else 0
    pu=back((t-ap)/.4) if t>ap else 0; cad=cl((t-ap-.3)/.4)
    for k in range(4):
        dice=i==1 and t>T(1,2); b=.55*abs(math.sin(t*11+k*1.3)) if dice else 0; occ='n'; gx=.8*math.sin(t*1.5+k*1.6); gy=0; br=(0,0); con=1
        if i>=5 and k!=LAD: occ='g'; gx=1 if k<LAD else -1; gy=-.3 if pu else 0
        if k==LAD:
            if i==4: occ='g'; gx=0
            if i==5: occ='g'; gx=-.7; gy=0
            if pu: br=(0,1); con=0; gx=0; gy=-1 if cad<1 else 0; b=.5 if cad<1 else 0; occ='g'
            if i==6: b=.45*abs(math.sin(t*10)) if t<FIN-1.1 else -2; occ='g'; gx=.5*math.sin(t*2)
        if k==LAD and pu:   # ombrello dietro la testa
            if cad<1: y1=PD-640*Z-150*Z-86; libro(c,XS[k]-6,lerp(y1-120,y1,cad*cad),.62,-.5*(1-cad))
            aperto(c,XS[k]+118,PD-640*Z-268,.62,OM[k],cl(pu,0,1.12))
        if k in(0,1) and False: pass
        tipo(c,k,t,occ,gx,gy,b,br,con); numero(c,k,k==LAD and i>=4)
        if k==LAD and pu and cad>=1:
            y1=PD-640*Z-150*Z-86; y=lerp(y1-150,y1,cad*cad)-26*math.sin(cl((t-ap-.7)/.25)*math.pi); libro(c,XS[k]-6,y,.62,.08*math.sin(t*4) if cad>=1 else -.6*(1-cad))
    if bu:   # scurisce tutto tranne gli ombrelli
        col(c,'#0b1026',bu); c.rectangle(-900,-900,3000,3800); c.fill()
        for k in range(4):
            ux=XS[k]+152*Z; uy=PD-640*Z+310*Z
            if k!=LAD: pozza(c,ux,PD+6,.72,t,k)
            c.save(); c.translate(ux,uy); c.scale(Z*1.12,Z); ombrello(c,OM[k],t+k*.4,k!=LAD); c.restore()
            if k!=LAD: goccia(c,ux-16,uy+262*Z,PD-2,t,k); goccia(c,ux+18,uy+250*Z,PD-2,t+.45,k)
            if k!=LAD and t>T(4,2) : pass
        if t>ta and i==4:
            p=back((t-ta)/.3); x,y=XS[LAD]+152*Z,PD-64
            for w,h in((24,INK),(13,'#ff5a4f')): c.save(); c.translate(x,y-30); c.scale(1,1.5); c.new_path(); c.arc(0,0,82*p,0,7); c.restore(); st(c,w,h)
    c.restore()
    if i==0: titolo2(c,['UNO DI LORO HA','RUBATO IL LIBRO'],300,92,1,['#ffffff',Yl]) if t<T(0,1) else titolo2(c,['QUALE?'],300,150,back((t-T(0,1))/.2),[Yl])
    if i==1: titolo2(c,['«SONO APPENA','ENTRATO!»'],300,96,back((t-T(1,2))/.2),['#ffffff',Yl]) if t>T(1,2) else titolo2(c,['FUORI DILUVIA'],300,104,1,['#bfeaff'])
    if i==2: titolo2(c,['UNO MENTE'],300,124,1,[Yl])
    if i==3:
        r=max(1,6-int(e)); f=e%1; p=1+.18*(1-out(f/.3)); c.save(); c.translate(530,300); c.scale(p,p); c.arc(0,0,100,0,7); col(c,INK); c.fill(); c.arc(0,0,84,-math.pi/2,-math.pi/2+2*math.pi*(1-cl(e/6))); c.set_line_width(15); col(c,Yl); c.stroke(); txt(c,str(r),0,40,112); c.restore()
        if e>3.2: c.save(); p=back((e-3.2)/.25); c.translate(520,1492); c.scale(p,p); txt(c,'indizio: fuori diluvia',0,20,72,Yl,st=INK,sw=20); c.restore()
    if i==4: titolo2(c,['È IL NUMERO 3!'] if t<ta else ['IL SUO È ASCIUTTO!'],300,104,1,[Yl])
    if i==5: titolo2(c,['ECCO IL LIBRO!'],190,96,back((t-T(5,3))/.2),[Yl]) if t>T(5,3) else (titolo2(c,['ERA GIÀ DENTRO'],300,104,1,['#ffffff']) if t<ap else None)
    if i==6: titolo2(c,['GLI OMBRELLI','NON MENTONO'],185,74,1,['#ffffff',Yl])
def tuono():
    r=np.random.default_rng(4); n=int(1.3*SR); x=np.cumsum(r.normal(size=n)); x-=np.convolve(x,np.ones(1500)/1500,'same'); x/=np.abs(x).max(); return (.30*x*np.exp(-np.arange(n)/SR*3)).astype(np.float32)
def plic():
    t=np.arange(int(.09*SR))/SR; return (.16*np.sin(2*np.pi*(900+2600*t/.09)*t)*np.exp(-t*38)).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: tuono() if k=='tuono' else plic() if k=='plic' else _v(k)
eff=[(.95,'tuono'),(T(0,1),'pop'),(T(1,2),'pop'),(I(2),'thud')]+[(I(3)+k,'tick') for k in range(6)]+[(I(3)+k*.9+.45,'plic') for k in range(6)]+[(I(3)+3.2,'pop'),(I(4),'ding'),(T(4,1),'whoosh'),(T(4,2),'plic'),(T(4,2)+.3,'plic'),(T(4,2)+.6,'plic'),(T(4,3),'pop'),(T(5,2),'whoosh'),(T(5,2)+.7,'thud'),(T(5,3),'ding'),(T(6,0),'pop'),(FIN-.9,'tuono')]
KS={'libro','quale','diluvia','entrato','mente','sei','tre','ombrelli','gocciolano','asciutto','spiovesse','antico'}
serie.firma=lambda *a:None
_cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,520,1500,s,m,acc,ks)
if __name__=='__main__':
    monta('ombrelli',draw,vo,eff,'Bossa Sonsa',6,[0.02,T(0,1,)+.3,T(1,0)+.6,T(1,2)+.6,T(2,0)+.5,I(3)+1.5,I(3)+4.4,T(4,0)+.5,T(4,2)+.5,T(4,3)+.7,T(5,1)+.4,T(5,2)+.35,T(5,3)+.5,T(6,1)+.5,FIN-.3],KS)
