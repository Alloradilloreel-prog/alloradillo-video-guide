"""Primo Short in inglese (31/12/2026): la pietra di confine del 1819, raccontata senza dare per vera la storia del contadino (articolo 33430).
Uso: python3 farmer_en.py s [secondi…] provini | r video finale (+ _sm senza musica). VAR=0|1|2 tre primi fotogrammi."""
import sys, os
QUI=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(QUI,'..','..','..')
sys.path[:0]=[os.path.join(M,'posti_impossibili'),os.path.join(M,'motore_short')]
from serie import *
import contadino as K, serie
from contadino import cielo,terra,sasso,trattore,contad,spinge,mucca,bosco,fascia,campo
from allinea import Parlato
VAR=int(os.environ.get('VAR','0')); Yl='#ffe08a'
vo=Parlato(os.path.join(QUI,'voce_en'),[
 ('a',["A farmer|moves a rock…","and Belgium|gets bigger.","At least,|that's what|the world heard."]),
 ('a',["It was in his|tractor's way,","they said.","Small problem:","it marked|the French border."]),
 ('a',["Belgium gains|seven and a half feet.","Nobody seems|to notice."]),
 ('a',["Until three|history buffs","go looking for|old border stones.","They check|the map.","Then the stone.","It's in|the wrong spot."]),
 ('a',["The Belgian mayor|jokes he's happy:","his town grew.","The French mayor|figures they can","avoid|a border war."]),
 ('a',["But the story|doesn't add up.","The stone was|right up against|a tree.","Not exactly|tractor territory."]),
 ('a',["So who|moved it?","We'll probably|never know.","Any suspects?"])],v=1.1,gap=.2,coda=1.7,pausa=.3)
T,I=vo.T,vo.I; N=7; X0,X1=430,690
def pp(t,a,d=.25): return back((t-a)/d) if t>a else 0
def tit(c,righe,y,s,p=1,k=('#ffffff',Yl),r=0):
    if p<=0: return
    c.save(); c.translate(540,y); c.rotate(r); c.scale(p,p)
    for j,l in enumerate(righe): txt(c,l,0,j*s*1.12,s,k[j%len(k)],st=INK,sw=s*.28)
    c.restore()
def occhi(c,x,y,s,gx,gy=0,chiusi=False):
    for q in(-1,1):
        c.arc(x+q*30*s,y,24*s,0,7); col(c,'#ffffff' if not chiusi else '#aeb2ba'); c.fill_preserve(); st(c,7*s)
        if chiusi: c.move_to(x+q*30*s-22*s,y); c.line_to(x+q*30*s+22*s,y); st(c,7*s)
        else: c.arc(x+q*30*s+gx*10*s,y+gy*8*s,11*s,0,7); col(c,INK); c.fill()
def polvere(c,t,x,d=1):
    for n in range(5): u=(t*2.4+n/5)%1; c.arc(x-d*(60+u*110),1325-u*40,10+u*26,0,7); col(c,'#fff1d4',.8*(1-u)); c.fill()
def sagoma(c,x,p,f):
    """un sospettato: figura su cartoncino con il punto interrogativo"""
    if p<=0: return
    c.save(); c.translate(x,0); c.translate(0,900); c.scale(p,p); c.translate(0,-900)
    rr(c,-150,690,300,420,28); col(c,'#fff6df'); c.fill_preserve(); st(c,10); c.save(); rr(c,-150,690,300,420,28); c.clip(); f(c); c.restore(); rr(c,-150,690,300,420,28); st(c,10)
    c.arc(118,704,46,0,7); col(c,'#ff5a4f'); c.fill_preserve(); st(c,8); txt(c,'?',118,728,66,'#ffffff'); c.restore()
