"""Pezzi dei due Short dell'1/1/2027: Norton in divisa, banconota, Campidoglio, ponte; chiesa di Kiruna sul carrello, telecomando, elefanti, casette."""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','2027-01-03','sorgenti'))
from comune04 import *
# ------------------------------------------------- Norton
NB=dict(cap='ricci',capk='#3a2a24',barba='piena',barbak='#3a2a24',vest='giacca',vk='#6b5a52',v2='#efe6d4',pk='#4a403c',w=98,naso='g',scarpe='#1d1a2b',fase=.5)
NI=dict(NB,vest='divisa',vk='#2f55a8',cappello='bombetta',ck='#3b2f38',cf='#f4c542',pk='#27355e')
def nort(c,x,y,s,t,rot=0,piume=1,**k):
    P_(c,x,y,s,NI,t,rot,**k)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); br=1.6*math.sin(t*2.1+.5); ys=-405
    for q in(-1,1):
        for z in range(5): c.rectangle(q*92-36+z*16,ys+30,10,30+4*math.sin(t*5+z)); fs(c,'#f2b632',4)
        rr(c,q*92-44,ys+8,88,28,13); fs(c,'#ffd23c',7)
    if piume:
        c.translate(60,-640+br)
        for a,kk,L in((.55,'#2f9e8f',150),(.2,'#ffffff',180),(-.12,'#d8323c',160)):
            c.save(); c.rotate(a+.04*math.sin(t*4+a*5)); poly(c,[(0,20),(-34,-40,-30,-L+20,6,-L),(40,-L+30,30,-40,0,20)]); fs(c,kk,8); c.move_to(0,10); c.line_to(4,-L+34); st(c,4); c.restore()
    c.restore()
def testina(c,x,y,s,t,occ='n',umore=1):
    c.save(); c.translate(x,y); c.scale(s,s); import omini; omini.testa(c,NI,t,occ=occ,umore=umore); c.restore()
def banconota(c,x,y,s,t,rot=0,viso=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-300,-150,600,300,16); f_(c,'#dff0d2',11); rr(c,-278,-128,556,256,10); st(c,6,'#4f8a5a')
    for q in(-1,1): txt(c,'50¢',q*200,-66,64,'#2f6b4f'); txt(c,'★',q*200,104,60,'#4f8a5a',f='DejaVu Sans')
    ell(c,0,6,112,116); fs(c,'#f7f2dc',7,'#4f8a5a')
    if viso: c.save(); ell(c,0,6,112,116); c.clip(); testina(c,0,46,.72,t); c.restore()
    txt(c,'NORTON I',0,-88,0.1,'#2f6b4f') if 0 else None
    for q in(-1,1): txt(c,'NORTON' if q<0 else 'PRIMO',q*194,14,35,'#2f6b4f')
    c.restore()
def cupola(c,x,y,s,t,viso=1,umore=0):
    """Campidoglio semplificato; (x,y)=centro della base"""
    c.save(); c.translate(x,y); c.scale(s,s); K='#f6f1e4'
    c.rectangle(-420,-210,840,210); forma(c,K,11,30); c.rectangle(-170,-270,340,270); forma(c,K,11,20); poly(c,[(-196,-270),(0,-350),(196,-270)]); fs(c,K,11)
    c.rectangle(-110,-440,220,96); forma(c,K,10,16); poly(c,[(-130,-440),(-130,-600,130,-600,130,-440)]); forma(c,'#dfe6ea',11,26); c.rectangle(-22,-622,44,70); fs(c,K,9); linea(c,[(0,-622),(0,-690)],8,'#f4c542',b=8)
    for j in range(5): rr(c,-146+j*64,-240,30,220,8); fs(c,'#e2dac6',7)
    for q in(-1,1):
        for j in range(3): rr(c,q*(222+j*72)-20,-160,40,90,8); fs(c,'#8fb4cc',7)
    if viso:
        for q in(-1,1):
            if (t%2.7)<.12: c.move_to(q*48-18,-500); c.line_to(q*48+18,-500); st(c,8); continue
            ell(c,q*48,-500,26,26); fs(c,'#ffffff',7); ell(c,q*48+7*math.sin(t*2),-498,11,12); fs(c,INK,0)
        c.move_to(-24,-458); c.line_to(24,-458); st(c,8)
    c.rectangle(-460,-16,920,26); fs(c,'#cfc6b4',9); c.restore()
