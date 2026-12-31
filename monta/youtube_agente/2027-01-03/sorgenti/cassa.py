"""Reg Spiers (1964), «L'ha fatto davvero» n. 2. Uso: python3 cassa.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune04 import *
VAR=int(os.environ.get('VAR',2))
vo=Parlato(_H+'/voce_cassa',[
 ('a',["Si chiude|in una cassa","e si spedisce|da solo|in Australia."]),
 ('a',["È il 1964.","Reg Spiers|è australiano","e fa il lanciatore|di giavellotto.","È bloccato a Londra","senza un soldo,","e a casa sua figlia|sta per compiere|gli anni."]),
 ('a',["Un amico|gli costruisce|una cassa","lunga un metro|e mezzo,","che si apre|anche da dentro."]),
 ('a',["E la spedizione?","Si paga|alla consegna!"]),
 ('a',["Ma c'è nebbia:","l'aereo parte|con un giorno|di ritardo,","e lui è già chiuso|nella cassa."]),
 ('b',["In volo esce|dalla cassa,","si sgranchisce|le gambe","e torna dentro."]),
 ('b',["Allo scalo|di Bombay","lasciano la cassa|per ore|sotto il sole.","E lui è dentro,","a testa in giù!"]),
 ('c',["Non fatelo:","lui ha rischiato|la vita."]),
 ('b',["Dopo circa|sessanta ore","arriva a Perth.","Salta fuori,","si mette|un completo","e se ne va."]),
 ('b',["E arriva in tempo|per il compleanno|di sua figlia."]),
 ('b',["Il conto?","Pare che non l'abbia|mai pagato."]),
 ('b',["Domani: un'isola|dove si parla|fischiando."])],v=1.19,gap=.12,coda=.45)
I,T=vo.I,vo.T; FIN=vo.dur
FI=dict(cap='code',capk='#d2a24a',vest='abito',vk='#ef7f9a',v2='#ffffff',gonna=1,w=66,gambe=110,busto=170,viso=(84,88),naso='p',fiocco='#d8323c',scarpe='#ffffff',calze='#ffffff')
def deposito(c,k1='#5d6f8c',k2='#3d4a66'):
    grad(c,0,1330,(k1,k2))
    for x in range(-20,1100,110): c.move_to(x,0); c.line_to(x,1330); st(c,6,'#4a5876')
    c.rectangle(-20,1330,1120,620); f_(c,'#8b8f9c',9)
    for x in(-300,60,420,780,1140): c.move_to(540+(x-540)*.8,1334); c.line_to(540+(x-540)*2.2,1930); st(c,5,'#727684')
def stiva(c,t):
    grad(c,0,1920,('#38415c','#262d44'))
    for j in range(7):
        c.new_path(); c.arc(540,1050,980-j*0,0,.01) if 0 else None; y=j*200+80; c.move_to(-20,y); c.line_to(1100,y); st(c,6,'#4a5576')
    for q in(-1,1): c.move_to(540+q*620,-20); c.curve_to(540+q*430,500,540+q*430,1000,540+q*620,1600); st(c,46,'#56628a')
    c.rectangle(-20,1360,1120,600); f_(c,'#6b7390',9)
    for q in(230,850): ell(c,q,560,62,72); fs(c,'#1b2347',12,'#8d97b8'); ell(c,q+14*math.sin(t),545,10,10); col(c,'#ffffff'); c.fill()
def fuori(c,x,y,s,t,cop=.5,**k):
    """lui che spunta dalla cassa tirandosi il coperchio"""
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-300,-400,600,60); f_(c,'#4a3040',9)
    c.save(); c.rectangle(-420,-1500,840,1130); c.clip(); c.translate(0,60); c.scale(1.35,1.35); pers(c,RS,t,**k); c.restore()
    legno(c,-300,-360,600,360); [legno(c,q*265-35,-360,70,360,'#b98246',1) for q in(-1,1)]
    c.save(); c.translate(0,-120); c.rotate(-.03); rr(c,-190,-78,380,156,10); f_(c,'#fff6df',8); txt(c,'PER:',-120,-24,40,'#8a5a33'); txt(c,'AUSTRALIA',0,46,60,INK); c.restore(); c.restore()
def draw(c,t):
    i=max(j for j in range(12) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        d=T(0,1); deposito(c)
        if t<d:
            u=ease(t/max(.6,d-.25))
            if VAR==0:
                y=60+u*560; c.save(); c.rectangle(-100,0,1300,1452-720*.36*0-1.35*360); c.clip(); P_(c,540,1640+u*430,1.75,RS,t,umore=1,occ='g',mani=((-150,-600),(150,-600)),gx=.3); c.restore()
                cassa(c,540,1450,1.35,t,occhi=0,coperchio=0); hy=1640+u*430-600*1.75-20; c.save(); c.translate(540,min(hy,958)); c.rotate(.04*(1-u)); c.scale(1.35,1.35); legno(c,-330,-44,660,44,'#b98246',1); c.restore()
            if VAR==1: cassa(c,540,1420,1.55,t,occhi=1)
            if VAR==2: spaccato(c,540+5*math.sin(t*22),1130,1.5,t,rot=.02*math.sin(t*9),occ='g',umore=-1,gx=.4); etich(c,'PER: AUSTRALIA',540,1395,60,'#fff6df',INK,rot=-.03)
        else:
            q=ease((t-d)/1.4); cassa(c,540,1450-60*math.sin(PI*min(1,(t-d)*3)),1.35,t,occhi=1,gx=1); nuv(c,0,0,.01)
            c.save(); c.translate(0,0); aereo(c,lerp(-420,1500,ease((t-d)/2.6)),640,.85,t,-.06); c.restore()
    elif i==1:
        g,l,s_,f=T(1,1),T(1,3),T(1,4),T(1,5)
        l-=.22
        if t<l:
            grad(c,0,1300,('#7fc4e6','#dff0ee')); nuv(c,220,520,1.); nuv(c,860,430,.8); c.rectangle(-20,1300,1120,660); f_(c,'#d2703e',9); [ (c.move_to(-20,1380+j*110),c.line_to(1100,1380+j*110),st(c,9,'#ffffff')) for j in range(5)]
            u=1 if t>T(1,2) else 0; X,Y=(560,640) if u<=0 else (560+(t-T(1,2))*1900,640-(t-T(1,2))*760); linea(c,[(X-330,Y+60),(X+330,Y-60)],16,'#f4c542'); poly(c,[(X+330,Y-74),(X+400,Y-74),(X+334,Y-44)]); fs(c,'#aab2c0',7); P_(c,430,1480,1.45,RS,t,umore=1,gx=.6,mani=((-190,-330),(110,-575)) if u<=0 else ((-150,-190),(230,-420)))
        elif t<f:
            grad(c,0,1300,('#8b97ad','#c3cad4')); c.rectangle(740,560,190,800); fs(c,'#c9a870',10); poly(c,[(730,560),(835,380),(940,560)]); fs(c,'#7a6a58',10); ell(c,835,660,72,72); fs(c,'#fff6df',10); c.move_to(835,660); c.line_to(835,610); c.move_to(835,660); c.line_to(870,676); st(c,9)
            c.rectangle(-20,1300,1120,660); f_(c,'#6d7484',9); r=random.Random(3)
            for j in range(46): x,y=r.uniform(0,1100),(r.uniform(0,1900)+t*1300)%1900; c.move_to(x,y); c.line_to(x-14,y+54); st(c,5,'#dfe9f2')
            P_(c,390,1490,1.45,RS,t,umore=-1,mani=((-230,-230),(230,-230)) if t>s_ else None)
            if t>s_:
                for q in(-1,1): poly(c,[(390+q*128,1118),(390+q*220,1100),(390+q*240,1172),(390+q*136,1190)]); fs(c,'#ffffff',8)
        else:
            grad(c,0,1300,('#ffd98a','#ffeec9')); c.rectangle(-20,1300,1120,660); f_(c,'#d9a066',9); P_(c,300,1430,1.6,FI,t,umore=1,gx=.6,mani=((-120,-230),(130,-230))); rr(c,520,1150,430,60,14); f_(c,'#b07a45',10); [linea(c,[(x,1210),(x,1430)],24,'#b07a45') for x in(570,900)]
            torta(c,735,1150,1.1,t)
    elif i==2:
        deposito(c); d=T(2,1); a=T(2,2)
        if t<a:
            P_(c,240,1440,1.45,AM,t,umore=1,gx=.6,mani=((-110,-190),(170,-330+60*abs(math.sin(t*9))))); hx,hy=240+170*1.45,1440+(-330+60*abs(math.sin(t*9)))*1.45; linea(c,[(hx-10,hy+20),(hx+20,hy-90)],16,'#b07a45'); rr(c,hx-36,hy-134,130,56,10); f_(c,'#8d97aa',8)
            cassa(c,690,1440,1.0,t,occhi=0,targa=0)
            if t>d: p=ease((t-d)/.5); c.move_to(390,970); c.line_to(390+600*p,970); st(c,20); c.move_to(390,970); c.line_to(390+600*p,970); st(c,9,Yl)
        else: u=ease((t-a)/.4); c.save(); c.translate(0,0); fuori(c,540,1460,1.1,t,umore=1,occ='g',mani=((-180,-420),(180,-420)),ditini=True); c.restore()
    elif i==3:
        deposito(c); p=T(3,1); cassa(c,540,1440,1.3,t,occhi=1,targa=0,gx=math.sin(t*3)); 
        if t>p: timbro(c,'PAGA CHI RICEVE',520,1250,80,max(t,p+.07),p)
    elif i==4:
        k=T(4,2); grad(c,0,1300,('#9aa4b2','#c7ced6')); c.rectangle(-20,1300,1120,660); f_(c,'#7c8492',9)
        if t<k: aereo(c,560,1080,1.2,t); [nuv(c,(x+t*40*(1+j%3))%1500-200,y,1.9,.72,'#dfe4ea') for j,(x,y) in enumerate(((0,980),(420,1160),(900,900),(1250,1240),(200,1300),(700,760)))]
        else: deposito(c); spaccato(c,540,1130,1.4,t,occ='s' if (t%1.6)>.8 else 'n',umore=-1)
        
    elif i==5:
        stiva(c,t); s_,k=T(5,1),T(5,2)
        if t<s_: cassa(c,760,1440,.95,t,occhi=0,targa=1) ; P_(c,330,1470,1.5,RS,t,umore=1,gx=-.5,mani=((-150,-300),(150,-300)))
        elif t<k: y=1470-90*abs(math.sin(t*6)); cassa(c,790,1440,.9,t,occhi=0,targa=1); P_(c,370,y,1.5,RS,t,umore=1,mani=((-200,-560),(200,-560)) if math.sin(t*6)>0 else ((-240,-330),(240,-330)),ditini=True)
        else: cassa(c,540,1440,1.3,t,occhi=1)
    elif i==6:
        l,d,g=T(6,1),T(6,2),T(6,3); grad(c,0,1300,('#ff9d4a','#ffe0a0')); sole(c,800,640,90,t); c.rectangle(-20,1300,1120,660); f_(c,'#c9a27a',9)
        if t<d: cassa(c,540,990,1.25,t,occhi=1,rot=PI,targa=1); [ (c.move_to(300+j*110,960-20*math.sin(t*4+j)),c.curve_to(330+j*110,920,270+j*110,890,300+j*110,840),st(c,10,'#ffffff')) for j in range(4)]
        else: spaccato(c,540,1200,1.4,t,rot=PI,occ='g',umore=-1); [ (ell(c,300+j*150,820+((t*220+j*90)%300),10,15),fs(c,'#8fd0f0',5)) for j in range(4)]
    elif i==7:
        grad(c,0,1300,('#ff9d4a','#ffe0a0')); c.rectangle(-20,1300,1120,660); f_(c,'#c9a27a',9); spaccato(c,540,1200,1.4,t,rot=PI,occ='f' if (t%1)<.3 else 'g',umore=-1)
    elif i==8:
        s_,k,v=T(8,2),T(8,3),T(8,4)
        if t<s_: grad(c,0,1300,('#6ec1e4','#dff3ee')); sole(c,170,560,70,t); c.rectangle(-20,1300,1120,660); f_(c,'#c9774a',9); aereo(c,lerp(-300,560,out(e/1.2)),lerp(760,1090,out(e/1.2)),1.15,t,.08*(1-out(e/1.2)))
        elif t<k: deposito(c,'#8a6a5a','#5a4438'); fuori(c,540,1460,1.1,t,umore=1,occ='g',mani=((-190,-460),(190,-460)),ditini=True)
        elif t<v: deposito(c,'#8a6a5a','#5a4438'); cassa(c,850,1420,.75,t,occhi=0); P_(c,470,1500,1.5,RE,t,umore=1,mani=((-60,-300),(40,-330))); poof(c,470,1000,(t-k)/.45,340)
        else: grad(c,0,1300,('#6ec1e4','#dff3ee')); c.rectangle(-20,1300,1120,660); f_(c,'#c9774a',9); palma(c,900,1310,1.3,t); u=t-v; P_(c,300+u*260,1500-26*abs(math.sin(t*9)),1.42,RE,t,umore=1,gx=1,mani=((-140,-190),(150,-560+30*math.sin(t*12))),ditini=True)
    elif i==9:
        grad(c,0,1300,('#ffd98a','#ffeec9')); c.rectangle(-20,1300,1120,660); f_(c,'#d9a066',9); u=out(e/.6); P_(c,lerp(-200,390,u),1440,1.45,RE,t,umore=1,gx=1,gy=.5,mani=((-120,-190),(262,-212))); P_(c,840,1440,1.5,FI,t,umore=1,occ='g',gx=-1,mani=((-150,-330),(130,-330)),ditini=True); rr(c,470,1310,250,40,12); f_(c,'#b07a45',9); [linea(c,[(x,1350),(x,1450)],20,'#b07a45') for x in(500,690)]; torta(c,595,1310,.8,t); r=random.Random(7)
        for j in range(50): x,y=r.uniform(0,1080),(r.uniform(0,1400)+t*r.uniform(160,300))%1450; c.save(); c.translate(x,y); c.rotate(t*3+j); c.rectangle(-9,-5,18,10); col(c,('#d8323c','#2f9e8f','#ffd23c','#4f8fc0')[j%4]); c.fill(); c.restore()
    elif i==10:
        deposito(c); p=T(10,1); cassa(c,300,1440,.8,t,occhi=0); fuori_ = 0; P_(c,760,1460,1.5,RE,t,umore=1,gx=-.5,mani=((-170,-330),(170,-330)) if t>p else None,ditini=t>p)
        c.save(); c.translate(330,890); c.rotate(-.06); c.scale(pp(t,I(10)),pp(t,I(10))); c.rectangle(-170,-220,340,440); f_(c,'#fff6df',11); txt(c,'CONTO',0,-140,64,INK); [ (c.move_to(-130,-90+j*44),c.line_to(130 if j%2 else 70,-90+j*44),st(c,9,'#b9ae98')) for j in range(5)]; txt(c,'???',0,190,80,'#d8323c'); c.restore()
        if t>p: timbro(c,'MAI PAGATO?',520,1180,96,max(t,p+.42),p+.3) if t>p+.3 else None
    else:
        gola(c,t); P_(c,250,1120,1.0,PA,t,umore=1,gx=1,mani=((-110,-190),(24,-452))); suono(c,310,680,860,600,t,cl(e/.8)); [ (rr(c,120,1290,820,120,56),f_(c,'#d8323c',10),txt(c,'segui per la prossima',530,1370,62)) for _ in(0,) if e>.6]
    c.restore()
    if i==0:
        titolo2(c,[['SI SPEDISCE','DA SOLO'],['CHI C\'È','QUI DENTRO?'],['60 ORE','QUI DENTRO?']][VAR],300,108,1,['#ffffff',Yl]); serie_tag(c,"L'HA FATTO DAVVERO · 2",120)
    if i==1:
        if t<T(1,1): titolo2(c,['1964'],310,180,1,[Yl])
        elif t<T(1,3)-.22: tit(c,t,T(1,1),['REG SPIERS'],[Yl],120)
        elif t<T(1,4): tit(c,t,T(1,3),['LONDRA'],['#ffffff'],130)
        elif t<T(1,5): tit(c,t,T(1,4),['ZERO SOLDI'],[Ro],130)
        else: tit(c,t,T(1,5),['A CASA,','IN AUSTRALIA'],['#ffffff',Yl],108)
    if i==2: tit(c,t,T(2,1),['1 METRO E MEZZO'],[Yl],104) if T(2,1)<t<T(2,2) else tit(c,t,T(2,2),['SI APRE','DA DENTRO'],['#ffffff',Yl],112) if t>T(2,2) else None
    if i==3: tit(c,t,I(3),['CHI PAGA?'],[Yl],140)
    if i==4: tit(c,t,I(4),['NEBBIA!'],['#ffffff'],150) if t<T(4,1) else tit(c,t,T(4,1),['UN GIORNO','DI RITARDO'],['#ffffff',Ro],116)
    if i==5: tit(c,t,I(5),['IN VOLO'],[Yl],150)
    if i==6: tit(c,t,I(6),['BOMBAY'],[Yl],150) if t<T(6,1) else tit(c,t,T(6,1),['ORE AL SOLE'],['#ffffff'],124) if t<T(6,3) else tit(c,t,T(6,3),['A TESTA IN GIÙ!'],[Ro],116)
    if i==7: timbro(c,'NON FATELO',520,400,130,t,I(7))
    if i==8: tit(c,t,I(8),['CIRCA 60 ORE'],[Yl],124) if t<T(8,1) else tit(c,t,T(8,1),['PERTH!'],['#ffffff'],160) if t<T(8,3) else tit(c,t,T(8,3),['COME SE NIENTE','FOSSE'],['#ffffff',Yl],104)
    if i==9: tit(c,t,I(9),['IN TEMPO!'],[Yl],150)
    if i==10: tit(c,t,I(10),['E IL CONTO?'],['#ffffff'],124)
    if i==11: tit(c,t,I(11),['QUI SI PARLA','FISCHIANDO'],['#ffffff',Yl],112)
def torta(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-150,-130,300,130,22); f_(c,'#fff6df',10); c.move_to(-150,-88); [c.curve_to(-150+j*50+8,-50,-150+j*50+42,-50,-100+j*50,-88) for j in range(6)]; st(c,12,'#ef7f9a')
    for x_ in(-70,0,70): linea(c,[(x_,-130),(x_,-190)],12,'#4f8fc0',b=10); ell(c,x_,-212+3*math.sin(t*9+x_),9,17); fs(c,'#ffb52e',6)
    c.restore()
eff=[(T(0,1)-.2,'thud'),(T(0,1),'whoosh'),(T(1,2),'whoosh'),(T(1,4),'pop'),(T(1,5),'ding'),(T(2,1),'pop'),(T(2,2),'whoosh'),(T(3,1),'thud'),(T(4,1),'pop'),(T(5,1),'pop'),(T(6,1),'pop'),(T(6,3),'whoosh'),(T(6,3)+.3,'thud'),(T(8,1),'thud'),(T(8,2),'whoosh'),(T(8,3),'pop'),(I(9),'ding'),(T(10,1)+.3,'thud'),(vo.F(11)+.05,'fischio')]+[(I(2)+j*.35,'tick') for j in range(5)]
if __name__=='__main__':
    cornice('cassa',draw,vo,eff,'Jane Street',4,[.02,1.2,T(0,1)+1.1,T(1,1)+.8,T(1,2)+.15,T(1,3)+.4,T(1,4)+.6,T(1,5)+1.,I(2)+.8,T(2,1)+.7,T(2,2)+.7,T(3,1)+.7,T(4,0)+.5,T(4,2)+.6,I(5)+.8,T(5,1)+.6,T(5,2)+.5,T(6,1)+.8,T(6,2)+.5,T(6,3)+.7,T(8,1)+.5,T(8,2)+.4,T(8,3)+.6,T(8,4)+.5,I(9)+1.2,T(10,0)+.5,T(10,1)+1.,I(11)+1.1,FIN-.2],{'cassa','australia','giavellotto','londra','soldo','anni','consegna','nebbia','ritardo','volo','bombay','sole','giù','perth','completo','tempo','compleanno','conto','fischiando','1964'})