def draw(c,t):
    i=max(j for j in range(N) if t>=I(j)-(.08 if j else 9)); e=t-I(i)+(.08 if i else 0)
    if i==0:
        q=ease((t-.25)/(T(0,1,1)+.35-.25)); x=lerp(X0,X1,q); mv=0<q<1 or t<.25; campo(c,t,x)
        asta(c,110,1090,430,'be',t,1,lerp(190,270,q),lerp(126,180,q)); asta(c,lerp(800,880,q),1090,430,'fr',t,1,lerp(250,150,q),lerp(166,100,q))
        g=t>T(0,2)
        if VAR==1 and t<.3:
            sasso(c,560,1370,2.6); occhi(c,560,860,2.3,-1,.2); tit(c,['WHO','MOVED ME?'],300,150)
        elif VAR==2 and t<.3:
            sasso(c,760,1330,1.12,r=.12); trattore(c,400,1345,1.25,t,1,1); tit(c,['DID HE STEAL','FRANCE?'],300,124)
        else:
            sasso(c,x+(4*math.sin(t*40) if mv else 0),1330,1.12,r=.06*math.sin(t*16) if mv else 0)
            if q<1: spinge(c,x-232,1330,.62,t,1,x-74,1160,bocca=-1,occhi='n',gx=1)
            else: contad(c,x-215,1330,.62,t,(.3,.3) if not g else (.62+.12*abs(math.sin(t*5)),)*2,bocca=-2 if not g else 0,occhi='n' if not g else 'g',gx=1 if not g else 0)
            if mv: polvere(c,t,x)
            tit(c,['HE MOVES A ROCK…'],330,94)
            if t<T(0,2): tit(c,['BELGIUM GETS BIGGER'],436,82,k=[Yl])
            else: tit(c,['…OR SO THEY SAID'],440,92,pp(t,T(0,2)),k=['#ff8a7a'],r=-.03)
    if i==1:
        entra(c,e)
        if t<T(1,2)-.05:
            campo(c,t,690); per=1.25; f=((e+.15)%per)/per; sasso(c,690,1330,1.12,r=.05*math.sin(t*30) if .42<f<.68 else 0)
            x=lerp(170,330,ease(f/.42)) if f<.42 else lerp(330,170,ease((f-.42)/.5)); trattore(c,x,1345,1.12,t,1,f>.42)
            if .42<f<.8: c.save(); c.translate(600,870); z=1.25*back((f-.42)/.12); c.scale(z,z); txt(c,'DONK!',0,0,112,'#ff5a4f',st='#ffffff',sw=26); c.restore()
            tit(c,['THEY SAID…'],330,110,pp(t,T(1,1)))
        else:
            campo(c,t,540); sasso(c,540,1370,2.75)
            for x,k,n in((160,'be','BELGIUM'),(920,'fr','FRANCE')):
                p=pp(t,T(1,3),.3); 
                if p: c.save(); c.translate(x,640); c.scale(p,p); bandiera(c,-105,-70,210,140,k,t); txt(c,n,0,128,48,'#ffffff',st=INK,sw=16); c.restore()
            tit(c,['SMALL PROBLEM'],330,112,pp(t,T(1,2)),k=[Yl])
            u=t-T(1,3)-.3
            if u>0: z=1+.05*math.sin(u*9); c.save(); c.translate(540,1052); c.scale(z,z); c.save(); c.scale(1,.5); c.arc(0,20,205,0,7*cl(u/.5)); c.restore(); st(c,16,'#ff5a4f'); c.restore()
    if i==2:
        entra(c,e); q=ease((e-.1)/1.2); x=lerp(330,690,q); campo(c,t,x); tratti(c,[(330,892),(330,1300)],1,9,'#ffffff')
        asta(c,110,1020,360,'be',t,1,200,132); asta(c,900,1020,360,'fr',t,1,130,88)
        y=1130; c.move_to(330,y); c.line_to(x,y); st(c,34); c.move_to(330,y); c.line_to(x,y); st(c,20,'#f7c948')
        for n in range(int((x-330)/30)): c.move_to(330+n*30,y-10); c.line_to(330+n*30,y+(8 if n%3 else 14)); st(c,5)
        tit(c,['+7.5 FEET'],330,140,pp(t,T(2,0,1)),k=[Yl]); 
        if t>T(2,0,1)+.3: txt(c,'2.29 meters. On the ground, not on paper',540,416,44,'#ffffff',st=INK,sw=15)
        m=t-T(2,1); mucca(c,lerp(1500,800,ease((m+.25)/.4)),1250,.85,t)
        if m>.55: c.save(); c.translate(440,960); p=back((m-.55)/.2); c.scale(p,p); txt(c,'meh.',0,0,104,'#ffffff',st=INK,sw=26); c.restore()
    if i==3:
        entra(c,e); bosco(c,t); on=T(3,4); lam=t>on; map_=T(3,2)-.1<t
        tratti(c,[(360,960),(360,1960)],1,14,'#ffffff')
        if lam: sasso(c,360,1330,1.0,fant=1)
        sasso(c,690,1330,1.0)
        if t>on+.1:
            u=ease((t-on-.1)/.35)
            for lw,k in((26,INK),(13,'#ff5a4f')): c.move_to(620,1180); c.line_to(lerp(620,460,u),1180); st(c,lw,k); xx=lerp(620,460,u); c.move_to(xx+34,1146); c.line_to(xx,1180); c.line_to(xx+34,1214); st(c,lw,k)
        w=ease((e+.45)/2.3)
        if not map_: tit(c,['2021','3 HISTORY BUFFS'],320,100,pp(t,I(3)))
        for n,(xx,sp,vv,kk) in enumerate(((880,.50,'#2f8f6b','#d0563f'),(1000,.44,'#8a5bd1','#3b6db3'),(150,.47,'#d98a2e','#2f8f6b'))):
            x=lerp(xx+(520 if xx>500 else -420),xx,w); hop=abs(math.sin(t*9+n))*14*(1-w); pd=1290-hop+(n==1)*-30
            persona(c,x,pd,sp,t,vv,(.6,.1) if lam and xx>500 else (.1,.6) if lam else (.1,.1),occhi='g' if lam else 'n',bocca=.5 if lam else 0,gx=-1 if xx>500 else 1,gy=0 if t>T(3,3) or not map_ else -.6)
            def capp(c,kk=kk): c.translate(0,-78); c.arc(0,0,114,math.pi,0); c.close_path(); col(c,kk); c.fill_preserve(); st(c,10); c.arc(0,-112,20,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
            sulla_testa(c,x,pd,sp,capp,t=t)
        if map_:   # la mappa: la pietra e' disegnata sulla linea
            p=pp(t,T(3,2)-.1); c.save(); c.translate(540,560); c.rotate(-.03); c.scale(p,p); rr(c,-290,-190,580,380,18); col(c,'#f6e6bd'); c.fill_preserve(); st(c,10)
            col(c,'#e3b77a'); c.rectangle(-280,-180,250,360); c.fill(); col(c,'#b9d894'); c.rectangle(-30,-180,310,360); c.fill(); tratti(c,[(-30,-176),(-30,176)],1,8)
            txt(c,'BELGIUM',-160,-120,40,INK); txt(c,'FRANCE',140,-120,40,INK); sasso(c,-30,120,.62); 
            if t>T(3,4): 
                for lw,k in((30,INK),(16,'#ff5a4f')): c.move_to(140,-20); c.line_to(220,60); c.move_to(220,-20); c.line_to(140,60); st(c,lw,k)
                txt(c,"IT'S HERE",172,118,38,INK)
            c.restore()
        if lam: tit(c,['WRONG SPOT!'],300,126,pp(t,on),k=[Yl])
    if i==4:
        entra(c,e); fr=t>=T(4,2)-.05; q=ease((t-T(4,2)+.12)/.25)
        for lato in(0,1):
            c.save(); xs=lerp(1080,540,q); c.rectangle(0 if not lato else xs,-100,xs if not lato else 1080,2100); c.clip()
            cx=lerp(540,270,q) if not lato else 540+xs/2
            col(c,'#f5c935' if not lato else '#4a6fc4'); c.paint(); c.save(); c.translate(cx,900); c.rotate(t*.05*(1 if lato else -1))
            for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
            col(c,'#ffffff',.16); c.fill(); c.restore(); s_=lerp(1.02,.86,q)
            if not lato:
                r=abs(math.sin(t*11))*.6 if not fr else 0
                persona(c,cx,1520-abs(math.sin(t*11))*14*(not fr),s_,t,'#39405a',(.35,.35),bocca=.35+r if not fr else -2,occhi='f' if not fr else 'n',gx=1); fascia(c,cx,1520,s_,('#1a1a1a','#f7cf3c','#e0333f')); bandiera(c,cx-120,390,240,160,'be',t)
            else:
                def cap(c): c.move_to(-150,150); c.curve_to(-190,-170,190,-170,150,150); c.line_to(96,150); c.line_to(96,0); c.line_to(-96,0); c.line_to(-96,150); c.close_path(); col(c,'#8a4b2a'); c.fill_preserve(); st(c,10)
                sulla_testa(c,cx,1520,s_,cap,t=t); persona(c,cx,1520,s_,t,'#b8405e',(-.1,-.1),cap=False,bocca=0,occhi='n',gx=-1,gy=.1)
                def fr_(c): c.move_to(-118,-40); c.curve_to(-120,-160,120,-160,118,-40); c.curve_to(60,-96,-40,-100,-118,-40); c.close_path(); col(c,'#8a4b2a'); c.fill_preserve(); st(c,9)
                sulla_testa(c,cx,1520,s_,fr_,t=t); fascia(c,cx,1520,s_,('#2546a0','#ffffff','#e23a45')); bandiera(c,cx-75,430,150,100,'fr',t)
            c.restore()
        if q>.05: c.move_to(lerp(1080,540,q),-50); c.line_to(lerp(1080,540,q),2000); st(c,14)
        if T(4,1)-.05<t<T(4,2)-.1: tit(c,['+7.5 FEET!'],345,112,pp(t,T(4,1)-.05))
        if t>T(4,3): c.save(); c.translate(815,640); p=pp(t,T(4,3)); c.scale(p,p); txt(c,'no war, ok?',0,0,66,'#ffffff',st=INK,sw=20); c.restore(); tit(c,['(the legal border never moved)'],318,54,pp(t,T(4,2)+.3),k=['#ffffff'])
    if i==5:
        entra(c,e); bosco(c,t); a=t-T(5,1); tx=640
        # il tronco grosso contro cui sta la pietra, con il segno
        def tronco(x,w):
            c.move_to(x-w,-60); c.line_to(x-w*1.05,1150); c.curve_to(x-w*1.2,1270,x-w*1.7,1310,x-w*2,1330); c.line_to(x+w*2,1330); c.curve_to(x+w*1.7,1310,x+w*1.2,1270,x+w*1.05,1150); c.line_to(x+w,-60); c.close_path(); col(c,'#6e4a33'); c.fill_preserve(); st(c,11)
            for k in range(7): c.move_to(x-w*.6+k*w*.2,120+k*137%600); c.line_to(x-w*.6+k*w*.2,260+k*137%600); st(c,8,'#543624')
        tronco(tx,96)
        c.save(); c.translate(tx-22,1130); c.scale(.5,1); c.arc(0,0,64,0,7); c.restore(); col(c,'#e0b98a'); c.fill_preserve(); st(c,7)
        sasso(c,tx-150,1345,1.05,r=.05)
        if t>T(5,1,1):
            u=cl((t-T(5,1,1))/.5); c.save(); c.translate(tx-100,1200); c.scale(1,.95); c.arc(0,0,230,-1.2,-1.2+6.4*u); c.restore(); st(c,16,'#ff5a4f')
        if t>T(5,1,1)+.35:
            c.save(); c.translate(872,1010); s=pp(t,T(5,1,1)+.35); c.scale(s,s); txt(c,'its mark',0,0,60,'#ffffff',st=INK,sw=18); c.restore()
            for lw,k in((22,INK),(10,'#ffffff')): c.move_to(800,1035); c.line_to(690,1105); c.move_to(728,1106); c.line_to(690,1105); c.line_to(704,1070); st(c,lw,k)
        g=t-T(5,2)+.1
        if g>0:
            f=(g%1.3)/1.3; x=lerp(-330,140,ease(g/.5)) if g<.5 else 140+18*math.sin(t*22)*(f<.4)
            trattore(c,x,1360,1.0,t,1,1); tit(c,['A TRACTOR?','HERE?'],300,128,pp(t,T(5,2)))
        else: tit(c,['WAIT…'] if a<0 else ['UP AGAINST','A TREE'],330,128,pp(t,I(5) if a<0 else T(5,1)))
    if i==6:
        entra(c,e); z=t-T(6,2); s_=ease((z-.55)/.7)*(1 if z>0 else 0); x=540+150*s_; mv=0<s_<1; campo(c,t,x)
        tit(c,['WHO MOVED IT?'] if z<.9 else ['YOUR SUSPECT?'],330,112,pp(t,I(6)-.05 if z<.9 else T(6,2)+.9),k=[Yl])
        if z<0:
            sagoma(c,208,pp(t,T(6,0,1)),lambda c: contad(c,0,1290,.62,t,(.1,.1),bocca=0,occhi='n',gx=1))
            sagoma(c,540,pp(t,T(6,1)),lambda c: (c.translate(12,1000),c.scale(.5,.5),mucca(c,0,0,1,t)))
            sagoma(c,872,pp(t,T(6,1,1)),lambda c: (sasso(c,0,1080,1.25),occhi(c,0,850,1.15,-1)))
            sasso(c,540,1370,.82)
        else:
            sasso(c,x+(4*math.sin(t*40) if mv else 0),1370,2.1,r=.05*math.sin(t*18) if mv else 0)
            occhi(c,x,940,1.7,(-1 if z<.3 else 1 if z<.55 else 0) if not mv else 1,0,chiusi=.28<z<.34)
            if mv: polvere(c,t,x-60)
            if z>1.0: tit(c,['Follow for more true stories'],440,56,pp(t,T(6,2)+1.),k=['#ffffff'])
eff=[(.05,'pop'),(.3,'whoosh'),(T(0,1,1)+.4,'ding'),(T(0,2),'thud'),(I(1),'whoosh')]+[(I(1)-.23+.52+n*1.25,'dong') for n in range(2) if I(1)+.4+n*1.25<T(1,2)]+[(T(1,2),'pop'),(T(1,3),'pop'),(I(2),'whoosh'),(T(2,0,1),'pop'),(T(2,1)-.1,'boing'),(I(3),'whoosh'),(T(3,2)-.1,'pop'),(T(3,4),'ding'),(I(4),'whoosh'),(T(4,1),'pop'),(T(4,2)-.1,'whoosh'),(I(5),'whoosh'),(T(5,1,1),'thud'),(T(5,2)-.1,'whoosh'),(T(5,2)+.45,'dong'),(I(6),'whoosh'),(T(6,0,1),'pop'),(T(6,1),'pop'),(T(6,1,1),'pop'),(T(6,2),'pop'),(T(6,2)+.55,'thud')]
KS={'rock','belgium','bigger','border','1819','seven','nobody','tractors','map','wrong','spot','happy','war','tree','who','moved','suspects','story'}
_f=serie.firma
serie.firma=lambda c,W,x,y,a=1:_f(c,W,60,118,a)   # logo sopra i titoli
if __name__=='__main__':
    P=[.02,T(0,1,1)+.1,T(0,2)+.6,I(1)+.45,T(1,1)+.1,T(1,3)+.7,T(2,0,1)+.6,T(2,1)+.9,I(3)+.8,T(3,2)+.6,T(3,4)+.8,I(4)+.8,T(4,1)+.4,T(4,3)+.6,I(5)+.5,T(5,1,1)+.6,T(5,2)+1.1,T(6,1,1)+.6,T(6,2)+.3,vo.dur-.2]
    monta('farmer_en',draw,vo,eff,'Running Errands',5,P,KS)