def ponte(c,y,p=1.,k='#8d97a8',x0=-40,x1=1120,sch=0):
    """ponte sospeso: p = quanto è costruito"""
    X=lerp(x0,x1,p); c.save(); c.rectangle(x0-50,-2000,X-x0+50,4000); c.clip(); w=(10 if sch else 26); b=(0 if sch else 14); kk=('#2f5fa8' if sch else k)
    for tx in(x0+(x1-x0)*.28,x0+(x1-x0)*.72): linea(c,[(tx-26,y+190),(tx-20,y-330)],w,kk,b=b); linea(c,[(tx+26,y+190),(tx+20,y-330)],w,kk,b=b); [linea(c,[(tx-22,y-z),(tx+22,y-z-70)],w*.5,kk,b=b) for z in(60,170)]
    L=x1-x0; A,B=x0+L*.28,x0+L*.72
    c.move_to(x0,y-40); c.curve_to(x0+L*.14,y-70,x0+L*.22,y-200,A,y-330); c.curve_to(A+L*.14,y-10,B-L*.14,y-10,B,y-330); c.curve_to(x1-L*.22,y-200,x1-L*.14,y-70,x1,y-40); st(c,14 if not sch else 8,INK if not sch else kk)
    for j in range(1,30):
        u=j/30; xx=x0+L*u; z=(-40-290*max(0,(u/.28))**1.9) if u<.28 else (-40-290*max(0,((1-u)/.28))**1.9) if u>.72 else (-88-242*(abs(u-.5)/.22)**2); c.move_to(xx,y+z); c.line_to(xx,y); st(c,4,INK if not sch else kk)
    linea(c,[(x0,y),(x1,y)],22 if not sch else 8,kk,b=b); c.restore()
# ------------------------------------------------- Kiruna
OP=dict(cap='corti',capk='#c8873e',baffi='folti',bafk='#c8873e',vest='giacca',vk='#ff8a2e',v2='#ffe08a',bott='#ffffff',cappello='cuoco0',pk='#34507a',w=94,naso='l',scarpe='#3a2a20',fase=.9)
def oper(c,x,y,s,t,rot=0,**k):
    P_(c,x,y,s,OP,t,rot,**k); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); br=1.6*math.sin(t*2.1+.9); c.translate(0,-515+br)
    poly(c,[(-96,-46),(-104,-170,104,-170,96,-46)]); forma(c,'#ffd23c',9,20); rr(c,-118,-62,236,26,13); fs(c,'#ffd23c',8); rr(c,-18,-146,36,84,12); fs(c,'#ffe98a',6); c.restore()
