"""Joshua Norton (1859), «L'ha fatto davvero» n. 3. Uso: python3 norton.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune05 import *
VAR=int(os.environ.get('VAR',0))
vo=Parlato(_H+'/voce_norton',[
 ('a',["Paga il pranzo|con soldi|che si è inventato lui.","E glieli accettano."]),
 ('a',["San Francisco,|1859.","Joshua Norton|ha perso tutto","per un carico|di riso.","Un giorno entra|nella redazione|di un giornale","e consegna|un annuncio:","«Sono l'imperatore|degli Stati Uniti.»","E glielo pubblicano."]),
 ('c',["Si mette la divisa","e comincia|a governare.","Abolisce|il Congresso.","Che però|resta dov'è."]),
 ('b',["Poi, nel 1867,","un agente lo prende|per matto","e lo arresta.","I giornali|protestano.","Il capo della polizia|lo libera","e gli chiede scusa.","E da quel giorno|gli agenti,","quando lo incontrano,","gli fanno il saluto."]),
 ('b',["E i suoi ordini?","Uno, almeno,|è una buona idea:","un ponte|fino a Oakland.","Lo costruiscono|più di sessant'anni|dopo."]),
 ('b',["Al suo funerale|vanno circa|diecimila persone.","Niente male,","per un imperatore|senza impero."]),
 ('b',["Domani:","un uomo guida|una chiesa","con il telecomando."])],v=1.21,gap=.1,coda=.45)
giornale=Z.giornale; I,T=vo.I,vo.T; FIN=vo.dur
OS=dict(cap='calvo',capk='#5a3b26',baffi='su',vest='camicia',vk='#d9e4ea',v2='#ffffff',grembiule='#ffffff',pk='#4a403c',w=100,naso='g',fase=1.2)
RD=dict(cap='riga',capk='#8a5a34',baffi='folti',vest='camicia',vk='#f2e6c8',v2='#ffffff',occhiali=1,pk='#4a403c',w=88,naso='l',fase=2.1)
PO=dict(cap='corti',capk='#7a4a2b',baffi='folti',vest='divisa',vk='#3a4158',cappello='kepi',ck='#2b3146',cf='#f4c542',pk='#2b3146',w=96,naso='g',scarpe='#1d1a2b',fase=1.7)
PQ=dict(PO,capk='#c8873e',baffi=None,w=86,naso='p',fase=2.9); CP=dict(PO,capk='#d8d3cc',w=108,vk='#2b3146',cappello=None,cap='calvo',fase=.2)
def sala(c,k1='#e9b872',k2='#c98a4a'):
    grad(c,0,1330,(k1,k2)); 
    for x in range(-20,1100,150): c.move_to(x,0); c.line_to(x,1330); st(c,5,'#b57a3e')
    rr(c,90,470,250,300,12); f_(c,'#bfe0f2',12,1); c.move_to(215,470); c.line_to(215,770); c.move_to(90,620); c.line_to(340,620); st(c,9)
    c.rectangle(-20,1330,1120,640); f_(c,'#8a5a3a',9)
def tavolo(c,y=1420,x0=180,x1=900):
    linea(c,[(x0+60,y),(x0+60,y+330)],34,'#8a5a33'); linea(c,[(x1-60,y),(x1-60,y+330)],34,'#8a5a33'); rr(c,x0-40,y-30,x1-x0+80,60,16); f_(c,'#ffffff',11); [ (c.rectangle(x0-30+j*80,y-24,40,48),col(c,'#d8323c',.75),c.fill()) for j in range(int((x1-x0+60)/80))]; rr(c,x0-40,y-30,x1-x0+80,60,16); st(c,10)
def piatto(c,x,y,t):
    ell(c,x,y,120,26); fs(c,'#ffffff',9); ell(c,x,y-22,74,34); fs(c,'#b5653a',8); [ (ell(c,x-30+j*30,y-46,16,12),fs(c,'#7fb56f',5)) for j in range(3)]
    for j in range(3): c.move_to(x-30+j*30,y-70); c.curve_to(x-14+j*30+6*math.sin(t*3),y-96,x-46+j*30,y-116,x-30+j*30,y-146); st(c,8,'#ffffff')
def citta(c,t,y=1150):
    grad(c,0,y,('#8fc4dd','#f6e3c0')); r=random.Random(6); K=('#c9805a','#e0c48a','#8fae9a','#b56a5a','#d9d2c0')
    for j in range(6): x=-30+j*190; h=330+(j*131)%200; c.rectangle(x,y-h,180,h); fs(c,K[j%5],10); c.rectangle(x-10,y-h-26,200,32); fs(c,scuro(K[j%5],.2),9); [rr(c,x+24+a*78,y-h+40+b*110,50,70,5) or fs(c,'#fff0c0',7) for a in range(2) for b in range(3) if 130+b*110<h]
    c.rectangle(-20,y,1120,1940-y); f_(c,'#b59a78',9)
def nave(c,x,y,s,t):
    c.save(); c.translate(x,y+8*math.sin(t*2)); c.scale(s,s); [linea(c,[(q,-60),(q,-420)],14,'#7a4a2f',b=10) for q in(-130,60)]
    for q in(-130,60): poly(c,[(q+6,-400),(q+150,-330,q+150,-210,q+6,-130)]); forma(c,'#fff6df',9,20)
    poly(c,[(-290,-90),(300,-90),(220,40),(-220,40)]); forma(c,'#8a4a2f',11,24); c.restore()
def sacco(c,x,y,s,pieno=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); poly(c,[(-90,0),(-120,-90,-100,-190,-50,-210),(50,-210),(100,-190,120,-90,90,0)]); forma(c,'#d9b98a',10,22); txt(c,'RISO',0,-80,58,INK); c.restore()
def dom(c,x,y,s,p=1.,rot=0,l=("IO SONO","L'IMPERATORE")):
    if p<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*p,s*p); c.rectangle(-170,-210,340,420); f_(c,'#fff6df',10); txt(c,l[0],0,-120,48,INK); txt(c,l[1],0,-66,42,'#d8323c'); [ (c.move_to(-130,-10+j*40),c.line_to(130 if j%2 else 60,-10+j*40),st(c,8,'#b9ae98')) for j in range(5)]; c.restore()
def saluta(c,x,y,s,t,P,q=1,**k): P_(c,x,y,s,P,t,umore=0,mani=((-120,-170),(92,-560)) if q>0 else ((-92,-560),(120,-170)),**k)
def draw(c,t):
    i=max(j for j in range(7) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        d=T(0,1)
        if t<d:
            sala(c)
            if VAR==0:
                c.translate(540,455); c.scale(1.2,1.2); c.translate(-540,-455)
                P_(c,815,1560,1.5,OS,t,gx=-.9,gy=.2,occ='g',umore=0,b=.45,mani=((-120,-300),(140,-250))); nort(c,270,1600,1.4,t,umore=1,gx=.6,mani=((-130,-200),(118,-330))); tavolo(c); piatto(c,850,1396,t); dx=14*math.sin(t*3.2); banconota(c,610+dx,1050,.72,t,-.06); pugno(c,436+dx,1138)
            if VAR==1:
                c.save(); c.translate(540,960); q=1.5+.03*t; c.scale(q,q); banconota(c,0,0,1.05,t,-.05); c.restore(); linea(c,[(540,1900),(560,1230)],150,NI['vk']); ell(c,560,1225,76,70); fs(c,'#f1c29a',11)
            if VAR==2:
                nort(c,540,2080,2.5,t,umore=1,gx=.2,mani=((-170,-300),(140,-300))); banconota(c,540,1310,1.15,t,.03*math.sin(t*3))
        else: c.translate(540,455); c.scale(1.2,1.2); c.translate(-540,-455); sala(c); u=out((t-d)/.4); P_(c,815,1560,1.5,OS,t,gx=-.5,gy=.5,umore=1,mani=((-10,-313),(140,-250))); nort(c,270,1600,1.4,t,umore=1,gx=.6,mani=((-130,-200),(150,-250))); X=lerp(610,660,u); banconota(c,X,1060,.72,t,-.06*(1-u)); pugno(c,X+186,1092); tavolo(c); piatto(c,850,1396,t)
    elif i==1:
        h,r_,g,a,s_,p=T(1,1),T(1,2),T(1,3),T(1,4),T(1,5),T(1,6)
        if t<h:
            grad(c,0,1000,('#8fc4dd','#f6e3c0')); c.move_to(-20,1000); c.curve_to(200,860,420,830,560,900); c.curve_to(760,800,920,840,1100,960); c.line_to(1100,1100); c.line_to(-20,1100); c.close_path(); f_(c,'#8fae8a',8); [casetta(c,x,y,.5,CK[j%6]) for j,(x,y) in enumerate(((180,930),(300,900),(420,890),(640,900),(760,880),(880,900)))]
            c.rectangle(-20,1040,1120,900); f_(c,'#4f8a9a',9); onde(c,t,1080,1900); P_(c,545,1385+8*math.sin(t*2),.82,NB,t,umore=1,gx=-.5,mani=((-170,-470),(150,-250)),ditini=True); [sacco(c,x,1370+8*math.sin(t*2),.62) for x in(360,720)]; nave(c,lerp(560,540,cl(e)),1420,1.3,t)
        elif t<g:
            grad(c,0,1300,('#8b97ad','#c3cad4')); c.rectangle(-20,1300,1120,660); f_(c,'#8a7a6a',9); q=cl((t-r_)/.3) if t>r_ else 0
            P_(c,330,1500,1.5,NB,t,umore=-1,gx=.5,gy=.4,mani=((-150,-190),(140,-190)) if t<r_ else ((-200,-240),(200,-240)))
            if t<r_: [ell(c,690+j*70,1450-abs(math.sin(t*3+j))*40,26,26) or fs(c,'#f4c542',8) for j in range(0)]; timbro(c,'FALLITO',700,800,110,t,h+.15)
            else: sacco(c,780,1500,1.35,rot=.0); sacco(c,640,1540,1.1,rot=-.1); sacco(c,930,1540,1.1,rot=.1); sacco(c,790,1230,1.1)
        elif t<s_:
            grad(c,0,1300,('#d9c9a6','#bfa67a')); [ (giornale(c,160+j*380,560,.3,'',"",0)) for j in range(0)]; c.rectangle(600,420,360,330); f_(c,'#fff6df',10); txt(c,'GIORNALE',780,520,58,INK); [ (c.move_to(640,570+j*40),c.line_to(920,570+j*40),st(c,8,'#b9ae98')) for j in range(4)]
            c.rectangle(-20,1300,1120,660); f_(c,'#8a6a4a',9); u=out((t-g)/.8); P_(c,820,1460,1.4,RD,t,gx=-.7,occ='g' if t>a else 'n',mani=((-110,-250),(140,-250))); P_(c,lerp(-160,290,u),1540-16*abs(math.sin(t*9))*(u<1),1.5,NB,t,umore=1,gx=.7,mani=((-130,-190),(190,-330)) if t>a else ((-130,-190),(120,-230)))
            rr(c,560,1290,560,60,12); f_(c,'#7a4a2f',10); c.rectangle(590,1350,500,280); f_(c,'#8f5a38',10)
            if t>a-.3: dom(c,610,1060,.62,1,.04*math.sin(t*3))
        elif t<p:
            grad(c,0,1920,('#ffce5a','#f08a3a')); c.save(); c.translate(540,1000); c.rotate(t*.06)
            for q in range(14): c.move_to(0,0); c.arc(0,0,1500,q*PI/7,q*PI/7+PI/14); c.close_path()
            col(c,'#ffffff',.22); c.fill(); c.restore(); P_(c,540,1710,1.9,NB,t,umore=1,mani=((-200,-470),(150,-300)),ditini=True,b=parla(t,vo,1,(s_,p)))
        else:
            grad(c,0,1920,('#5a6f8f','#2f3f5e')); q=back((t-p)/.35); giornale(c,540,960,1.12*max(.05,q),'BULLETIN',"«Sono l'imperatore degli Stati Uniti»",-.05+.5*(1-min(1,q)),fig=lambda c:(c.scale(.4,.4),pers(c,NB,t,umore=1)),t=t)
    elif i==2:
        g,a,r_=T(2,1),T(2,2),T(2,3)
        if t<g: sala(c,'#b9a0d8','#8f76b5'); nort(c,540,1560,1.4,t,umore=1,mani=((-170,-210),(170,-210))); poof(c,540,1060,(t-I(2))/.5,420)
        elif t<a: citta(c,t); nort(c,540,1540-20*abs(math.sin(t*6)),1.36,t,umore=1,gx=1,mani=((-140,-200),(190,-470)))
        else:
            grad(c,0,1250,('#8fd0ee','#e6f4f2')); c.rectangle(-20,1250,1120,700); f_(c,'#7fb56f',9); cupola(c,540,1290,1.06,t); nort(c,230,1660,.95,t,umore=1 if t<r_ else -1,gx=.5,gy=-.8,mani=((-130,-190),(170,-470)) if t<r_ else ((-130,-190),(130,-190)))
            if t<r_: timbro(c,'ABOLITO',560,800,170,t,a+.25)
            else: u=(t-r_); c.save(); c.translate(560,800+900*u*u*1.4); c.rotate(-.1+u*1.1); font(c,'Inter ExtraBold',170); w=wid(c,'ABOLITO'); rr(c,-w/2-34,-156,w+68,228,14); col(c,'#fff6df',.92); c.fill_preserve(); st(c,12,'#c8322e'); txt(c,'ABOLITO',0,0,170,'#c8322e'); c.restore()
    elif i==3:
        m,a,g,l,s_,d=T(3,1),T(3,2),T(3,3),T(3,4),T(3,5),T(3,6)
        if t<a: citta(c,t); nort(c,330,1540,1.34,t,umore=0,gx=.6,occ='g' if t>m else 'n'); u=out((t-I(3))/.9); P_(c,lerp(1300,790,u),1540,1.45,PO,t,umore=2,gx=-.7,occ='g',mani=((-230,-360),(130,-200)))
        elif t<g: muro(c); nort(c,540,1530,1.34,t,umore=-1,gx=.5*math.sin(t*3),mani=((-150,-330),(150,-330))); sbarre(c,y0=520,y1=1560)
        elif t<l:
            grad(c,0,1920,('#d8624a','#8f2f38'))
            for j,(x,y,r_,T_) in enumerate(((330,760,-.14,'LIBERATELO!'),(740,1010,.1,'VERGOGNA!'),(380,1290,-.05,'INGIUSTO!'))):
                q=pp(t,g+.02+j*.16); giornale(c,x,y,.62*q,'GIORNALE',T_,r_)
        elif t<d:
            muro(c); k=t>s_; P_(c,790,1540,1.5,CP,t,umore=-1,gx=-.7,rot=-.16*ease((t-s_)/.35) if k else 0,mani=((-30,-300),(30,-290)) if k else ((-230,-330),(130,-190))); nort(c,lerp(430,300,ease((t-l)/.5)),1540,1.34,t,umore=1 if k else 0,gx=.6)
            if not k: sbarre(c,y0=520,y1=1560,n=3,x0=60,x1=430-360*ease((t-l)/.6))
        else:
            citta(c,t); v=T(3,8); x=lerp(-160,540,cl((t-d)/(vo.F(3)+.1-d))); f=saluta
            for j,(xx,P) in enumerate(((140,PO),(925,PQ))): (saluta(c,xx,1330,1.15,t,P,-1) if t>v-.15 else P_(c,xx,1330,1.15,P,t,umore=0,gx=-.5,occ='g'))
            nort(c,x,1690-22*abs(math.sin(t*6)),1.08,t,umore=1,gx=.6,mani=((-140,-190),(170,-250)))
    elif i==4:
        b,o,k=T(4,1),T(4,2),T(4,3)
        if t<b: grad(c,0,1920,('#4a5f8f','#26304f')); [dom(c,x,y,1.1,pp(t,I(4)+j*.1),r_,('ORDINE',q)) for j,(x,y,r_,q) in enumerate(((290,760,-.12,'N. 1'),(780,820,.1,'N. 2'),(350,1190,.07,'N. 3'),(760,1250,-.08,'N. 4')))]
        elif t<k:
            sala(c,'#d9c9a6','#bfa67a'); nort(c,230,1780,1.2,t,umore=1,gx=.8,gy=-.9,mani=((-130,-190),(170,-470))); c.save(); c.translate(540,690); c.rotate(.02); p=pp(t,b)*.94; c.scale(p,p); c.rectangle(-420,-250,840,500); f_(c,'#fff6df',12); c.save(); c.rectangle(-410,-240,820,480); c.clip(); ponte(c,70,cl((t-b-.2)/1.4),x0=-380,x1=380,sch=1) if 0 else None; c.scale(.66,.66); ponte(c,90,cl((t-b-.1)/1.3),x0=-600,x1=600,sch=1); c.restore()
            if t>o: etich(c,'OAKLAND',270,200,46,'#d8323c',p=pp(t,o+.3)); etich(c,'SAN FRANCISCO',-190,200,46,'#2f6fc0',p=pp(t,o+.1))
            c.restore()
        else:
            grad(c,0,1100,('#ffb07a','#ffe6b8')); sole(c,830,620,80,t); c.move_to(-20,1100); c.curve_to(250,900,500,1000,700,960); c.curve_to(850,930,1000,1000,1100,1040); c.line_to(1100,1200); c.line_to(-20,1200); c.close_path(); f_(c,'#8fae8a',8); c.rectangle(-20,1120,1120,820); f_(c,'#4f8a9a',9); onde(c,t,1170,1900); ponte(c,1060,1,x0=-60,x1=1140)
            for j in range(4): x=(t*190+j*330)%1300-100; rr(c,x-46,1014,92,36,12); fs(c,CK[j],7); rr(c,x-26,992,52,30,10); fs(c,'#bfe0f2',6); [ (ell(c,x+q*26,1050,11,11),fs(c,INK,0)) for q in(-1,1)]
    elif i==5:
        n=T(5,1); citta(c,t,960); rr(c,420,800,220,260,10); f_(c,'#d9d2c0',11); rr(c,350,720,360,90,40); f_(c,'#8f2f4a',11); cappello_solo(c,530,716,1.15); k=('#3a3148','#2b3146','#4a403c','#3b2f38'); r=random.Random(8); nn=[7,6,6,5,5]
        for a in range(5):
            y=1030+a*150; s=.62+.13*a
            for b in range(nn[a]):
                x=(b+.5)*1080/nn[a]+(40 if a%2 else -20)+6*math.sin(t*1.5+b+a); ell(c,x,y+150*s,112*s,120*s); fs(c,k[(a+b)%4],9); ell(c,x,y,58*s,64*s); fs(c,('#5a3b26','#2b1c14','#c8873e','#8d8a92')[(a*3+b)%4],8)
                [ (ell(c,x+q*58*s,y+8,12*s,16*s),fs(c,'#e9b892',6)) for q in(-1,1)]
    else:
        grad(c,0,1150,('#7fc4e6','#dff0ee')); c.rectangle(-20,1150,1120,800); f_(c,'#7fb56f',9); strada(c,1230,160); chiesa(c,600+e*26,1340,.74,t,gira=t*2); oper(c,215,1560,1.25,t,umore=1,gx=.6,gy=-.3,mani=((-30,-290),(70,-290))); teleco(c,240,1560-290*1.25+10,.62,t); rr(c,244,420,560,82,40) if e>.6 else None; (f_(c,'#d8323c',10),txt(c,'segui per la prossima',524,478,48)) if e>.6 else None
    c.restore()
    if i==0: titolo2(c,[['QUESTI SOLDI','LI HA INVENTATI LUI'],['QUANTO','VALE?'],['OFFRO IO.','COI MIEI SOLDI']][VAR],300,104,1,['#ffffff',Yl]); serie_tag(c,"L'HA FATTO DAVVERO · 3",120)
    if i==1:
        if t<T(1,1): tit(c,t,I(1),['SAN FRANCISCO','1859'],['#ffffff',Yl],116)
        elif t<T(1,2): tit(c,t,T(1,1),['JOSHUA NORTON'],[Yl],110)
        elif t<T(1,3): tit(c,t,T(1,2),['COLPA DEL RISO'],[Yl],110)
        elif t<T(1,5): tit(c,t,T(1,3),['UN ANNUNCIO…'],['#ffffff'],110)
        elif t<T(1,6): tit(c,t,T(1,5),['IMPERATORE','DEGLI STATI UNITI!'],['#d8323c' if 0 else '#ffffff',Yl],108)
        else: tit(c,t,T(1,6),['PUBBLICATO!'],[Yl],130)
    if i==2: tit(c,t,T(2,0),['NORTON PRIMO'],[Yl],116) if t<T(2,2) else tit(c,t,T(2,2),['IL CONGRESSO'],['#ffffff'],112) if t<T(2,3) else tit(c,t,T(2,3),['SEMPRE LÌ'],[Yl],130)
    if i==3:
        if t<T(3,1): tit(c,t,I(3),['1867'],[Yl],160)
        elif t<T(3,2): tit(c,t,T(3,1),['«È MATTO»'],['#ffffff'],130)
        elif t<T(3,3): tit(c,t,T(3,2),['ARRESTATO'],[Ro],130)
        elif t<T(3,4): tit(c,t,T(3,3),['I GIORNALI','PROTESTANO'],['#ffffff',Yl],104)
        elif t<T(3,5): tit(c,t,T(3,4),['LIBERO!'],[Ve],150)
        elif t<T(3,6): fumo(c,'SCUSI.',760,480,800,720,t,T(3,5)+.1,1e9,96,420)
        else: tit(c,t,T(3,6),['DA QUEL GIORNO'],[Yl],104)
    if i==4: tit(c,t,I(4),['I SUOI ORDINI'],[Yl],116) if t<T(4,1) else tit(c,t,T(4,1),['COSTRUITE','UN PONTE!'],['#ffffff',Yl],112) if t<T(4,3) else tit(c,t,T(4,3),['ORDINE 1872','PONTE 1936'],['#ffffff',Yl],112)
    if i==5: tit(c,t,I(5),['CIRCA 10.000'],[Yl],130) if t<T(5,1) else tit(c,t,T(5,1),['ADDIO, MAESTÀ'],['#ffffff'],112)
    if i==6: tit(c,t,I(6),['DOMANI'],[Yl],140)
eff=[(.05,'ding'),(T(0,1),'pop'),(T(1,1)+.15,'thud'),(T(1,2),'thud'),(T(1,3),'whoosh'),(T(1,4),'pop'),(T(1,5),'whoosh'),(T(1,6),'ding'),(I(2),'whoosh'),(T(2,2)+.25,'thud'),(T(2,3)+.1,'whoosh'),(T(2,3)+.75,'thud'),(T(3,2),'thud'),(T(3,3),'pop'),(T(3,3)+.18,'pop'),(T(3,3)+.34,'pop'),(T(3,4),'whoosh'),(T(3,8),'pop'),(I(4),'pop'),(T(4,1),'whoosh'),(T(4,3),'ding'),(T(5,1),'pop'),(I(6),'whoosh')]
if __name__=='__main__':
    cornice('norton',draw,vo,eff,'Running Errands',4,[.02,T(0,1)+.6,I(1)+.8,T(1,1)+.6,T(1,2)+.6,T(1,3)+1.,T(1,4)+.6,T(1,5)+.7,T(1,6)+.7,I(2)+.5,T(2,1)+.5,T(2,2)+.8,T(2,3)+.35,I(3)+.9,T(3,1)+.7,T(3,2)+.5,T(3,3)+.7,T(3,4)+.7,T(3,5)+.7,T(3,7)+.3,T(3,8)+.5,I(4)+.6,T(4,2)+.9,T(4,3)+1.,I(5)+1.2,T(5,1)+1.,I(6)+.5,T(6,2)+.5,FIN-.1],{'soldi','accettano','1859','tutto','riso','imperatore','pubblicano','divisa','congresso','1867','matto','arresta','scusa','saluto','ponte','oakland','sessantanni','diecimila','impero','chiesa','telecomando'})
