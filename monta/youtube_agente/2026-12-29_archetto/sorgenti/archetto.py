"""«Chi ha preso l'archetto?»: enigma con la scena R02 del gioco di Tobia (non è nel libro). Uso: python3 archetto.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from allinea import Parlato
vo=Parlato(_H+'/voce_archetto',[
 ('a',["Uno di questi tre|ha appena rubato|un archetto da violino.","Chi?"]),
 ('c',["Chi l'ha toccato|ha una polvere bianca|sulle dita.","La fornaia dice:|«È farina!»","L'imbianchino dice:|«È calce!»"]),
 ('d',["Poi arriva il cane,|annusa la fornaia,","e sente solo pane.","Hai sei secondi."]),
 ('muto',6.2),
 ('b',["È il numero due!","La sarta|ha le dita azzurre:|è gesso.","La fornaia|sa di pane.","Resta lui.","Altro che calce:|quella è la polvere|dell'archetto!"]),
 ('b',["Il prossimo ladro|ti aspetta|sul nostro sito."])],v=1.16,gap=.16,coda=1.3)
I,T=vo.I,vo.T; FIN=vo.dur; Yl='#ffe08a'; RO='#ff5a4f'
SC=C.ImageSurface.create_from_png(_H+'/scena.png'); CA=C.ImageSurface.create_from_png(_H+'/spacco.png'); K=2.2
# coordinate nella scena originale 1152x864
P=[(348,330),(566,300),(780,335)]                       # volti
M=[[(355,528),(436,522)],[(484,520),(652,515)],[(697,522),(786,527)]]  # mani
def titolo2(c,ls,y,s,p,ks):
    if p<=0: return
    c.save(); c.translate(530,y); c.scale(p,p)
    for j,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>880: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(j-(len(ls)-1)/2)*s*1.12+s*.35,q,ks[j],st=INK,sw=q*.28)
    c.restore()
# inquadrature: centro x,y nella scena e larghezza visibile
LARGA=(566,470,640); 
def mano(k,l=250): return ((M[k][0][0]+M[k][1][0])/2,500,l)
def cam(t):
    k=[(0,(566,440,700)),(1.6,LARGA),(I(1),LARGA),(I(1)+.5,(566,500,560)),(T(1,0,2)-.45,(566,500,560)),(T(1,0,2)-.05,mano(2)),(T(1,1)-.15,mano(2)),(T(1,1)+.25,mano(0)),(T(1,2)-.1,mano(0)),(T(1,2)+.3,mano(1,300)),(I(2)-.1,mano(1,300)),(I(2)+.35,(400,470,420)),(T(2,2)-.1,(400,470,400)),(T(2,2)+.35,LARGA),(I(4)-.05,(566,480,600)),(I(4)+.3,(566,430,430)),(T(4,1)-.1,(566,430,430)),(T(4,1)+.3,mano(2)),(T(4,2)-.1,mano(2)),(T(4,2)+.3,mano(0)),(T(4,3)-.1,mano(0)),(T(4,3)+.3,(566,400,380)),(T(4,4)-.1,(566,400,380)),(T(4,4)+.35,mano(1,290)),(I(5)-.1,mano(1,270)),(I(5)+.4,LARGA),(FIN+1,(566,470,600))]
    for (a,u),(b,w) in zip(k,k[1:]):
        if a<=t<b: q=ease((t-a)/max(.01,b-a)); return [lerp(m,n,q) for m,n in zip(u,w)]
    return k[-1][1]
Y0,YA=0,1920
def numero(c,x,y,n,acc,p=1): c.save(); c.translate(x,y); c.scale(p,p); c.arc(0,0,50,0,7); col(c,Yl if acc else '#ffffff'); c.fill_preserve(); st(c,9); txt(c,str(n),0,24,68,INK); c.restore()
def cerchio(c,x,y,r,p,k=RO):
    for w,h in((26,INK),(14,k)): c.new_path(); c.save(); c.translate(x,y); c.rotate(-1.2); c.arc(0,0,r,0,2*math.pi*cl(p)); c.restore(); c.set_line_cap(C.LINE_CAP_ROUND); st(c,w,h)
def draw(c,t):
    i=max(j for j in range(6) if t>=I(j)-(.05 if j else 1)); e=t-I(i)
    cx,cy,w=cam(t); s=1080/w; cy=cl(cy,960/s if 1920/s<864 else 432,864-960/s if 1920/s<864 else 432)
    col(c,'#2c1c12'); c.paint(); g=lambda x,y:(540+(x-cx)*s,yb+(y-cy)*s); yb=960
    # sfondo: la scena ingrandita e scura, davanti la scena vera
    if 864*s<1920:
        c.save(); z=1920/864*1.08; c.translate(540,960); c.scale(z/K,z/K); c.translate(-576*K,-432*K); c.set_source_surface(SC,0,0); c.paint(); c.restore(); col(c,'#20130b',.72); c.paint()
    c.save(); c.translate(540-cx*s,yb-cy*s); c.scale(s/K,s/K); c.set_source_surface(SC,0,0); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
    al=960-432*s
    if al>0:
        for y in(yb-cy*s,yb+(864-cy)*s): c.rectangle(-10,y-7,1100,14); col(c,Yl); c.fill()
    # fascia scura per i titoli
    G=C.LinearGradient(0,0,0,520); G.add_color_stop_rgba(0,.1,.05,.02,.85); G.add_color_stop_rgba(.6,.1,.05,.02,.55); G.add_color_stop_rgba(1,.1,.05,.02,0); c.set_source(G); c.rectangle(0,0,1080,520); c.fill()
    G=C.LinearGradient(0,1330,0,1920); G.add_color_stop_rgba(0,.1,.05,.02,0); G.add_color_stop_rgba(.4,.1,.05,.02,.6); G.add_color_stop_rgba(1,.1,.05,.02,.85); c.set_source(G); c.rectangle(0,1330,1080,590); c.fill()
    # numeri sul petto (solo con l'inquadratura larga)
    if w>=400:
        for k in range(3):
            x,y=g(P[k][0],P[k][1]+88); 
            if -60<x<1140: numero(c,x,y,k+1,k==1 and i>=4,cl(w/640,.8,1.05))
    if i==1 and t>I(1)+.6 and t<T(1,0,2)-.45:   # tutte le mani
        for q,(k,j) in enumerate(((0,0),(0,1),(1,0),(1,1),(2,0),(2,1))):
            x,y=g(*M[k][j]); cerchio(c,x,y,40*s,(t-I(1)-.6-q*.12)/.3,Yl)
    if i==2:                                  # Spacco annusa la fornaia
        p=ease((t-I(2))/.5)*(1-ease((t-T(2,2)+.22)/.12)); q=CA.get_width(); z=620/q; x,y=g(400,640); dx=9*math.sin(t*22) if t>I(2)+.5 else 0
        if p>.02:
            c.save(); c.translate(728,1235); c.scale(p*.78,p*.78); c.arc(0,0,262,0,7); col(c,'#fff6df'); c.fill_preserve(); st(c,24); c.arc(0,0,262,0,7); st(c,11,Yl); c.arc(0,0,250,0,7); c.clip()
            z=430/q; c.translate(8+dx*.4,14+4*abs(math.sin(t*11))); c.scale(-z,z); c.translate(-q/2,-CA.get_height()/2); c.set_source_surface(CA,0,0); c.paint(); c.restore()
            if t>I(2)+.5:
                for j in range(3):
                    u=(t*1.6+j*.33)%1; c.arc(585-34*u,1300-10*j-26*u,6+7*u,0,7); col(c,'#ffffff',(1-u)*.9*p); c.fill()
        if t>T(2,1) and t<T(2,2): titolo2(c,['SOLO PANE'],300,128,back((t-T(2,1))/.2),[Yl])
    if i==4:
        if t>T(4,4)+.35:
            for j in(0,1): x,y=g(*M[1][j]); cerchio(c,x,y,43*s,(t-T(4,4)-.35-j*.15)/.3)
        elif t>T(4,2): pass
    if i==0: titolo2(c,['CHI HA RUBATO',"L'ARCHETTO?"],270,104,1,['#ffffff',Yl])
    if i==1: (titolo2(c,['CHI LO TOCCA SI SPORCA','DI POLVERE BIANCA'],270,66,1,['#ffffff',Yl]) if t<T(1,0,2)-.3 else None) if t<T(1,1)-.05 else titolo2(c,['«È FARINA!»'],1290,118,back((t-T(1,1,1))/.2),['#ffffff']) if t<T(1,2)-.05 else titolo2(c,['«È CALCE!»'],1290,118,back((t-T(1,2,1))/.2),['#ffffff'])
    if i==3:
        r=max(1,6-int(e)); f=e%1; p=1+.18*(1-out(f/.3)); c.save(); c.translate(530,270); c.scale(p,p); c.arc(0,0,100,0,7); col(c,INK); c.fill(); c.arc(0,0,84,-math.pi/2,-math.pi/2+2*math.pi*(1-cl(e/6))); c.set_line_width(15); col(c,Yl); c.stroke(); txt(c,str(r),0,40,112); c.restore()
        if e>.4: c.save(); p=back((e-.4)/.25); c.translate(520,1462); c.scale(p,p); txt(c,'indizio:',0,-22,62,'#ffffff',st=INK,sw=18); txt(c,'la numero 1 sa di pane',0,50,62,Yl,st=INK,sw=18); c.restore()
    if i==4:
        if t<T(4,1)-.05: titolo2(c,['È IL NUMERO 2!'],270,100,1,[Yl])
        elif t<T(4,2)-.05: titolo2(c,['GESSO AZZURRO'],1290,94,back((t-T(4,1)-.25)/.2),['#bfe0ff'])
        elif t<T(4,3)-.05: titolo2(c,['SOLO PANE'],1290,100,back((t-T(4,2)-.25)/.2),[Yl])
        elif t<T(4,4)-.05: titolo2(c,['RESTA LUI'],270,110,1,[Yl])
        else: titolo2(c,['È LA POLVERE',"DELL'ARCHETTO!"],1312,84,back((t-T(4,4,1))/.2),['#ffffff',Yl])
    if i==5: titolo2(c,['UN ALTRO CASO,','GRATIS'],230,92,back((e-.3)/.2) if e>.3 else 0,['#ffffff',Yl]); c.save(); p=back((e-.9)/.25); 
    if i==5 and e>.9:
        c.translate(530,420); c.scale(p,p); rr(c,-400,-52,800,104,52); col(c,Yl); c.fill_preserve(); st(c,8); txt(c,'alloradillo.com/giochi',0,21,60,INK)
    if i==5: c.restore()
eff=[(T(0,1),'pop'),(I(1)+.6,'pop'),(T(1,1)+.1,'whoosh'),(T(1,2)+.1,'whoosh'),(I(2),'whoosh'),(T(2,1),'pop')]+[(I(3)+k,'tick') for k in range(6)]+[(I(4),'ding'),(T(4,1)+.1,'whoosh'),(T(4,2)+.1,'whoosh'),(T(4,3),'thud'),(T(4,4)+.35,'pop'),(I(5)+.9,'ding')]
KS={'chi','bianca','farina','calce','pane','sei','due','azzurre','gesso','lui','archetto','dellarchetto','sito','polvere'}
serie.firma=lambda *a:None
_cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,520,1500,s,m,acc,ks)
if __name__=='__main__':
    print('durata',round(FIN,1),[round(I(q),2) for q in range(6)])
    monta('archetto',draw,vo,eff,'Little Samba',6,[.05,T(0,1)+.25,I(1)+1.4,T(1,1)+1,T(1,2)+1,I(2)+1,T(2,1)+.6,I(3)+2.4,I(4)+.8,T(4,1)+1,T(4,2)+.7,T(4,3)+.6,T(4,4)+1.2,I(5)+1.6],KS)
