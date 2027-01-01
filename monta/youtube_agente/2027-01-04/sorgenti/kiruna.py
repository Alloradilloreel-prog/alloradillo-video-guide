"""Kiruna, la chiesa spostata con il telecomando (agosto 2025). «Posti impossibili». Uso: python3 kiruna.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune05 import *
VAR=int(os.environ.get('VAR',2))
vo=Parlato(_H+'/voce_kiruna',[
 ('a',["Quest'uomo|sta guidando|una chiesa.","Con il telecomando."]),
 ('a',["La chiesa pesa|672 tonnellate:","come un centinaio|di elefanti."]),
 ('a',["Siamo a Kiruna,|in Svezia.","Qui c'è una miniera|di ferro","e, a forza di scavare,","sotto la città|il terreno|sta cedendo.","E allora|che si fa?","Si sposta|la città."]),
 ('a',["La chiesa|non la smontano:","la caricano|tutta intera,","con dentro|anche l'organo","e le sue|duemila canne."]),
 ('b',["Prima allargano|le strade.","Poi si parte:","mezzo chilometro|all'ora.","A piedi la superi|senza fretta."]),
 ('b',["Cinque chilometri,","due giorni.","La tv trasmette|tutto in diretta,","dall'inizio|alla fine.","E il secondo giorno|arriva anche|il re."]),
 ('b',["E chi paga?","La miniera."]),
 ('muto',.55),
 ('b',["Ma non è finita:","il trasloco|della città","va avanti ancora|per anni."]),
 ('b',["E se toccasse|a casa tua?","A: te la porti|dietro.","B: la lasci lì","e ne prendi|un'altra."])],v=1.16,gap=.12,coda=1.5)
_k=lambda n:n if n<7 else n+1   # il blocco 7 è una pausa: «La miniera.» resta a schermo
I=lambda n:vo.I(_k(n)); T=lambda n,j=0,g=0:vo.T(_k(n),j,g); FIN=vo.dur
_g=vo.gruppi(); vo.gruppi=lambda:[x for x in _g if x[0]<T(8,1)-.1]   # A e B sono già scritti nei riquadri
NO=dict(cap='chignon',capk='#d8d3cc',vest='abito',vk='#8a5bd1',v2='#ffffff',gonna=1,w=86,naso='g',calze='#4a3a3a',scarpe='#2b1c14',occhiali=1,sciarpa='#f4c542',fase=2.)
MI=dict(cap='corti',capk='#4a2f22',baffi='folti',vest='righe',vk='#c8642e',v2='#ffe08a',pk='#3a4158',w=102,naso='g',fase=.3)
CO=dict(cap='code',capk='#d2a24a',vest='maglia',vk='#2f9e8f',pk='#34507a',w=80,naso='p',ciglia=1,fase=1.5)
def minat(c,x,y,s,t,**k):
    P_(c,x,y,s,MI,t,**k); c.save(); c.translate(x,y); c.scale(s,s); c.translate(0,-515+1.6*math.sin(t*2.1+.3)); poly(c,[(-98,-48),(-104,-168,104,-168,98,-48)]); forma(c,'#f2b632',9,20); rr(c,-116,-62,232,24,12); fs(c,'#f2b632',8); ell(c,0,-104,26,26); fs(c,'#fff6c8',8); c.restore()
def folla(c,y,t,n=6,s=.5,alza=1):
    K=(CO,NO,dict(CO,cap='corti',capk='#4a2f22',vk='#e2464f'),dict(NO,cap='caschetto',capk='#8a5a34',occhiali=None,vk='#4f8fc0',sciarpa=None))
    for j in range(n): P_(c,(j+.5)*1080/n,y-10*abs(math.sin(t*4+j)),s,K[j%4],t+j*.7,umore=1,mani=((-170,-470),(170,-470)) if alza and j%2==0 else None,ditini=True)
def draw(c,t):
    i=max(j for j in range(9) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        d=T(0,1); prato(c,1150); 
        if t<d or VAR==0:
            if VAR==0:
                q=1+.1*ease((t-d)/.5); c.translate(260,1250); c.scale(q,q); c.translate(-260,-1250)
                strada(c,1180,170); chiesa(c,655+t*14,1300,.9,t,gira=t*1.5); oper(c,245,1640,1.6,t,umore=1,gx=.7,gy=-.5,mani=((-40,-300),(90,-300))); teleco(c,285,1640-300*1.6+8,.82,t); onde_r(c,400,960,t,2,Yl,-.5,.7)
            if VAR==1: strada(c,1400,170); chiesa(c,540+t*10,1520,1.28,t,gira=t*1.5); oper(c,160,1720,.75,t,umore=1,gx=.6,gy=-.8,mani=((-30,-290),(70,-290))); teleco(c,176,1720-290*.75,.45,t); onde_r(c,240,1440,t,2,Yl,-.5,.5)
            if VAR==2: strada(c,1040,120); X=340+t*125; Z.polvere(c,X-330,1118,t); chiesa(c,X,1122-4*abs(math.sin(t*13)),.66,t,gira=t*5); [linea(c,[(540+q*560,1900),(540+q*320,1330)],170,OP['vk']) for q in(-1,1)]; teleco(c,540,1275,2.0,t,lev=16); [ (ell(c,540+q*300,1320,80,88),fs(c,'#f1c29a',12)) for q in(-1,1)]; onde_r(c,770,850,t,2,Yl,-1.2,.8)
        else: strada(c,1180,170); chiesa(c,610+(t-d)*70,1318,.85,t,gira=t*3); oper(c,245,1640,1.6,t,umore=1,gx=.7,gy=-.5,mani=((-40,-300),(90,-300))); teleco(c,285,1168,.82,t)
    elif i==1:
        k=T(1,1); grad(c,0,1920,('#ffd98a','#f2a85a'))
        if t<k: c.rectangle(-20,1380,1120,600); f_(c,'#8a6a4a',9); chiesa(c,540,1390,.88,t,gira=0)
        else:
            c.rectangle(-20,1390,1120,600); f_(c,'#8a6a4a',9); n=int(cl((t-k)/.9)*100)
            for j in range(n): a,b=divmod(j,10); elef(c,88+b*100,1380-a*94,.74,('#8f9ab0','#a3adc0')[(a+b)%2])
    elif i==2:
        m,s_,z,w,f=T(2,1),T(2,2),T(2,3),T(2,4),T(2,5)
        if t<m: prato(c,1120); [casetta(c,110+j*175,1150+(j%2)*20,.78,CK[j]) for j in range(6)]; chiesa(c,540,1130,.55,t,ruote=0); [casetta(c,70+j*190,1400,.95,CK[(j+3)%6]) for j in range(6)]; asta(c,790,1700,420,'se',t,1,230,150)
        elif t<w:
            grad(c,0,900,('#7fc4e6','#dff0ee')); giu=ease((t-z)/1.3) if t>z else 0; c.rectangle(-20,900,1120,1040); f_(c,'#8a5a3e',10); c.rectangle(-20,900,1120,40); fs(c,'#7fb56f',8)
            for j,y in enumerate((1080,1250,1420)):   # gallerie
                u=cl((t-m-j*.28)/.5); 
                if u>0: rr(c,1100-1000*u,y-52,1060*u,104,50); f_(c,'#3a2430',11); [ (ell(c,1000-q*170,y+52-6,9,6),fs(c,'#d8323c',0)) for q in range(5) if 1000-q*170>1130-1000*u]
            if t>m+.5: x=940-((t-m)*190)%640; rr(c,x-60,1196,120,64,10); f_(c,'#8d97aa',9); [ (ell(c,x-36+q*36,1194,22,20),fs(c,'#b8342f',7)) for q in range(3)]; [ (ell(c,x+q*36,1268,16,16),fs(c,'#2b2f3c',6)) for q in(-1,1)]; minat(c,x+150,1298,.0+.001,t) if 0 else None
            tr=4*math.sin(t*45)*giu
            for j in range(4): casetta(c,140+j*265+tr,915+giu*(18,60,72,26)[j],.98,CK[j],t,rot=giu*(.05,.16,-.18,-.06)[j],occ=giu>.05)
            if giu>0: [ (c.move_to(x,905),c.line_to(x-24,905+70*giu),c.line_to(x+18,905+130*giu),c.line_to(x-10,905+190*giu),st(c,13,'#2b1a20')) for x in(270,540,800)]
        elif t<f: prato(c,1150); oper(c,540,1540,1.7,t,umore=0,gx=.5*math.sin(t*4),mani=((-230,-330),(230,-330)),ditini=True)
        else: prato(c,1150); strada(c,1230,330); [casetta(c,((j*330-(t-f)*260)%1320)-120,1290+(j%2)*150,1.0,CK[j],t,1,.02*math.sin(t*9+j),1) for j in (0,2,1,3)]
    elif i==3:
        l,o=T(3,1),T(3,2)
        if t<l: prato(c,1200); chiesa(c,540,1190,.8,t,ruote=0); x=540+40*math.sin(t*9); c.save(); c.translate(x,1290); rr(c,-300,-34,520,60,8); f_(c,'#cfd6e2',10); [poly(c,[(-290+j*40,26),(-270+j*40,54),(-250+j*40,26)]) or fs(c,'#cfd6e2',6) for j in range(12)]; rr(c,200,-60,130,110,30); f_(c,'#b07a45',10); c.restore(); c.move_to(430,1210); c.line_to(650,1370); c.move_to(650,1210); c.line_to(430,1370); st(c,48); c.move_to(430,1210); c.line_to(650,1370); c.move_to(650,1210); c.line_to(430,1370); st(c,28,'#e2464f')
        else: prato(c,1250); strada(c,1290,200); u=ease((t-l)/.9); chiesa(c,540,1440,.93,t,1,taglio=cl((t-o)/.35)); 
        if t>=l and t<o: [ (c.move_to(x,760-60*abs(math.sin(t*5))),c.line_to(x,640-60*abs(math.sin(t*5))),st(c,24),poly(c,[(x-46,660-60*abs(math.sin(t*5))),(x,590-60*abs(math.sin(t*5))),(x+46,660-60*abs(math.sin(t*5)))]),fs(c,Yl,10)) for x in(130,950)]
    elif i==4:
        p,m,a=T(4,1),T(4,2),T(4,3)
        if t<p:
            c.rectangle(-20,-20,1120,1980); col(c,'#7fb56f'); c.fill(); w=lerp(150,400,ease((t-I(4)-.15)/.9)); c.rectangle(540-w,-20,2*w,1980); f_(c,'#6d7484',12); [ (rr(c,528,420+j*190+(t*0),24,110,8),fs(c,'#ffffff',0)) for j in range(8)]
            for q in(-1,1): casetta(c,540+q*(w+ 90),700,.8,CK[1+q]) if w<380 or 1 else None; X=540+q*(w-70); poly(c,[(X-q*60,1120),(X+q*50,1120),(X+q*50,1230),(X-q*60,1230)]); f_(c,'#f2b632',10); linea(c,[(X+q*74,1090),(X+q*74,1262)],22,'#8d97aa'); ell(c,X,1236,30,30); fs(c,'#2b2f3c',8); [ (c.move_to(540+q*(60+z*36),980),c.line_to(540+q*(90+z*36),1010),c.line_to(540+q*(60+z*36),1040),st(c,14,Yl)) for z in range(2)]
        else:
            prato(c,1150); strada(c,1230,190); chiesa(c,lerp(640,668,cl((t-p)/4)),1370,.93,t,gira=(t-p)*.8)
            if t>a: u=(t-a)/max(.5,vo.F(4)+.1-a); x=lerp(-120,900,u); P_(c,x,1640-10*abs(math.sin(t*8)),1.15,NO,t,umore=1,gx=-.3,mani=((-110,-190),(130,-240))); linea(c,[(x+150,1640-276),(x+168+10*math.sin(t*8),1640)],15,'#8a5a33')
            else: oper(c,170,1640,1.2,t,umore=1,gx=.6,gy=-.4,mani=((-30,-290),(70,-290))); teleco(c,196,1640-290*1.2+6,.6,t)
    elif i==5:
        g,v,f,r_=T(5,1),T(5,2),T(5,3),T(5,4)
        if t<v:
            prato(c,930); c.translate(0,-190); pts=[(150,1560),(420,1620,420,1380,620,1360),(840,1340,760,1120,920,1060)]
            for w,k in((96,INK),(76,'#6d7484')): c.new_path(); poly(c,pts,0); st(c,w,k)
            c.new_path(); poly(c,pts,0); c.set_dash([30,40]); st(c,8,'#ffffff'); c.set_dash([]); u=cl((t-I(5))/(v-I(5))); B=lambda a,p0,p1,p2,p3:tuple((1-a)**3*p0[z]+3*(1-a)**2*a*p1[z]+3*(1-a)*a*a*p2[z]+a**3*p3[z] for z in(0,1)); X=B(u*2,(150,1560),(420,1620),(420,1380),(620,1360)) if u<.5 else B(u*2-1,(620,1360),(840,1340),(760,1120),(920,1060)); Z.spillo(c,920,1030,1.3,t); chiesa(c,X[0],X[1]+10,.36,t,gira=t*3)
        elif t<r_:
            grad(c,0,1350,('#5a4a7a','#3a3158')); c.rectangle(-20,1350,1120,600); f_(c,'#7a4a3a',9); rr(c,150,500,780,560,40); f_(c,'#2b2f3c',14); c.save(); rr(c,190,540,700,480,24); c.clip(); c.translate(0,-60); prato(c,940); strada(c,960,90); chiesa(c,480+(t-v)*40,1030,.5,t,gira=t*3); c.translate(0,60); c.rectangle(0,0,1080,1920); col(c,'#1b2347',.55*(.5-.5*math.cos((t-v)*3.2))); c.fill(); c.restore(); rr(c,190,540,700,480,24); st(c,9); rr(c,640,566,220,62,12); f_(c,'#d8323c',7); txt(c,'DIRETTA',750,610,42); [linea(c,[(540,500),(540+q*130,390)],9,'#8d97aa') for q in(-1,1)]
            rr(c,170,1270,740,250,60); f_(c,'#c9584a',12); [ (ell(c,x,1210+4*math.sin(t*3+x),66,72),fs(c,k,9),[ (ell(c,x+q*66,1220,13,17),fs(c,'#e9b892',6)) for q in(-1,1)]) for x,k in((360,'#d2a24a'),(540,'#4a2f22'),(720,'#d8d3cc'))]; rr(c,140,1330,800,230,50); f_(c,'#b04a3e',12); [txt(c,'Z',770+j*38+6*math.sin(t*3+j),1150-j*52,56+j*16,'#ffffff',st=INK,sw=14) for j in range(3) if t>v+1.3+j*.35]
        else: prato(c,1120); strada(c,1180,140); chiesa(c,700,1290,.8,t,gira=t); u=out((t-r_)/.6); re(c,lerp(-200,330,u),1600,1.6,t,umore=1,gx=.3,mani=((-130,-190),(190+20*math.sin(t*9),-520)),ditini=True)
    elif i==6:
        p=T(6,1); prato(c,1150); chiesa(c,800,1210,.6,t,ruote=1)
        if t<p: q=pp(t,I(6)); c.save(); c.translate(400,960); c.rotate(-.05); c.scale(q,q); c.rectangle(-200,-270,400,540); f_(c,'#fff6df',11); txt(c,'CONTO',0,-180,76,INK); [ (c.move_to(-150,-120+j*50),c.line_to(150 if j%2 else 80,-120+j*50),st(c,9,'#b9ae98')) for j in range(5)]; txt(c,'???',0,220,100,'#d8323c'); c.restore()
        else: minat(c,420,1560,1.65,t,umore=1,gx=.4,mani=((-150,-190),(190,-330))); c.save(); c.translate(420+190*1.65+40,1560-330*1.65); [ (rr(c,-90+4*math.sin(t*6),-20-j*30,180,30,10),f_(c,'#7fb56f',7),ell(c,0,-5-j*30,13,10),fs(c,'#dff0d2',5)) for j in range(4)]; c.restore()
    elif i==7:
        prato(c,1100,'#8fb98a'); sole(c,840,600,80,t); strada(c,1160,420); [casetta(c,((j*300-t*110)%1500)-160,1225+(j%3)*105,.9,CK[j%6],t,1,.02*math.sin(t*8+j),1) for j in (0,3,1,4,2)]
    else:
        a,b=T(8,1),T(8,2)
        prato(c,1050); casetta(c,540,1330,1.9,'#e2b04a',t,0,0,1) if t<a else None
        if t>=a:
            c.rectangle(-20,980,1120,980); f_(c,'#8fb98a',9); casetta(c,300,950,1.1,'#e2b04a',t,1,.03*math.sin(t*8),1); c.move_to(440,905); c.line_to(634,876); st(c,14); P_(c,720,960,.66,CO,t,umore=1,gx=.8,mani=((-130,-130),(150,-300)))
            if t>b: casetta(c,250,1700,.95,'#8d8a92',t,0,-.05,1); casetta(c,840,1700,1.15,'#c9584a',t,0,0,0); P_(c,560,1715,.8,CO,t,umore=1,gx=.8,mani=((-130,-190),(130,-420)),ditini=True)
            AB(c,520,452,'A','ME LA','PORTO DIETRO',pp(t,a),'#2a8a4f',150); AB(c,520,1090,'B','LA LASCIO E','CAMBIO CASA',pp(t,b),'#d8323c',150) if t>b else None
    c.restore()
    if i==0: titolo2(c,[['GUIDA','UNA CHIESA'],['CHI LA','GUIDA?'],['DOVE LA','PORTO?']][VAR] if t<T(0,1) else ['CON IL','TELECOMANDO!'],300,116,1 if t<T(0,1) else pp(t,T(0,1)),['#ffffff',Yl]); serie_tag(c,'POSTI IMPOSSIBILI',120)
    if i==1: tit(c,t,I(1),['672','TONNELLATE'],[Yl,'#ffffff'],130) if t<T(1,1) else tit(c,t,T(1,1),['CIRCA 100'],[Yl],140)
    if i==2:
        if t<T(2,1): tit(c,t,I(2),['KIRUNA','SVEZIA'],[Yl,'#ffffff'],130)
        elif t<T(2,3): tit(c,t,T(2,1),['MINIERA','DI FERRO'],['#ffffff',Yl],116)
        elif t<T(2,4): tit(c,t,T(2,3),['IL TERRENO CEDE'],[Ro],104)
        elif t<T(2,5): tit(c,t,T(2,4),['CHE SI FA?'],['#ffffff'],130)
        else: tit(c,t,T(2,5),['SI TRASLOCA!'],[Yl],120)
    if i==3: tit(c,t,I(3),['SMONTARLA? NO'],['#ffffff'],104) if t<T(3,1) else tit(c,t,T(3,1),['TUTTA INTERA'],[Yl],116) if t<T(3,2) else tit(c,t,T(3,2),['COMPRESO','L\'ORGANO'],['#ffffff',Yl],116)
    if i==4: tit(c,t,I(4),['PIÙ LARGA!'],[Yl],130) if t<T(4,1) else tit(c,t,T(4,1),['0,5 KM ALL\'ORA'],[Yl],116) if t<T(4,3) else tit(c,t,T(4,3),['PERMESSO…'],['#ffffff'],130)
    if i==5: tit(c,t,I(5),['5 KM'],[Yl],150) if t<T(5,1) else tit(c,t,T(5,1),['2 GIORNI'],[Yl],150) if t<T(5,2) else tit(c,t,T(5,2),['TUTTA IN TV'],['#ffffff'],130) if t<T(5,4) else tit(c,t,T(5,4),['C\'È ANCHE IL RE'],[Yl],110)
    if i==6: tit(c,t,I(6),['CHI PAGA?'],['#ffffff'],140) if t<T(6,1) else tit(c,t,T(6,1),['LA MINIERA'],[Yl],140)
    if i==7: tit(c,t,I(7),['NON È FINITA'],[Yl],124)
    if i==8: tit(c,t,I(8),['E CASA TUA?'],[Yl],130) if t<T(8,1) else titolo2(c,['SCRIVI A O B'],262,100,1,[Yl])
eff=[(.05,'whoosh'),(T(0,1),'ding'),(I(1),'thud')]+[(T(1,1)+j*.13,'tick') for j in range(10)]+[(I(2),'pop'),(T(2,1),'whoosh'),(T(2,3),'thud'),(T(2,3)+.5,'thud'),(T(2,5),'whoosh'),(T(3,1),'pop'),(T(3,2),'whoosh'),(T(3,3),'ding'),(I(4)+.1,'whoosh'),(T(4,1),'pop'),(T(5,1),'pop'),(T(5,2),'pop'),(T(5,4),'ding'),(I(6),'pop'),(T(6,1),'ding'),(I(7),'whoosh'),(T(8,1),'pop'),(T(8,2),'pop')]
if __name__=='__main__':
    cornice('kiruna',draw,vo,eff,'Candy Apple Town',4,[.02,1.3,T(0,1)+.7,I(1)+.9,T(1,1)+1.4,I(2)+.9,T(2,1)+.9,T(2,3)+1.3,T(2,4)+.5,T(2,5)+.6,I(3)+.8,T(3,1)+.6,T(3,3)+.5,I(4)+.9,T(4,2)+.5,T(4,3)+.9,I(5)+.6,T(5,1)+.5,T(5,2)+1.1,T(5,4)+1.1,I(6)+.5,T(6,1)+.6,I(7)+1.,I(8)+.7,T(8,1)+.8,T(8,2)+1.1,FIN-.1],{'chiesa','telecomando','672','tonnellate','elefanti','kiruna','miniera','cedendo','città','intera','organo','duemila','strade','mezzo','piedi','cinque','due','diretta','re','paga','anni','casa','dietro','altra'})