def teleco(c,x,y,s,t,rot=0,lev=0):
    """(x,y) = centro; lev = levette spinte a destra"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); linea(c,[(70,-60),(110,-200)],9,'#c9cfda',b=9); ell(c,110,-206,15,15); fs(c,'#d8323c',7)
    rr(c,-150,-66,300,136,34); f_(c,'#2b3146',11)
    for q in(-1,1): ell(c,q*84,0,40,40); fs(c,'#48506c',8); d=lev+(9-lev*.2)*math.sin(t*3+q); linea(c,[(q*84,0),(q*84+d,-34)],14,'#e2464f',b=10); ell(c,q*84+d,-38,17,17); fs(c,'#e2464f',7)
    ell(c,0,-16,12,12); fs(c,'#7ee08a' if (t*3)%1<.6 else '#2f6b4f',5); c.restore()
def onde_r(c,x,y,t,n=3,k='#ffffff',an=0,s=1.):
    for j in range(n): r_=(50+j*44+44*((t*1.6)%1))*s; c.new_path(); c.arc(x,y,r_,an-.6,an+.6); st(c,11*s+5); c.new_path(); c.arc(x,y,r_,an-.6,an+.6); st(c,11*s,k)
RC='#b8342f'; TC='#4a3a42'
def chiesa(c,x,y,s,t,ruote=1,taglio=0,gira=0.,campo=0):
    """chiesa di legno rossa, a punta, larga 760; (x,y) = terra. ruote=1: sul carrello"""
    c.save(); c.translate(x,y); c.scale(s,s)
    if ruote:
        for j in range(12):
            xx=-418+j*76; ell(c,xx,-34,32,32); fs(c,'#2b2f3c',8); a=gira+j; [ (c.move_to(xx,-34),c.line_to(xx+20*math.cos(a+z*PI/2),-34+20*math.sin(a+z*PI/2)),st(c,6,'#aab2c0')) for z in range(4)]
        rr(c,-462,-106,924,54,12); f_(c,'#f2b632',10); [ (poly(c,[(-440+j*92,-56),(-410+j*92,-102),(-384+j*92,-102),(-414+j*92,-56)]),fs(c,'#2b2f3c',0)) for j in range(10)]; c.translate(0,-106)
    def assi(x0,y0,w,h):
        c.save(); c.rectangle(x0,y0,w,h); c.clip()
        for j in range(int(w/34)+1): c.move_to(x0+j*34,y0); c.line_to(x0+j*34,y0+h); st(c,4,'#8f2420')
        c.restore()
    c.rectangle(-360,-180,720,180); fs(c,RC,11); assi(-360,-180,720,180)
    # tre falde sovrapposte, sempre piu' strette
    for (w0,w1,yb_,yt) in((430,250,-160,-370),(300,150,-360,-560),(190,26,-550,-800)):
        poly(c,[(-w0,yb_),(-w1,yt),(w1,yt),(w0,yb_)]); forma(c,TC,11,34); c.move_to(-w0+8,yb_); c.line_to(w0-8,yb_); st(c,12,'#e9dcc3')
    for w_,y_ in((210,-370),(118,-560)):
        for j in range(5): xx=-w_+w_*2*(j+.5)/5; rr(c,xx-w_*.13,y_-4,w_*.26,0.1,0) if 0 else None
    for q in(-1,1):
        poly(c,[(q*150,-170),(q*150,-250),(q*210,-320),(q*270,-250),(q*270,-170)]); fs(c,RC,9); rr(c,q*210-30,-256,60,74,8); fs(c,'#ffe08a',8)
    poly(c,[(-110,-160),(-110,-290),(0,-430),(110,-290),(110,-160)]); forma(c,RC,11,20); assi(-106,-282,212,110)
    rr(c,-42,-310,84,96,40); fs(c,'#ffe08a',8); c.move_to(0,-310); c.line_to(0,-214); c.move_to(-42,-262); c.line_to(42,-262); st(c,7)
    rr(c,-56,-136,112,136,10); fs(c,'#6b2a1e',9); c.move_to(0,-136); c.line_to(0,0); st(c,6)
    for q in(-1,1):
        for z in(150,270): rr(c,q*z-32,-136,64,82,8); fs(c,'#ffe08a',8); c.move_to(q*z,-136); c.line_to(q*z,-54); st(c,5)
    linea(c,[(0,-800),(0,-900)],10,'#f4c542',b=10); linea(c,[(-30,-866),(30,-866)],10,'#f4c542',b=10)
    if taglio>0:
        c.save(); rr(c,-240*taglio,-420,480*taglio,400,24); f_(c,'#3a2430',12); rr(c,-240*taglio,-420,480*taglio,400,24); c.clip(); organo(c,0,-26,1.,t); c.restore()
    c.restore()
def organo(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); n=13
    for j in range(n): h=170+130*abs(math.cos(j*PI/(n-1))); xx=-198+j*33; rr(c,xx-13,-90-h+4*math.sin(t*9+j),26,h,12); fs(c,'#ffd98a',7); ell(c,xx,-120,7,10); fs(c,INK,0)
    rr(c,-220,-100,440,100,10); f_(c,'#8a5a33',9); rr(c,-120,-66,240,30,5); fs(c,'#ffffff',6); [ (c.move_to(-120+j*24,-66),c.line_to(-120+j*24,-36),st(c,4)) for j in range(1,10)]; c.restore()
def elef(c,x,y,s,k='#8f9ab0'):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-34,-10,18,40): rr(c,q-9,-30,18,32,5); fs(c,k,6)
    ell(c,4,-52,56,38); fs(c,k,7); ell(c,-50,-66,30,30); fs(c,k,7); c.move_to(-74,-62); c.curve_to(-98,-50,-92,-20,-84,-4); st(c,20); c.move_to(-74,-62); c.curve_to(-98,-50,-92,-20,-84,-4); st(c,10,k); ell(c,-32,-66,18,24); fs(c,'#a9b4c8',6); ell(c,-60,-72,5,5); fs(c,INK,0); c.restore()
CK=('#e2b04a','#4f8fc0','#c9584a','#6fae7e','#e9dcc3','#a86fa0')
def casetta(c,x,y,s,k,t=0,ruote=0,rot=0,occ=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if ruote:
        for q in(-80,0,80): ell(c,q,-22,24,24); fs(c,'#2b2f3c',8); ell(c,q+8*math.cos(t*5),-22+8*math.sin(t*5),6,6); fs(c,'#ffffff',0)
        rr(c,-130,-66,260,30,8); f_(c,'#f2b632',9); c.translate(0,-66)
    c.rectangle(-110,-170,220,170); forma(c,k,10,26); poly(c,[(-140,-164),(0,-290),(140,-164)]); forma(c,'#5a4650',10,20); rr(c,-24,-86,48,86,6); fs(c,'#6b3a2a',8)
    for q in(-1,1):
        rr(c,q*68-24,-136,48,48,6); fs(c,'#ffffff' if occ else '#ffe08a',7)
        if occ: ell(c,q*68+5*math.sin(t*3),-110,9,10); fs(c,INK,0)
    c.restore()
def prato(c,y=1250,k='#7fb56f'): grad(c,0,y,('#7fc4e6','#dff0ee')); c.rectangle(-20,y,1120,1940-y); f_(c,k,9)
def strada(c,y,h=190):
    c.rectangle(-20,y,1120,h); f_(c,'#6d7484',9); [ (rr(c,j*190-60,y+h/2-9,110,18,6),fs(c,'#ffffff',0)) for j in range(7)]
RE_=dict(cap='corti',capk='#d8d3cc',vest='giacca',vk='#2a3358',v2='#ffffff',cravatta='#f4c542',pk='#2a3358',w=90,naso='g',scarpe='#1d1a2b',fase=1.3)
def re(c,x,y,s,t,**k):
    P_(c,x,y,s,RE_,t,**k); c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,-584+1.6*math.sin(t*2.1+1.3)); corona(c,.86); c.restore()
def cappello_solo(c,x,y,s):
    """il cappello di Norton con le piume, senza testa; (x,y) = tesa"""
    import omini
    c.save(); c.translate(x,y); c.scale(s,s)
    for a,kk,L in((.55,'#2f9e8f',150),(.2,'#ffffff',180),(-.12,'#d8323c',160)): c.save(); c.translate(56,-60); c.rotate(a); poly(c,[(0,20),(-34,-40,-30,-L+20,6,-L),(40,-L+30,30,-40,0,20)]); fs(c,kk,8); c.move_to(0,10); c.line_to(4,-L+34); st(c,4); c.restore()
    c.translate(0,64); omini.cappello(c,NI,84,98); c.restore()
def pugno(c,x,y,r=34): ell(c,x,y,r,r); fs(c,'#f1c29a',10); [(c.move_to(x-r*.1,y-r*.45+j*r*.42),c.line_to(x+r*.6,y-r*.45+j*r*.42),st(c,5)) for j in range(3)]
