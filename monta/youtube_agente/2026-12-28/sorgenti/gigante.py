"""«Beffe vere» n. 1: il gigante di Cardiff (1869), il falso di un falso. Uso: python3 gigante.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from allinea import Parlato
Yl='#ffe08a'
def f_(c,k,w=9): col(c,k); c.fill_preserve(); st(c,w)
def titolo2(c,ls,y,s,p,ks):
    if p<=0: return
    c.save(); c.translate(530,y); c.scale(p,p)
    for j,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>880: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(j-(len(ls)-1)/2)*s*1.12+s*.35,q,ks[j],st=INK,sw=q*.28)
    c.restore()
G1,G2,G3='#b9b6ac','#96938a','#d6d3c8'
def gigante(c,x,y,s,r=0,k=None,occhi=0,mano=0,sorr=0,t=0,crepe=1):
    """statua: origine = fra i piedi, alta 1000. r=-90° -> sdraiata"""
    a,b,h=k or (G1,G2,G3); c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    for q in(-1,1): c.move_to(q*16,-420); c.curve_to(q*20,-250,q*22,-120,q*20,-40); c.line_to(q*24,0); c.line_to(q*104,0); c.curve_to(q*112,-30,q*84,-44,q*80,-60); c.curve_to(q*92,-200,q*112,-300,q*108,-430); c.close_path(); f_(c,a if q<0 else b,12)
    c.move_to(-120,-400); c.curve_to(-120,-560,-176,-640,-150,-760); c.curve_to(-120,-800,-60,-800,0,-800); c.curve_to(60,-800,120,-800,150,-760); c.curve_to(176,-640,120,-560,120,-400); c.curve_to(60,-372,-60,-372,-120,-400); c.close_path(); f_(c,a,12)
    c.save(); c.move_to(30,-796); c.curve_to(120,-800,176,-740,150,-660); c.curve_to(130,-560,120,-500,120,-400); c.curve_to(90,-390,70,-386,50,-386); c.curve_to(80,-520,80,-660,30,-796); c.close_path(); col(c,b); c.fill(); c.restore()
    c.move_to(-60,-640); c.curve_to(-30,-616,-10,-616,0,-640); c.curve_to(10,-616,40,-616,62,-640); st(c,9,'#7d7a72')
    # braccia
    for q in(-1,1):
        if q==1 and mano: P=((150,-740),(262,-800),(238,-960)); 
        else: P=((q*146,-740),(q*(226 if r==0 else 168),-560),(q*50,-486))
        for w,kk in((86,INK),(64,a if q<0 else b)): c.move_to(*P[0]); c.line_to(*P[1]); c.line_to(*P[2]); st(c,w,kk)
        if q==1 and mano: 
            c.arc(236,-990,42,0,7); f_(c,b,11); [ (c.move_to(236+v,-1020),c.line_to(236+v*1.5,-1062),st(c,30),c.move_to(236+v,-1020),c.line_to(236+v*1.5,-1062),st(c,14,b)) for v in(-22,0,22)]
    c.rectangle(-44,-850,88,70); col(c,b); c.fill()
    c.save(); c.translate(0,-914); c.scale(.92,1.12); c.arc(0,0,104,0,7); c.restore(); f_(c,a,12)
    c.save(); c.translate(0,-914); c.scale(.92,1.12); c.arc(0,0,98,-1.2,1.35); c.curve_to(60,40,60,-40,36,-92); c.close_path(); c.restore(); col(c,b); c.fill()
    for q in(-1,1):
        c.move_to(q*16,-950); c.line_to(q*62,-956 if not occhi else -968); st(c,13)
        if occhi==1 or(occhi==2 and q<0): c.arc(q*40,-920,22,0,7); f_(c,'#ffffff',7); c.arc(q*40+6*math.sin(t*2),-920,9,0,7); col(c,INK); c.fill()
        else: c.arc(q*40,-926,20,.2,math.pi-.2); st(c,8)
    c.move_to(-2,-930); c.curve_to(-22,-890,-16,-876,8,-876); st(c,9)
    if sorr: c.arc(0,-866,36,.3,math.pi-.3); st(c,9)
    else: c.move_to(-26,-844); c.line_to(28,-846); st(c,9)
    if crepe:
        for P in(((-90,-720),(-60,-690),(-74,-660)),((60,-560),(40,-530),(62,-500)),((-70,-300),(-46,-270),(-62,-236)),((-50,-990),(-30,-972),(-40,-950))): c.move_to(*P[0]); [c.line_to(*z) for z in P[1:]]; st(c,6,'#6f6c65')
        for u,v in((-20,-740),(-96,-560),(20,-440),(-60,-180),(70,-220),(56,-110),(-30,-880)): c.arc(u,v,6,0,7); col(c,'#7d7a72'); c.fill()
    c.restore()
def cappello(c,k,fas,h=130):
    c.move_to(-94,-74); c.line_to(-90,-74-h); c.line_to(90,-74-h); c.line_to(94,-74); c.close_path(); f_(c,k); c.rectangle(-92,-108,184,30); col(c,fas); c.fill(); rr(c,-146,-86,292,28,13); f_(c,k)
def bombetta(c,k): c.move_to(-98,-64); c.curve_to(-96,-196,96,-196,98,-64); c.close_path(); f_(c,k); rr(c,-140,-80,280,28,13); f_(c,k)
def cuffia(c,k):
    c.move_to(-122,-20); c.curve_to(-140,-190,140,-190,122,-20); c.curve_to(96,-90,-96,-90,-122,-20); c.close_path(); f_(c,k); c.move_to(-122,-20); c.curve_to(-96,-90,96,-90,122,-20); st(c,18,'#ffffff')
def baffi(c,k,g=1.):
    c.move_to(0,44); c.curve_to(-24,20,-74*g,22,-104*g,30-22*g); c.curve_to(-96*g,72,-26,78,0,56); c.curve_to(26,78,96*g,72,104*g,30-22*g); c.curve_to(74*g,22,24,20,0,44); c.close_path(); f_(c,k,6)
def barba(c,k):
    c.move_to(-114,10); c.curve_to(-120,130,-60,170,0,172); c.curve_to(60,170,120,130,114,10); c.curve_to(90,48,46,40,0,40); c.curve_to(-46,40,-90,48,-114,10); c.close_path(); f_(c,k,8); c.arc(0,62,24,.3,math.pi-.3); st(c,8)
def gente(c,x,p,s,t,k,vest,br=(0,0),spec=1,**kw):
    persona(c,x,p,s,t,vest,br,spec=spec,cap=False,**kw)
    D=[lambda c:(barba(c,'#7a4a2b'),bombetta(c,'#4a3b32')),lambda c:cuffia(c,'#e07a8a'),lambda c:(baffi(c,'#2b2430'),cappello(c,'#2f3350','#8fd0f0',90)),lambda c:(c.arc(0,-160,44,0,7),f_(c,'#d98a2f'),cuffia(c,'#d98a2f'))]
    sulla_testa(c,x,p,s,D[k%4],spec,t)
def impresario(c,x,p,s,t,br,spec=1,**kw):
    persona(c,x,p,s,t,'#d23c4a',br,spec=spec,cap=False,**kw); c.save(); c.translate(x,p-640*s); c.scale(s,s)
    for q in(-1,1): c.move_to(0,60); c.line_to(q*52,30); c.line_to(q*52,92); c.close_path(); f_(c,Yl,7)
    for j in range(3): c.arc(0,150+j*56,11,0,7); f_(c,Yl,5)
    c.restore(); sulla_testa(c,x,p,s,lambda c:(baffi(c,'#2b2430',1.15),cappello(c,'#2b2430','#ffd23c',150)),spec,t)
def sigari(c,x,p,s,t,br,spec=1,**kw):
    persona(c,x,p,s,t,'#4a6b5a',br,spec=spec,cap=False,**kw); c.save(); c.translate(x,p-640*s); c.scale(s,s); rr(c,-84,120,168,240,18); f_(c,'#e9dcc0',8); c.restore()
    sulla_testa(c,x,p,s,lambda c:(baffi(c,'#a86a34',1.0),bombetta(c,'#5b4030')),spec,t)
def tendone(c,x,y,s,k1,k2,t,ins=None,ki=INK):
    c.save(); c.translate(x,y); c.scale(s,s)
    c.move_to(-300,0); c.line_to(-280,-330); c.line_to(280,-330); c.line_to(300,0); c.close_path(); f_(c,k2,11); c.save(); c.move_to(-300,0); c.line_to(-280,-330); c.line_to(280,-330); c.line_to(300,0); c.close_path(); c.clip()
    for n in range(5): c.rectangle(-300+n*130,-340,65,350); col(c,k1); c.fill()
    c.restore(); c.move_to(-90,0); c.line_to(0,-250); c.line_to(90,0); c.close_path(); f_(c,'#3a2430',10)
    c.move_to(-330,-320); c.curve_to(-150,-380,-40,-480,0,-560); c.curve_to(40,-480,150,-380,330,-320); c.close_path(); f_(c,k1,11)
    for n in range(6): c.new_sub_path(); c.arc(-275+n*110,-322,55,0,math.pi); c.close_path(); f_(c,k2 if n%2 else k1,9)
    c.move_to(0,-556); c.line_to(0,-630); st(c,10); w=10*math.sin(t*5); c.move_to(0,-630); c.line_to(80,-606+w); c.line_to(0,-582); c.close_path(); f_(c,'#ffd23c',7); c.restore()
    if ins: c.save(); c.translate(x,y-388*s); rr(c,-190*s*1.2,-48,380*s*1.2,96,14); f_(c,'#fff6df',9); q=62; font(c,'Inter ExtraBold',q)
    if ins:
        while wid(c,ins)>420*s: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,ins,0,q*.36,q,ki); c.restore()
def prato(c,t,y=1000,ks=('#6db7e8','#b9e2f5','#f3fbff'),k='#86b85a'):
    grad(c,0,y,ks); [nuvola(c,a+t*9,b,s) for a,b,s in((200,560,.7),(860,640,.55))]
    c.move_to(-40,1960); c.line_to(-40,y); c.curve_to(240,y-70,700,y-30,1120,y-60); c.line_to(1120,1960); c.close_path(); f_(c,k,9)
def moneta(c,x,y,s,r=0): c.save(); c.translate(x,y); c.scale(s*max(.15,abs(math.cos(r))),s); c.arc(0,0,40,0,7); f_(c,'#ffd23c',8); txt(c,'50¢',0,12,32,'#8a5a10'); c.restore()
def pala(c,x,y,r,s=1.): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.move_to(0,0); c.line_to(0,-240); st(c,20); c.move_to(0,0); c.line_to(0,-240); st(c,10,'#9a5b2e'); c.move_to(-46,-10); c.line_to(46,-10); c.curve_to(48,70,20,100,0,112); c.curve_to(-20,100,-48,70,-46,-10); c.close_path(); f_(c,'#b9c0cc',8); c.restore()
def terra(c,y,k='#8a5a33',k2='#5d3a20'):
    grad(c,y,1960,(k,k2)); 
    for n in range(22): x=(n*197)%1080; yy=y+60+(n*143)%700; c.save(); c.translate(x,yy); c.scale(1.4,.8); c.arc(0,0,12+n%4*5,0,7); c.restore(); col(c,'#3f2716',.5); c.fill()
def notte(c,t,y):
    grad(c,0,y,('#101a40','#24336b','#46589a')); c.arc(840,520,70,0,7); col(c,'#fff3c0'); c.fill(); c.arc(812,504,60,0,7); col(c,'#1c2856'); c.fill()
    for n in range(26): c.arc((n*173)%1080,420+(n*97)%440,3+n%3,0,7); col(c,'#ffffff',.5+.5*math.sin(t*3+n)); c.fill()
if __name__=='__main__':
    vo=Parlato(_H+'/voce_gigante',[
     ('a',["Scavano un pozzo…","e trovano|un gigante!","Tre metri,|tutto di pietra."]),
     ('a',["Stato di New York,|1869.","È un uomo pietrificato,|dicono.","E la gente|fa la fila:","50 centesimi|a testa."]),
     ('a',["Invece l'aveva fatto|scolpire","un venditore|di sigari,","per beffare tutti.","Invecchiato|con l'acido…","e poi sepolto."]),
     ('b',["Un impresario furbo|vuole il gigante.","Gli dicono di no.","Allora se ne fa fare|una copia…","e annuncia|che il falso|è l'altro!"]),
     ('b',["I padroni|corrono dal giudice.","E il giudice,|si racconta,|risponde:","«Portatelo qui|a giurare|che è vero.»"]),
     ('b',["Oggi il gigante|è in un museo.","Ed è autentico:","un autentico falso."])],v=1.25,gap=.2,coda=1.4)
    I,T=vo.I,vo.T; FIN=vo.dur
    TA=[0,I(1),I(2),T(2,3),T(2,4),I(3),T(3,2),I(4),T(4,2),I(5)]
    def draw(c,t):
        i=max(j for j in range(10) if t>=TA[j]-(.04 if j else 1)); e=t-TA[i]; c.save(); entra(c,e+(0 if i else .3)) 
        if i==0:   # scavo: spaccato
            prato(c,t,640); d=ease((t-T(0,1)+.1)/.35); terra(c,770)
            c.move_to(150,760); c.line_to(200,1392); c.line_to(912,1392); c.line_to(960,760); c.close_path(); f_(c,'#5a3820',10); col(c,'#6d4527'); c.rectangle(206,1310,700,78); c.fill()
            BUCA=1
            for q,(x,k,sp) in enumerate(((330,0,1),(770,2,-1))):
                sh=0 if t>T(0,1) else abs(math.sin(t*5+q*1.5)); jump=60*abs(math.sin(cl((t-T(0,1))/.5)*math.pi))
                gente(c,x,1300-jump,.66,t,k,('#d9843b','#3f7fb8')[q],(.9,.9) if t>T(0,1) else (.15,.5),spec=sp,occhi='g',gx=.2,gy=1,bocca=.8 if t>T(0,1) else .3)
            gigante(c,905,1240,.70,-math.pi/2,occhi=0,t=t)
            if d<1:   # terra sopra: si vede solo un piede e il naso
                c.push_group(); c.move_to(372,1390); c.curve_to(380,1270,400,1180,470,1160); c.curve_to(520,1140,560,1170,600,1150); c.curve_to(700,1130,800,1180,850,1240); c.line_to(904,1390); c.close_path(); f_(c,'#7a4e2c',10); c.pop_group_to_source(); c.paint_with_alpha(1-d)
            for q,(x,sp) in enumerate(((330,1),(770,-1))):
                sh=abs(math.sin(t*5+q*1.5))
                if t<T(0,1): pala(c,x+sp*130,1140-60*sh,.5*sp-.5*sh*sp,.9)
            if t>T(0,2):
                p=ease((t-T(0,2))/.5); a,b=205,205+700*p
                c.move_to(a,1428); c.line_to(b,1428); st(c,22); c.move_to(a,1428); c.line_to(b,1428); st(c,10,Yl)
                for x in(a,b): c.move_to(x,1406); c.line_to(x,1450); st(c,22); c.move_to(x,1408); c.line_to(x,1448); st(c,10,Yl)
        if i==1:   # fiera
            prato(c,t,980); tendone(c,310,1240,1.0,'#d23c4a','#fff3dc',t,'IL GIGANTE')
            gigante(c,470,1326,.36,-math.pi/2,t=t); rr(c,90,1376,400,30,8); f_(c,'#8a5a33',9)
            for n in range(4):
                u=((t-TA[1])*.16+n*.25)%1; x=lerp(1150,560,u); gente(c,x,1390,.46,t+n,n,('#4f7fd0','#c46aa0','#3f9c8f','#e0a040')[n],(.1,.5+.2*math.sin(t*4+n)),spec=-1,occhi='g',gx=1,bocca=.3+.2*math.sin(t*5+n))
            if t>T(1,2):
                for n in range(7):
                    u=((t-T(1,2))*.9+n/7)%1; moneta(c,lerp(1010-n*20,545,u),930+60*u-170*math.sin(u*math.pi),.95,t*7+n)
        if i==2:   # laboratorio: scalpello
            grad(c,0,1330,('#c98a52','#e0ab73','#f0cb98')); grad(c,1330,1960,('#8a5a33','#5d3a20')); c.move_to(-10,1330); c.line_to(1100,1330); st(c,10)
            rr(c,70,560,300,130,12); f_(c,'#7a4a2b',9); txt(c,'SIGARI',220,648,64,Yl)
            for r in range(2): 
                rr(c,60,790+r*190,320,24,6); f_(c,'#7a4a2b',8)
                for n in range(3): rr(c,78+n*100,728+r*190,84,60,6); f_(c,('#c8453a','#d9a441','#4f8a6b')[(n+r)%3],7)
            gigante(c,750,1400,.92,0,('#e6dfd0','#cbc2ae','#fff'),t=t,crepe=0)
            k=abs(math.sin(t*7)); sigari(c,430,1420,.62,t,(.1,1.42+.12*k),occhi='g',gx=1,bocca=-2)
            x,y=598,880; c.save(); c.translate(x+40-16*k,y+10); c.rotate(1.2); rr(c,-8,-70,18,120,5); f_(c,'#b9c0cc',7); c.restore()
            for n in range(6): u=(t*2.2+n/6)%1; c.rectangle(640-60*u*(n%3),880+400*u*u-60*u,14,12); f_(c,'#fff6e0',4)
        if i==3:   # acido
            grad(c,0,1330,('#3d5a4a','#5b8068','#8db39a')); grad(c,1330,1960,('#5d4a3a','#3a2c22')); c.move_to(-10,1330); c.line_to(1100,1330); st(c,10)
            q=ease(e/.9); m=lambda a,b:mixc(a,b,q); gigante(c,690,1400,.92,0,(m('#e6dfd0',G1),m('#cbc2ae',G2),'#fff'),t=t,crepe=q>.5)
            sigari(c,250,1420,.62,t,(.0,1.5),occhi='g',gx=1,gy=-.4,bocca=-2)
            c.save(); c.translate(436,850); c.rotate(1.95); c.move_to(-16,-90); c.line_to(16,-90); c.line_to(16,-40); c.line_to(62,60); c.line_to(-62,60); c.line_to(-16,-40); c.close_path(); f_(c,'#a8f06a',9); c.restore(); txt(c,'ACIDO',330,770,56,'#d9ff9a',st=INK,sw=12)
            for n in range(6): u=(t*1.6+n/6)%1; c.arc(524+30*u,856+(u*u)*150,11,0,7); f_(c,'#a8f06a',5)
            for n in range(7): u=(t*.7+n/7)%1; c.new_sub_path(); c.arc(520+n*40,900-u*300+n%3*150,18+u*44,0,7); col(c,'#e9ffd6',.5*(1-u)); c.fill()
        if i==4:   # sepolto di notte
            notte(c,t,800); terra(c,800,'#5a4030','#2e2018'); c.move_to(0,800); c.line_to(1080,800); st(c,10)
            c.move_to(150,800); c.line_to(200,1400); c.line_to(900,1400); c.line_to(950,800); c.close_path(); f_(c,'#3a281c',9)
            y=lerp(980,1270,out(e/.45)); gigante(c,900,y,.70,-math.pi/2,t=t)
            for n in range(24):
                u=cl((e-.35-n*.035)/.4); 
                if u>0: x=210+(n*137)%680; c.arc(x,lerp(760,1370-(n%4)*46,u*u),34+n%3*10,0,7); f_(c,'#7a5236',6)
            sh=math.sin(t*7); sigari(c,170,800,.40,t,(.2,.7+.2*sh),occhi='g',gx=.8,gy=.6,bocca=-2); pala(c,268,740+18*sh,1.0,.6)
            c.arc(930,740,46,0,7); col(c,'#ffd76a',.35); c.fill(); rr(c,908,704,44,72,8); f_(c,'#ffe08a',8); c.arc(930,700,18,math.pi,0); st(c,8)
        if i==5:   # impresario
            grad(c,0,1960,('#7a2f5c','#b0456a','#e88a6a')); c.save(); c.translate(540,900); c.rotate(t*.06)
            for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
            col(c,'#ffffff',.10); c.fill(); c.restore(); c.rectangle(-10,1390,1100,600); f_(c,'#5a2440',9)
            no=t>T(3,1); gigante(c,770,1400,.92,0,t=t)
            impresario(c,270,1410,.68,t,(.1,.2) if no else (.35,.75+.15*math.sin(t*8)),occhi='g' if no else 'n',gx=1,bocca=.35*abs(math.sin(t*9)) if not no else 0)
            if not no:
                for n in range(3): c.save(); c.translate(474+n*8,985-n*22); c.rotate(-.2); rr(c,-70,-34,140,68,8); f_(c,'#8fce7a',7); txt(c,'$',0,18,50,'#2f6b34'); c.restore()
            else: c.save(); p=back((t-T(3,1))/.22); c.translate(330,585); c.rotate(-.14); c.scale(p,p); rr(c,-190,-120,380,240,24); f_(c,'#fff6df',12); txt(c,'NO!',0,66,190,'#d8232f'); c.restore()
        if i==6:   # due tendoni
            prato(c,t,980,('#ffb86b','#ffd9a0','#fff1d6'),'#c9a24e'); an=T(3,3); u=ease((t-an+.1)/.4)
            tendone(c,286,1210,.86,'#d23c4a','#fff3dc',t,'QUELLO VERO?' if t<an else 'FALSO!',INK if t<an else '#d8232f')
            p=back(e/.35); tendone(c,800,1210,.86*max(.05,p),'#3f7fb8','#fff3dc',t+1,'LA COPIA' if t<an else 'IL VERO!',INK if t<an else '#1f7a4a'); poof(c,800,1000,e/.5,240)
            gigante(c,440,1366,.33,-math.pi/2,t=t); gigante(c,975,1366,.33*max(.05,p),-math.pi/2,('#c3c0b6','#a09d94','#fff'),t=t)
            if t>an-.05: impresario(c,545,1420,.48,t,(1.0,.4),occhi='n',gx=-1,bocca=.4+.3*math.sin(t*13))
        if i in(7,8):   # tribunale
            grad(c,0,1330,('#6b4030','#8a5640','#a86f50')); 
            for n in range(6): rr(c,n*190-20,430,170,560,10); st(c,8,'#5a3426')
            grad(c,1330,1960,('#5a3426','#3a2018')); c.move_to(-10,1330); c.line_to(1100,1330); st(c,10)
            # giudice al banco alto
            c.save(); c.translate(260,1010 if i==7 else 1010); s=.80; c.save(); c.translate(0,-640*s+230); c.scale(s,s); corpo(c,SK,'#2b2738',(.1,.75+.2*(abs(math.sin(t*9)) if i==7 and e<1.2 else 0))); c.move_to(-40,14); c.line_to(0,130); c.line_to(40,14); c.close_path(); f_(c,'#ffffff',7)
            c.translate(0,-150+3*math.sin(t*3)); 
            testa(c,SK,t,bocca=.5*abs(math.sin(t*10)) if t>T(4,1) else 0,occhi='n',cap=False,gx=.9)
            c.move_to(-126,10); c.curve_to(-150,-190,150,-190,126,10); c.curve_to(104,-110,-60,-120,-126,10); c.close_path(); f_(c,'#dcd8d0');
            for q in(-1,1): c.new_sub_path(); c.arc(q*44,-18,34,0,7); st(c,7,'#c9a24e')
            c.restore(); c.restore(); rr(c,30,900,470,500,16); f_(c,'#7a4a2b',12); rr(c,70,960,390,300,10); st(c,8,'#5a3420'); txt(c,'GIUDICE',265,1130,68,Yl,st=INK,sw=14)
            if i==7:
                for n,x in enumerate((690,900)): u=out(e/.6); gente(c,lerp(1300,x,u),1410-20*abs(math.sin(e*12))*(1-u),.70,t+n,(3,2)[n],('#8a5bb0','#4f8a5b')[n],(.9 if n==0 else .2,.3),spec=-1,occhi='g',gx=1,bocca=.5*abs(math.sin(t*12+n)) if t<T(4,1) else 0)
            else:
                y=lerp(2300,1440,back(cl(e/.45),)) if e<.45 else 1440+4*math.sin(t*3); gigante(c,745,y,.84,0,occhi=1,mano=1,t=t)
                rr(c,560,1180,380,260,12); f_(c,'#8a5a33',12); [ (rr(c,590+q*110,1210,90,190,6),st(c,7,'#5a3420')) for q in range(3)]
                if e>.7: txt(c,'LO GIURO!',690,505,76,'#ffffff',st=INK,sw=18) if t>T(4,2,1) else None
        if i==9:   # museo
            grad(c,0,1300,('#2f6f7a','#4a97a0','#8cc7c6')); grad(c,1300,1960,('#e8dcc4','#b9a888')); c.move_to(-10,1300); c.line_to(1100,1300); st(c,10)
            for x in(110,970): c.rectangle(x-44,470,88,830); f_(c,'#f3ead8',10); rr(c,x-70,430,140,46,8); f_(c,'#f3ead8',10)
            c.move_to(540,-100); c.line_to(170,1080); c.line_to(910,1080); c.close_path(); col(c,'#fff6cf',.25); c.fill()
            a=T(5,1); fa=T(5,2); rr(c,120,1140,840,250,14); f_(c,'#7a4a3a',12)
            gigante(c,905,1008,.74,-math.pi/2,occhi=2 if t>fa+.35 else 0,sorr=t>fa+.35,t=t)
            if t>a: p=back((t-a)/.25); c.save(); c.translate(540,1262); c.scale(p,p); rr(c,-320,-86,640,172,14); f_(c,'#ffe9a0',9); txt(c,'AUTENTICO',0,-10 if t>fa else 24,74,INK); (txt(c,'FALSO',0,66,78,'#d8232f') if t>fa else None); c.restore()
        c.restore()
        if i==0: titolo2(c,["CHI C'È NEL POZZO?"],300,92,1,[Yl]) if t<T(0,1) else titolo2(c,['UN GIGANTE!'] if t<T(0,2) else ['3 METRI DI PIETRA'],300,118 if t<T(0,2) else 98,back((t-T(0,1))/.2),[Yl])
        if i==1: titolo2(c,['STATO DI NEW YORK,','1869'] if t<T(1,1) else ['«PIETRIFICATO!»'] if t<T(1,2) else ['50 CENTESIMI'],300,104 if t>T(1,1) else 84,1,[Yl]*2)
        if i==2: titolo2(c,['E INVECE…'] if t<T(2,1) else ['ERA UNA BEFFA!'],300,104,1,[Yl])
        if i==3: titolo2(c,['INVECCHIATO…'],300,104,1,[Yl])
        if i==4: titolo2(c,['…E SEPOLTO'],300,104,1,[Yl])
        if i==5: titolo2(c,['«LO VOGLIO!»'],300,110,1,[Yl]) if t<T(3,1) else None
        if i==7: titolo2(c,['DAL GIUDICE!'],300,104,1,['#ffffff'])
        if i==6: titolo2(c,['UNA COPIA!'] if t<T(3,3) else ['«IL FALSO È','QUELLO!»'],290,104,1,[Yl]*2)
        if i==9: titolo2(c,['OGGI: AL MUSEO'],300,104,1,['#ffffff']) if t<T(5,1) else None
    eff=[(.15,'tick'),(.75,'tick'),(T(0,1)-.12,'thud'),(T(0,1)+.05,'ding'),(T(0,2),'whoosh'),(TA[1],'whoosh'),(T(1,2),'ding'),(T(1,3),'ding'),(TA[2],'tick'),(TA[2]+.45,'tick'),(TA[2]+.9,'tick'),(TA[2]+1.35,'tick'),(TA[3],'pop'),(TA[4],'whoosh'),(TA[4]+.45,'thud'),(TA[5],'whoosh'),(T(3,1),'thud'),(TA[6],'pop'),(T(3,3),'ding'),(TA[7],'thud'),(TA[7]+.35,'thud'),(TA[8]+.1,'whoosh'),(TA[8]+.45,'thud'),(TA[9],'whoosh'),(T(5,1),'pop'),(T(5,2),'thud'),(T(5,2)+.35,'ding')]
    KS={'gigante','pietra','1869','fila','50','centesimi','sigari','beffare','acido…','acido','sepolto','no','copia…','copia','falso','altro','giudice','giurare','museo','autentico','pietrificato'}
    _cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,520,1510,s,m,acc,ks)
    serie.firma=lambda *a:None
    X=[]
    for n in range(10): b=TA[n+1] if n<9 else FIN; X+=[TA[n]*.72+b*.28+(.0 if n else -0),TA[n]*.2+b*.8]
    X[0]=.02; monta('gigante',draw,vo,eff,'Candy Apple Town',3,X+[FIN-.3],KS)
