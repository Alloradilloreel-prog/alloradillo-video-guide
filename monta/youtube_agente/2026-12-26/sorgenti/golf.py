"""«Posti impossibili»: il campo da golf fra Svezia e Finlandia. Uso: python3 golf.py s|r (voci in voce/)"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from com import titolo
A,A2,B,CC,D=[_H+f'/voce/{q}.flac' for q in('a','a2','b','c','d')]
vo=Racconto([
 (A,[(.20,2.04,"Tira la pallina|a mezzogiorno…"),(2.45,3.30,"e la pallina"),(3.54,4.62,"atterra all'una!")]),
 (A2,[(5.04,6.66,"Non è un colpo|da record."),(7.45,9.28,"È che questo|campo da golf"),(9.28,10.72,"sta in due nazioni.")]),
 (B,[(0.,1.60,"Undici buche|in Svezia,"),(2.0,2.98,"sette in Finlandia."),(3.22,5.32,"E di là, l'orologio|è un'ora avanti.")]),
 (B,[(8.74,9.95,"Pochi secondi|in aria…"),(10.29,12.45,"ma per l'orologio,|un'ora intera.")]),
 (CC,[(0.,1.24,"E se tiri al contrario?"),(1.77,3.10,"Parte all'una…"),(3.60,4.80,"e arriva|a mezzogiorno.")]),
 (CC,[(5.06,7.27,"In pratica,|è atterrata|prima di partire!")]),
 (D,[(4.77,5.60,"Ma se ti dicono:"),(5.60,6.92,"«Ci vediamo all'una»…"),(7.10,8.16,"tu chiedi sempre:"),(8.39,8.91,"di qua,"),(9.21,9.74,"o di là?")])],v=1.15,gap=.14,coda=1.6)
S=vo.seg; T=vo.T; FIN=vo.dur
def gruppi():
    g=[]
    for i,(f,fr) in enumerate(vo.righe):
        for a,b,tx in fr:
            gr=tx.split('|'); pes=[len(x)+2 for x in gr]; k=S[i][0]+(a-fr[0][0])/vo.v; d=(b-a)/vo.v
            for x,q in zip(gr,pes): g.append([k,k+d*q/sum(pes),x]); k+=d*q/sum(pes)
    for n in range(len(g)-1):
        if g[n+1][0]-g[n][1]<.6: g[n][1]=g[n+1][0]
    return g
vo.gruppi=gruppi; _cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,x,1492,s,m,acc,ks)
def lg_(c,y0,y1,ks): grad(c,y0,y1,ks)
def nuv(c,x,y,s,k='#ffffff',a=.85):
    for p,q,r in((-80,8,44),(-26,-20,58),(40,-22,62),(92,8,44),(0,14,50)): c.new_sub_path(); c.arc(x+p*s,y+q*s,r*s,0,7)
    col(c,k,a); c.set_fill_rule(C.FILL_RULE_WINDING); c.fill()
def abete(c,x,y,s,k='#2f6b4d'):
    c.rectangle(x-8*s,y-20*s,16*s,24*s); col(c,'#6b4630'); c.fill_preserve(); st(c,5*s)
    for q in range(3): w=(74-18*q)*s; yy=y-(18+52*q)*s; c.move_to(x-w,yy); c.line_to(x,yy-92*s); c.line_to(x+w,yy); c.close_path(); col(c,k); c.fill_preserve(); st(c,6*s)
def prato(c,t,xb,cielo=('#4fa9e6','#9ed6f5','#e4f6ff'),y0=930,notte=0,fiume=0):
    grad(c,0,y0,cielo)
    if notte:
        g=C.RadialGradient(610,y0-90,20,610,y0-90,560); g.add_color_stop_rgba(0,1,.93,.6,1); g.add_color_stop_rgba(.2,1,.8,.35,.8); g.add_color_stop_rgba(1,1,.6,.3,0); c.set_source(g); c.paint(); c.arc(610,y0-90,92,0,7); col(c,'#fff3c0'); c.fill()
    for x,y,s in((180,560,.9),(860,480,1.1),(560,690,.6)): nuv(c,(x+t*10)%1300-100,y,s,'#ffd9b8' if notte else '#ffffff')
    for n in range(11): abete(c,-20+n*112,y0+6,.62+.22*((n*7)%3),('#2f6b4d','#3a7a57','#28604a')[n%3] if not notte else('#3b5b4c','#46684f','#345245')[n%3])
    k=(('#7cc653','#5aa83f') if not notte else('#a9b24e','#7f8f3c'))
    grad(c,y0,1920,k); c.move_to(-60,y0); c.line_to(1200,y0); st(c,8)
    for j in range(-8,12): c.move_to(540+j*110,y0); c.line_to(540+(j+.5)*110,y0); c.line_to(540+(j+.5)*330,1960); c.line_to(540+j*330,1960); c.close_path()
    col(c,'#ffffff',.10); c.fill()
    if xb is not None:       # il confine: un fiume visto di taglio, con la linea a trattini
        if fiume:
            c.move_to(xb-26,y0+4); c.line_to(xb+26,y0+4); c.curve_to(xb+80,1250,xb+60,1600,xb+130,1960); c.line_to(xb-130,1960); c.curve_to(xb-60,1600,xb-80,1250,xb-26,y0+4); c.close_path(); col(c,'#4aa3dc' if not notte else '#d98f5a'); c.fill_preserve(); st(c,8)
            for q in range(6): y=1010+q*150; w=20+q*8; x=xb-10+14*math.sin(t*2+q*2); c.move_to(x-w,y); c.curve_to(x-w/2,y-12,x+w/2,y+12,x+w,y); col(c,'#ffffff',.6); c.set_line_width(6); c.stroke()
        tratti(c,[(xb,y0+10),(xb,1960)],1,16)
def oro(c,x,y,r,h,paese=None,t=0,s=1.,kk='#ffffff'):
    """orologio: h in ore; sotto la scritta 12:00"""
    if s<=.02: return
    c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,8,r+6,0,7); col(c,INK,.25); c.fill(); c.arc(0,0,r,0,7); col(c,kk); c.fill_preserve(); st(c,r*.13); c.new_path(); c.arc(0,0,r*.87,0,7); st(c,r*.05,'#e8a93a')
    for n in range(12): a=n*math.pi/6; c.move_to(math.sin(a)*r*.66,-math.cos(a)*r*.66); c.line_to(math.sin(a)*r*.77,-math.cos(a)*r*.77); st(c,r*(.075 if n%3==0 else .04))
    a=h/12*2*math.pi; c.move_to(0,0); c.line_to(math.sin(a)*r*.40,-math.cos(a)*r*.40); st(c,r*.12)
    a=(h%1)*2*math.pi; c.move_to(0,0); c.line_to(math.sin(a)*r*.60,-math.cos(a)*r*.60); st(c,r*.075,'#d8322e'); c.arc(0,0,r*.08,0,7); col(c,INK); c.fill()
    m=int(round((h%1)*60))%60; H_=int(h+1e-6)%24; tx=f'{H_:02d}:{m:02d}'; w=r*1.75; rr(c,-w/2,r*1.10,w,r*.66,r*.16); col(c,INK); c.fill(); txt(c,tx,0,r*1.60,r*.55,'#ffe08a'); c.restore()
def band(c,x,y,k,t,w=170,h=108): bandiera(c,x-w/2,y,w,h,k,t)
def buca(c,x,y,t,k,s=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.save(); c.scale(1,.26); c.arc(0,0,190,0,7); c.restore(); col(c,'#a6e077'); c.fill_preserve(); st(c,6,'#4b8f35'); c.save(); c.scale(1,.34); c.arc(0,0,42,0,7); c.restore(); col(c,INK); c.fill(); c.restore(); asta(c,x,y,330*s,k,t,1,170*s,108*s)
def palla(c,x,y,r=20,scia=None):
    if scia:
        for n,(a,b) in enumerate(scia): q=1-(n+1)/(len(scia)+1); c.arc(a,b,r*(.4+.5*q),0,7); col(c,'#ffffff',.5*q); c.fill()
    c.arc(x,y,r,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,6)
    for a in(.3,2.2,4.1): c.arc(x+math.cos(a)*r*.45,y+math.sin(a)*r*.45,r*.13,0,7); col(c,'#b9c0cc'); c.fill()
def golfista(c,x,piedi,s,t,sw,verso=1,vest='#e8573f',pant='#f2e3bd',capp='#ffffff',pelle=SK,mazza=1,cuffia=0,**k):
    """sw: angolo delle braccia. 0 = mazza a terra davanti; positivo = caricata dietro; negativo = finale del colpo"""
    c.save(); c.translate(x,piedi); c.scale(s*verso,s); c.translate(0,-640)
    lean=.05*(1 if sw>0 else -1)
    for q in(-1,1): c.move_to(q*46,330); c.line_to(q*66,574); st(c,62); c.move_to(q*46,330); c.line_to(q*66,574); st(c,46,pant); c.save(); c.translate(q*74+8,618); c.scale(1.5,1.); c.arc(0,0,36,math.pi,0); c.close_path(); c.restore(); col(c,'#ffffff' if q>0 else INK); c.fill_preserve(); st(c,7)
    c.translate(0,340); c.rotate(-lean); c.translate(0,-340)
    def braccia(davanti):
        if not mazza:
            q=1 if davanti else -1
            for w_,k_ in((54,INK),(38,vest)): c.move_to(q*108,72); c.curve_to(q*160,130,q*166,210,q*150,290); st(c,w_,k_)
            c.arc(q*150,300,27,0,7); col(c,pelle); c.fill_preserve(); st(c,7); return
        a=math.pi/2+sw          # direzione dalle spalle: giù = pi/2
        hx,hy=30+math.cos(a)*215,95+math.sin(a)*205
        if not davanti:
            c.move_to(-96,70); c.curve_to(-70,150,hx-60,hy+20,hx,hy); st(c,52); c.move_to(-96,70); c.curve_to(-70,150,hx-60,hy+20,hx,hy); st(c,36,vest)
        else:
            if mazza:
                b=a+(.0 if abs(sw)<.3 else .75*(1 if sw>0 else -1)*cl(abs(sw)/2)); L=330; ex,ey=hx+math.cos(b)*L,hy+math.sin(b)*L
                c.move_to(hx,hy); c.line_to(ex,ey); st(c,18); c.move_to(hx,hy); c.line_to(ex,ey); st(c,8,'#dfe5ee'); c.save(); c.translate(ex,ey); c.rotate(b-math.pi/2); rr(c,-14,-20,64,40,14); col(c,'#8a5a33'); c.fill_preserve(); st(c,7); c.restore()
            c.move_to(100,70); c.curve_to(120,130,hx+40,hy-10,hx,hy); st(c,52); c.move_to(100,70); c.curve_to(120,130,hx+40,hy-10,hx,hy); st(c,36,vest); c.arc(hx,hy,28,0,7); col(c,pelle); c.fill_preserve(); st(c,7)
    braccia(0); rr(c,-34,-60,68,90,20); col(c,pelle); c.fill_preserve(); st(c,8)
    def busto(): c.move_to(-118,350); c.curve_to(-140,120,-130,20,-40,10); c.line_to(40,10); c.curve_to(130,20,140,120,118,350); c.close_path()
    busto(); col(c,vest); c.fill_preserve(); c.save(); c.clip()
    for q in range(-3,4): c.move_to(q*60-60,-20); c.line_to(q*60+80,360); c.move_to(q*60+60,-20); c.line_to(q*60-80,360)
    col(c,'#ffffff',.22); c.set_line_width(9); c.stroke(); c.restore(); busto(); st(c,9)
    c.save(); c.translate(0,-150+3*math.sin(t*3)); testa(c,pelle,t,cap=False,**k)
    if cuffia:
        c.move_to(-122,-56); c.curve_to(-120,-190,40,-260,190,-150); c.curve_to(230,-110,236,-60,222,-30); c.curve_to(180,-120,130,-120,120,-56); c.close_path(); col(c,'#6d7fd6'); c.fill_preserve(); st(c,9); rr(c,-134,-88,266,46,22); col(c,'#ffffff'); c.fill_preserve(); st(c,8); c.arc(222,-14,28,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
    else:
        c.arc(0,-44,116,math.pi,0); c.close_path(); col(c,capp); c.fill_preserve(); st(c,10); c.move_to(20,-60); c.curve_to(110,-78,190,-64,206,-34); c.curve_to(150,-40,90,-38,20,-40); c.close_path(); col(c,capp); c.fill_preserve(); st(c,9); c.arc(0,-162,12,0,7); col(c,capp); c.fill_preserve(); st(c,7)
    c.restore(); braccia(1); c.restore()
def swing(u):
    """u in secondi dal contatto: prima carica, poi colpo, poi finale"""
    if u<-.45: return .15
    if u<-.14: return lerp(.15,2.5,ease((u+.45)/.31))
    if u<0: return lerp(2.5,.0,((u+.14)/.14)**2)
    return lerp(0,-2.6,out(u/.22))
def volo(u,a,b,h): return lerp(a[0],b[0],u),lerp(a[1],b[1],u)-h*4*u*(1-u)
def colpo(c,u,a,b,h,r=20):
    if u<=0: palla(c,*a,r); return
    if u>=1: return
    palla(c,*volo(u,a,b,h),r,[volo(max(0,u-.022*n),a,b,h) for n in range(1,12)])
def bolla(c,t0,t,ls,y,s,ks,x=540): (c.save(),c.translate(515-540*.92,y*.08),c.scale(.92,.92),titolo(c,ls,y,s,back((t-t0)/.25),ks),c.restore()) if t>t0 else None
def zolle(c,u,x,y,v):
    if 0<u<.6:
        for n in range(8): a=-.4-n*.28; c.arc(x+v*math.cos(a)*u*420*(1+n%3*.3),y+math.sin(a)*u*420+900*u*u,11*(1-u),0,7); col(c,('#4b8f35','#6b4630')[n%2]); c.fill()
SCHE=[(120+((n*137)%330),(640+n*92)) for n in range(11)]; SCHE2=[(690+((n*151)%270),(690+n*138)) for n in range(7)]
def mappa(c,t,e):
    col(c,'#2f7d3f'); c.paint()
    for n in range(40): x,y=(n*263)%1080,(n*389)%1920; c.arc(x,y,46+(n*31)%40,0,7); col(c,'#2a7038'); c.fill()
    # sfondo Finlandia un po' diverso
    def riva(o): c.move_to(590+o,-20); c.curve_to(470+o,420,700+o,800,570+o,1180); c.curve_to(500+o,1480,640+o,1700,560+o,1960)
    riva(0); c.line_to(1100,1960); c.line_to(1100,-20); c.close_path(); col(c,'#3f8f6b'); c.fill()
    c.set_dash([34,40]); riva(0); st(c,20); riva(0); st(c,11,'#ffffff'); c.set_dash([])
    for lato,L,t0,passo in((0,SCHE,T(2,0,.0),.10),(1,SCHE2,T(2,1,.0),.10)):
        for n,(x,y) in enumerate(L):
            p=back((t-t0-n*passo)/.22) if t>t0+n*passo else 0
            c.save(); c.translate(x,y); c.rotate(.5*math.sin(n*3)); c.scale(1.7,.62); c.arc(0,0,50,0,7); c.restore(); col(c,'#8fd45f'); c.fill_preserve(); st(c,5,'#246b32')
            if p>.03:
                c.save(); c.translate(x,y); c.scale(p*1.15,p*1.15); c.move_to(0,8); c.line_to(0,-74); st(c,12); c.move_to(0,8); c.line_to(0,-74); st(c,5,'#ffffff'); c.move_to(2,-76); c.line_to(62,-54); c.line_to(2,-32); c.close_path(); col(c,'#ffcf33' if not lato else '#ffffff'); c.fill_preserve(); st(c,6); c.restore()
def conta(t,t0,n): return min(n,max(0,int((t-t0)/.10)+1))
def draw(c,t):
    i=max(j for j in range(7) if t>=S[j][0]-(.10 if j else 1)); e=t-S[i][0]+(.10 if i else 0); i=i if i<6 else 7
    if i==0:
        prato(c,t,540); asta(c,64,1040,420,'se',t,1,150,96); buca(c,905,1330,t,'fi',.9)
        t1,t2=.30,T(0,2,.30); u=(t-t1)/(t2-t1); golfista(c,215,1400,.70,t,swing(t-t1),1,bocca=-1 if t<t1 else 0,occhi='n' if t<t1 else 'g',gx=1,gy=-.5 if .1<u<.6 else 0)
        colpo(c,u,(352,1392),(905,1326),620,24); zolle(c,t-t1,352,1392,1)
        oro(c,215,410,104,12,s=1); oro(c,770,410,104,13,s=1)
        txt(c,'TIRA',215,268,80,st=INK,sw=24); txt(c,'ATTERRA',770,268,80,'#ffe08a',st=INK,sw=24)
        if 0<t-t2<.8: poof(c,905,1326,(t-t2)/.5,120); 
        if t>t2: p=back((t-t2)/.2); c.save(); c.translate(800,950); c.rotate(-.05); c.scale(p,p); txt(c,"+1 ORA!",0,0,110,'#ff5a4f',st='#ffffff',sw=26); c.restore()
    if i==1:
        entra(c,e); w=ease((t-T(1,2)+.35)/.5); xb=lerp(1500,540,w)
        prato(c,t,xb if w>0 else None)
        if w<1:
            x=lerp(520,190,w); s=lerp(1.02,.62,w); golfista(c,x,1430,s,t,.05,1,mazza=0 if w<.5 else 1,bocca=-2,occhi='f' if t<T(1,0,.9) else 'n')
            if t<T(1,1): p=back((e-.15)/.25) if e>.15 else .01; c.save(); c.translate(x,935); c.move_to(-52,-150); c.line_to(0,-20); c.line_to(52,-150); st(c,40); c.move_to(-52,-150); c.line_to(0,-20); c.line_to(52,-150); st(c,26,'#d8322e'); c.scale(p,p); c.arc(0,10,70,0,7); col(c,'#f7c948'); c.fill_preserve(); st(c,10); txt(c,'1°',0,32,62,INK); c.restore()
            q=back((t-T(1,0,.62))/.2) if t>T(1,0,.62) else 0
            if q and t<T(1,1): c.save(); c.translate(x,942); c.scale(q*.62,q*.62); [ (c.move_to(-170,-170*k_),c.line_to(170,170*k_),st(c,64),c.move_to(-170,-170*k_),c.line_to(170,170*k_),st(c,42,'#ff4a3d')) for k_ in(-1,1)]; c.restore()
        else: golfista(c,190,1430,.62,t,.05,1,bocca=-2,occhi='n',gx=1)
        if t<T(1,1): bolla(c,S[1][0]+.1,t,['COLPO DA RECORD?'],300,96,['#ffffff'])
        if w>0:
            asta(c,xb-250+0,1180,430,'se',t,1,210,136); asta(c,xb+150,1180,430,'fi',t,1,210,136)
            bolla(c,T(1,2),t,['1 CAMPO DA GOLF,','2 NAZIONI'],320,96,['#ffffff','#ffe08a'])
            if w==1: golfista(c,900,1430,.62,t+1,.05,-1,vest='#3d68a8',capp='#ffcf33',bocca=-2,occhi='n',gx=1)
    if i==2:
        entra(c,e); mappa(c,t,e); a=ease((t-T(2,2)+.1)/.35)
        for x,k,n,N,t0,nm in((250,'se',conta(t,T(2,0),11),11,T(2,0),'SVEZIA'),(770,'fi',conta(t,T(2,1),7),7,T(2,1),'FINLANDIA')):
            if t>t0-.05: p=back((t-t0+.05)/.25); c.save(); c.translate(x,300); c.scale(p,p); rr(c,-190,-120,380,300,34); col(c,'#fff6df'); c.fill_preserve(); st(c,10); bandiera(c,-160,-86,120,78,k,t,4); txt(c,str(n),84,-6,112,INK); txt(c,'buche',84,44,40,'#7a4a2b'); txt(c,nm,0,138,62,INK); c.restore()
        if a<=0 or 1: pass
        if a>0: col(c,INK,.45*a); c.rectangle(0,520,1080,1400); c.fill(); oro(c,250,850,170,12,s=back((t-T(2,2)+.1)/.3)); oro(c,775,850,170,12+ease((t-T(2,2,.45))/.6),s=back((t-T(2,2)+.1)/.3))
        if e>.3: p=back((e-.3)/.25); c.save(); c.translate(500,1290); c.scale(p,p); rr(c,-400,-90,800,180,34); col(c,INK); c.fill_preserve(); st(c,8,'#ffe08a'); txt(c,'Green Zone Golf',0,-8,68,'#ffe08a'); txt(c,'Haparanda (S) – Tornio (FIN)',0,58,44); c.restore()
    if i==3:
        entra(c,e); t1,t2=S[3][0]-.6,S[3][0]-.2; u=(t-t1)/(t2-t1); prato(c,t,540); asta(c,64,1040,420,'se',t,1,150,96); buca(c,905,1330,t,'fi',.9)

        if 1:
            v=ease((t-T(3,0)+.05)/.2); col(c,INK,.55*v); c.paint()
            sec=min(5,int((t-T(3,0))/.16)); p=back((t-T(3,0))/.25); c.save(); c.translate(285,760); c.scale(p,p); rr(c,-34,-216,68,60,14); col(c,'#d8322e'); c.fill_preserve(); st(c,10); c.arc(0,0,165,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,20); c.new_path(); c.arc(0,0,128,-math.pi/2,-math.pi/2+.52*cl((t-T(3,0))/.8)); st(c,24,'#3fa95a'); txt(c,f'{sec} s',0,38,108,INK); c.restore(); 
            txt(c,'in aria',285,1010,64,st=INK,sw=18)
            if t>T(3,1): h=12+ease((t-T(3,1,.1))/(T(3,1,.8)-T(3,1,.1))); oro(c,795,760,165,h,s=back((t-T(3,1))/.25)); 
            if t>T(3,1): txt(c,"per l'orologio",795,1120,56,'#ffe08a',st=INK,sw=17); bolla(c,T(3,1,.6),t,["UN'ORA INTERA"],420,104,['#ffe08a'])
    if i==4:
        entra(c,e); t1,t2=T(4,1,.35),T(4,2,.8); u=(t-t1)/(t2-t1); prato(c,t,540); asta(c,900,1040,420,'fi',t,1,140,90); buca(c,150,1330,t,'se',.9)
        golfista(c,865,1400,.70,t,swing(t-t1),-1,vest='#3d68a8',capp='#ffcf33',bocca=.3 if t<T(4,1) else 0,occhi='g' if u>0 else 'n',gx=1); colpo(c,u,(728,1392),(150,1326),560,24); zolle(c,t-t1,728,1392,-1)
        txt(c,'ATTERRA',230,268,80,'#ffe08a',st=INK,sw=24) if t>T(4,2) else None; txt(c,'TIRA',850,268,80,st=INK,sw=24)
        oro(c,850,410,104,13); oro(c,230,410,104,12,s=back((t-T(4,2))/.25) if t>T(4,2) else 0)
        if t<T(4,1): c.save(); c.translate(400,560); c.scale(1.2,1.2); c.move_to(110,0); c.line_to(-90,0); st(c,56); c.move_to(110,0); c.line_to(-90,0); st(c,32,'#ff5a4f'); c.move_to(-20,-80); c.line_to(-100,0); c.line_to(-20,80); st(c,56); c.move_to(-20,-80); c.line_to(-100,0); c.line_to(-20,80); st(c,32,'#ff5a4f'); c.restore()
        if 0<=t-t2<.5: poof(c,150,1326,(t-t2)/.5,120)
    if i==5:
        entra(c,e,q=.2); prato(c,t,540); buca(c,150,1330,t,'se',.9)
        # la pallina è già in buca, lui deve ancora tirare
        pr=t>T(5,0,.45); golfista(c,820,1440,.94,t,.1,-1,mazza=0,vest='#3d68a8',capp='#ffcf33',bocca=.55 if pr else -1,occhi='g' if pr else 'n',gx=1,gy=.2 if pr else .8)
        x,y=200,1000-10*abs(math.sin(t*7)); c.save(); c.translate(x+20,y); c.scale(1,1); c.move_to(-10,150); c.line_to(-60,270); c.line_to(50,150); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); st(c,9); rr(c,-170,-60,400,220,60); col(c,'#ffffff'); c.fill_preserve(); st(c,10); c.move_to(-28,140); c.line_to(-50,190); c.line_to(30,140); c.close_path(); col(c,'#ffffff'); c.fill(); txt(c,'Sono già',30,38,70,INK); txt(c,'qui!',30,118,78,'#d8322e'); c.restore(); palla(c,150,1312,30)
        for q in(-1,1): c.arc(150+q*11,1306,5,0,7); col(c,INK); c.fill()
        c.arc(150,1313,11,.2,math.pi-.2); st(c,4)
        if t<T(5,0,.45): pass
        bolla(c,S[5][0]+.05,t,["PER L'OROLOGIO È ARRIVATA",'PRIMA DI PARTIRE'],330,100,['#ffffff','#ffe08a'])
        if pr:
            for n,dx in enumerate((-90,0,90)): p=back((t-T(5,0,.45)-n*.07)/.2); c.save(); c.translate(570+dx,720+(20 if n!=1 else 0)); c.rotate(dx*.002); c.scale(max(.01,p),max(.01,p)); txt(c,'?',0,0,130,'#ff5a4f',st='#ffffff',sw=24); c.restore()
    if i==7:
        entra(c,e); prato(c,t,540); att=t>T(6,2); fine=t>T(6,3)-.05
        asta(c,60,1040,420,'se',t,1,150,96); asta(c,900,1040,420,'fi',t,1,140,90)
        golfista(c,215,1440,.78,t,.1,1,bocca=-2,occhi='n',gx=1,mazza=0); golfista(c,850,1440+(8*math.sin(t*22) if att and not fine else 0),.78,t,.1,-1,vest='#3d68a8',capp='#ffcf33',bocca=-1 if t>T(6,1,.6) else 0,occhi='n',gx=1,mazza=0)
        oro(c,270,410,104,12,s=1); oro(c,790,410,104,13,s=1)
        if t<T(6,2): p=back(e/.25); txt(c,"«ALL'UNA!»",530,268,100,'#ffffff',st=INK,sw=28) if p else 0
        else:
            if T(6,1,.5)<t: pass
            txt(c,'DI QUA',270,268,92,'#ffe08a',st=INK,sw=28) if fine else None; (txt(c,'O DI LÀ?',775,268,92,'#ffffff',st=INK,sw=28) if t>T(6,4)-.05 else None)
            if not fine: bolla(c,T(6,2),t,["L'UNA… DOVE?"],236,96,['#ffe08a'])
        if t>S[6][1]+.05: p=back((t-S[6][1]-.05)/.25); c.save(); c.translate(520,1440); c.scale(p,p); rr(c,-420,-62,840,124,62); col(c,'#ffcf33'); c.fill_preserve(); st(c,10); txt(c,'Al prossimo confine assurdo!',0,20,54,INK); c.restore()
eff=[(0,'pop'),(.30,'thud'),(.32,'whoosh'),(T(0,2,.30),'ding'),(S[1][0],'whoosh'),(T(1,0,.62),'thud'),(T(1,2)-.3,'whoosh')]+[(T(2,0)+n*.1,'tick') for n in range(11)]+[(T(2,1)+n*.1,'tick') for n in range(7)]+[(T(2,2),'pop'),(T(2,2,.6),'ding'),(T(3,0),'pop'),(T(3,1),'pop'),(T(3,1,.8),'ding'),(S[4][0],'whoosh'),(T(4,1,.35),'thud'),(T(4,1,.4),'whoosh'),(T(4,2,.8),'ding'),(S[5][0],'pop'),(T(5,0,.45),'boing'),(S[6][0],'whoosh'),(T(6,2),'pop'),(T(6,3),'tick'),(T(6,4),'tick'),(S[6][1]+.05,'ding')]
_v=base.sfx
def boing(): t=np.arange(int(.5*SR))/SR; return (.22*np.sin(2*np.pi*(190*t+22*np.sin(2*np.pi*11*t)*np.exp(-t*4)/11*3))*np.exp(-t*6)).astype(np.float32)
base.sfx=lambda k: boing() if k=='boing' else _v(k)
KS={'mezzogiorno','una','record','due','nazioni','undici','sette','svezia','finlandia','avanti','ora','prima','partire','mezzanotte','qua','là','contrario'}
_f=serie.firma; serie.firma=lambda c,W,x,y,*a:_f(c,W,60,110)
if __name__=='__main__':
    monta('golf',draw,vo,eff,'Jane Street',4,[0.02,.7,T(0,2,.6),T(1,0,.8),T(1,1,.7),T(1,2,.8),T(2,1,.5),T(2,2,.9),T(3,0,.8),T(3,1,.8),T(4,0,.7),T(4,1,.9),T(4,2,.7),T(5,0,.3),T(5,0,.8),T(6,1,.5),T(6,2,.6),T(6,4,.5),FIN-.2],KS)
