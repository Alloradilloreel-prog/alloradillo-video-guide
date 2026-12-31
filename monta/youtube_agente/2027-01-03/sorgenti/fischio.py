"""Il fischio di La Gomera. Uso: python3 fischio.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune04 import *
VAR=int(os.environ.get('VAR',0))
vo=Parlato(_H+'/voce_fischio',[
 ('a',["Un signore fischia|a due escursionisti.","Loro non capiscono","e tirano dritto."]),
 ('a',["Peccato,","perché aveva detto:","«Venite,","che ammazziamo|il maiale!»"]),
 ('a',["Siamo a La Gomera,","un'isola|delle Canarie.","Qui lo spagnolo|si può anche|fischiare."]),
 ('a',["Le vocali diventano|due fischi diversi,","le consonanti|quattro."]),
 ('a',["Con così pochi suoni,","però,","certe parole|sono uguali.","In spagnolo,","gallina","e balena","hanno lo stesso|fischio!","Si capisce solo|dal resto della frase."]),
 ('b',["E perché fischiare?","Perché l'isola|è tutta burroni:","a piedi|ci metti una vita,","il fischio arriva","anche a tre|chilometri."]),
 ('b',["E oggi,","con i telefoni?","Si fischia ancora:","i bambini|lo imparano|a scuola.","È obbligatorio!"]),
 ('c',["E la prossima|storia?"]),
 ('c',["A: un aereo|davanti al bar.","B: la Torre Eiffel|in vendita."])],v=1.17,gap=.14,coda=.6)
I,T=vo.I,vo.T; FIN=vo.dur
FM=((-120,-190),(30,-446))
def primo(c,t,x,y,s,**k): P_(c,x,y,s,PA,t,mani=FM,**k)
def guagl(c,x,y,s,t,P,cam=1,**k): P_(c,x,y-14*abs(math.sin(t*7))*cam,s,P,t,**k)
def draw(c,t):
    i=max(j for j in range(9) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        n=T(0,2); gola(c,t)
        if VAR==0:
            z=1.0+.02*t; rialzo(c); primo(c,t,270,1560,1.6,gx=1,umore=0); suono(c,370,900,700,700,t,cl(.7+t*.6),am=44,w=22); u=0 if t<n else (t-n)*640
            guagl(c,770+u*.6,1052,.8,t,TU,t>n,gx=-1 if t<n else 1,umore=0,occ='g' if t<n else 'n'); guagl(c,950+u*.6,1052,.76,t,TD,t>n,gx=-1 if t<n else 1,umore=0 if t<n else 1,occ='g' if t<n else 'n')
        if VAR==1:
            grad(c,0,1920,('#ffb14a','#f0764a')); primo(c,t,500,2050,3.1,gx=.6); suono(c,640,1010,1100,560,t,1,am=60,w=44)
        if VAR==2:
            u=0; guagl(c,320,1560,1.6,t,TU,0,gx=-1,occ='g'); guagl(c,730,1560,1.5,t,TD,0,gx=-1,occ='g'); suono(c,-20,700,1100,560,t,1,am=60,w=36)
        if t<n and t>T(0,1): fumo(c,'?',880,500,880,570,t,T(0,1),1e9,96,200)
    elif i==1:
        d=T(1,2); grad(c,0,1250,('#66b7e0','#fdeec4')); c.rectangle(-20,1250,1120,700); f_(c,'#7fae66',9); palma(c,960,1290,1.3,t)
        if t<d: primo(c,t,540,1470,1.65,umore=0,occ='f' if 0 else 'n'); suono(c,650,810,1100,600,t,1,am=44,w=28)
        else: P_(c,270,1500,1.36,PA,t,umore=1,gx=.6,mani=((-120,-190),(210,-430)),ditini=True,b=parla(t,vo,1,(d,vo.F(1)))); maiale(c,735,1440,1.05,t,paura=0)
    elif i==2:
        s_=T(2,2)
        if t<s_: isola(c,t,e)
        else: gola(c,t); primo(c,t,230,1120,1.05,gx=1); suono(c,310,660,820,720,t,cl((t-s_)/.7)); P_(c,880,1052,.8,LO,t,gx=-1,umore=1,mani=((-140,-420),(110,-190)))
    elif i==3:
        grad(c,0,1920,('#2f6f8f','#1d3f5e')); q=T(3,1)
        for j in range(2):
            p=pp(t,I(3)+.05+j*.3)
            if p>.05: y=(620,760)[j]; suono(c,170,y,900,y,t,cl((t-I(3)-.05-j*.3)/.4),k=('#ffd23c','#ff9d5a')[j],am=(16,56)[j],w=26,on=(6,15)[j])
        for j in range(4):
            u=cl((t-q-j*.14)/.35)
            if u>0: y=1010+j*110; suono(c,170,y,900,y,t,u,k=('#8fe0b0','#7fc8ff','#e6a5ff','#ff9aa8')[j],am=(12,30,44,24)[j],w=18,on=(20,9,26,40)[j])
    elif i==4:
        g,b,h,s_=T(4,4),T(4,5),T(4,6),T(4,7); grad(c,0,1920,('#8fd0c0','#e6f2d8'))
        if t<g: primo(c,t,540,1500,1.5,umore=0); suono(c,640,890,1100,700,t,1,am=44,w=28)
        else:
            c.rectangle(540,-20,700,2000); col(c,'#4f9ac4'); c.fill(); c.move_to(540,-20); c.line_to(540,1940); st(c,12)
            gallina(c,265,1230,1.25*pp(t,g),t); balena(c,805,1190,.78*pp(t,b),t) if t>b else None
            if h<t<s_: [suono(c,x0,620,x0+390,620,t,cl((t-h)/.4),am=40,w=22) for x0 in(70,610)]; txt(c,'=',540,665,150,Yl,st=INK,sw=36)
    elif i==5:
        gola(c,t); a,f=T(5,2),T(5,3); primo(c,t,140,1105,.8,gx=1) if t>=f else P_(c,140,1105,.8,PA,t,gx=1,umore=0); P_(c,900,1045,.8,LO,t,gx=-1,umore=1 if t>f else 0,mani=((-140,-420),(110,-190)) if t>f else None)
        if t>I(5)+.9: 
            pts=[(260,1120),(330,1250),(390,1480),(540,1680),(650,1480),(730,1240),(800,1070)]; Z.tratti(c,pts,13,'#ffffff')
        if a<t<f+.2: u=cl((t-a)/2.); x,y=lerp(290,400,u),lerp(1170,1500,u); ell(c,x,y,34,34); fs(c,'#e2464f',10); ell(c,x-9,y-10,9,9); fs(c,'#ffffff',0)
        if t>f: suono(c,200,740,850,690,t,cl((t-f)/.5),am=40,w=26)
    elif i==6:
        s_,o=T(6,2),T(6,4)
        if t<s_: gola(c,t); rialzo(c); P_(c,300,1540,1.5,PA,t,gx=.6,umore=0,mani=((-120,-190),(150,-330))); c.save(); c.translate(560,960); c.rotate(.1); rr(c,-60,-110,120,220,18); f_(c,'#22283a',9); rr(c,-46,-90,92,170,8); f_(c,'#8fd0e8',5); c.restore()
        else:
            grad(c,0,1250,('#f7e3b8','#f2cf90')); rr(c,120,470,840,430,18); f_(c,'#2f6b4f',14,1); c.rectangle(-20,1250,1120,700); f_(c,'#c98f5a',9); [suono(c,190,y,880,y,t,1,k=k,am=a,w=14,on=on) for y,k,a,on in((590,'#ffffff',22,9),(700,'#ffe08a',36,16),(810,'#ffffff',16,26))]
            for j,(x,P) in enumerate(((210,dict(FIG,capk='#4a2f22',cap='corti',vk='#4f8fc0',vest='maglia',gonna=0)),(530,FIG),(850,dict(FIG,cap='ricci',capk='#2b1c14',pelle='#b97f56',vk='#f2a02e',vest='righe',gonna=0)))): (P_(c,x,1450,1.15,P,t+j,mani=((-100,-150),(24,-304)),umore=0,gx=.3*math.sin(t+j)),suono(c,x+44,1096,x+150,1010,t+j,1,am=12,w=11,on=12))
    elif i==7:
        grad(c,0,1920,('#ffd98a','#f0a24a')); r=random.Random(4)
        for j in range(2): x,y=(270,790)[j],(640,760)[j]; p=pp(t,I(7)+.1+j*.09); c.save(); c.translate(x,y); c.scale(p,p); rr(c,-170,-80,340,160,50); f_(c,'#ffffff',9); poly(c,[(-80,76),(-100,130),(-30,78)]); fs(c,'#ffffff',0); txt(c,'B?' if j else 'A?',0,40,116,'#d8323c'); c.restore()
        P_(c,540,1470,1.05,PA,t,umore=1,mani=((-190,-420),(190,-420)),ditini=True)
    else:
        b=T(8,1); grad(c,0,960,('#3b4a78','#26304f')); [ (c.rectangle(x,470,170,440),fs(c,k,8)) for x,k in((-20,'#7a4a3a'),(160,'#5a4a6a'),(790,'#7a4a3a'),(960,'#5a4a6a'))]; c.rectangle(-20,880,1120,80); f_(c,'#4a4f60',8); rr(c,150,590,190,64,12); f_(c,'#d8323c',8); txt(c,'BAR',245,640,54); [ (rr(c,x,700,60,70,6),fs(c,'#ffe08a',6)) for x in(190,270,830,1000)]
        u=out(e/1.3); piccolo_aereo(c,lerp(-100,580,u),lerp(560,790,u),.95,t if u<1 else 0)
        c.rectangle(-20,950,1120,1000); col(c,'#8fc9e6'); c.fill(); c.move_to(-20,950); c.line_to(1100,950); st(c,12); c.rectangle(-20,1410,1120,560); f_(c,'#7fae66',8)
        if t>b: torre(c,270,1420,.56); P_(c,740,1424,.55,VE,t,umore=1,gx=-.6,mani=((-190,-360),(120,-190)),ditini=True)
        AB(c,520,430,'A',"UN AEREO",'DAVANTI AL BAR',pp(t,I(8)),'#2a8a4f',160); AB(c,520,1010,'B','TORRE EIFFEL IN VENDITA','',pp(t,b),'#d8323c',130) if t>b else txt(c,'B?',520,1260,260+10*math.sin(t*5),'#d8323c',st=INK,sw=40)
    c.restore()
    if i==0: titolo2(c,[['CHE COSA','HA DETTO?'],['CHE COSA','STA DICENDO?'],['CHI CI STA','CHIAMANDO?']][VAR],300,108,1,['#ffffff',Yl]); serie_tag(c,'POSTI IMPOSSIBILI',120)
    if i==1: tit(c,t,I(1),['PECCATO!'],[Yl],140) if t<T(1,2) else fumo(c,'VENITE! AMMAZZIAMO IL MAIALE!',530,400,330,660,t,T(1,2),1e9,72,820)
    if i==2: tit(c,t,I(2),['LA GOMERA'],[Yl],140) if t<T(2,2) else tit(c,t,T(2,2),['SPAGNOLO','FISCHIATO'],['#ffffff',Yl],120)
    if i==3: tit(c,t,I(3),['2 PER LE VOCALI'],[Yl],96) ; (titolo2(c,['4 PER LE CONSONANTI'],900,84,pp(t,T(3,1)),['#ffffff']) if t>T(3,1) else None)
    if i==4:
        if t<T(4,2): tit(c,t,I(4),['POCHI SUONI'],[Yl],124)
        elif t<T(4,4): tit(c,t,T(4,2),['PAROLE UGUALI?'],[Yl],110)
        elif t<T(4,7): etich(c,'GALLINA',265,400,62,'#fff6df',INK,pp(t,T(4,4))); (etich(c,'BALLENA',780,400,62,'#fff6df',INK,pp(t,T(4,5))),txt(c,'(balena)',805,1330,64,'#ffffff',st=INK,sw=12)) if t>T(4,5) else None
        else: fumo(c,'NUOTA',800,520,740,900,t,T(4,7),1e9,80,440); fumo(c,'FA LE UOVA',285,520,330,760,t,T(4,7)+.5,1e9,72,440)
    if i==5: tit(c,t,I(5),['PERCHÉ?'],[Yl],140) if t<T(5,1) else tit(c,t,T(5,1),['SOLO BURRONI'],['#ffffff'],112) if t<T(5,4) else (tit(c,t,T(5,4),['ANCHE A 3 KM'],[Yl],120),etich(c,'col vento giusto',524,425,48,'#fff6df',INK,pp(t,T(5,4)+.3)))
    if i==6: tit(c,t,I(6),['E OGGI?'],['#ffffff'],140) if t<T(6,2) else timbro(c,'OBBLIGATORIO',520,360,102,t,T(6,4)) if t>T(6,4) else tit(c,t,T(6,2),['A SCUOLA'],[Yl],140)
    if i==7: tit(c,t,I(7),['E LA PROSSIMA?'],[Yl],112)
    if i==8: titolo2(c,['SCRIVI A O B'],270,110,1,[Yl])
LO=dict(cap='chignon',capk='#b9b4bb',vest='abito',vk='#8a5bd1',v2='#ffffff',gonna=1,w=84,naso='g',pelle='#dba577',calze='#4a3a3a',scarpe='#2b1c14',orecchini='#f4c542',fase=2.)
FIG=dict(cap='code',capk='#8a5a34',vest='abito',vk='#ef7f9a',v2='#ffffff',gonna=1,w=66,gambe=110,busto=160,viso=(82,86),naso='p',fiocco='#d8323c',scarpe='#ffffff',calze='#ffffff')
VE=dict(cap='riga',capk='#2b1c14',baffi='su',vest='giacca',vk='#3a3148',v2='#ffffff',cravatta='#d8323c',cappello='bombetta',ck='#2b2838',pk='#3a3148',w=88,naso='l')
def rialzo(c): poly(c,[(-40,1480),(200,1440,480,1450,600,1560),(660,1640,680,1800,690,1960),(-40,1960)]); forma(c,'#6fae4e',11,30)
def isola(c,t,e):
    grad(c,0,1920,('#4fa3c4','#2f7fa8')); onde(c,t,480,1900); z=1+.03*e; c.translate(540,950); c.scale(z,z); r=random.Random(9)
    P=[]
    for j in range(40): a=j*2*PI/40; q=330+28*math.sin(a*5)+18*math.sin(a*9+1); P.append((math.cos(a)*q,math.sin(a)*q*.92))
    poly(c,P); col(c,'#ffffff',.5); c.fill_preserve(); st(c,44,'#a9dcea'); poly(c,P); forma(c,'#c79a5a',12,40)
    for a in range(12):   # burroni a raggiera
        an=a*2*PI/12+.2; c.move_to(math.cos(an)*70,math.sin(an)*60); c.curve_to(math.cos(an+.2)*150,math.sin(an+.2)*140,math.cos(an-.15)*210,math.sin(an-.15)*200,math.cos(an)*295,math.sin(an)*272); st(c,20,'#8a5930'); 
    ell(c,0,-6,104,88); fs(c,'#5f9468',10); [ (ell(c,r.uniform(-70,70),r.uniform(-60,46),20,16),fs(c,'#7fb56f',5)) for _ in range(10)]
    Z.spillo(c,0,-20,1.5*back(cl(e/.4)),t)
eff=[(.05,'fischio'),(.85,'fischio2'),(T(0,1),'pop'),(T(1,2),'pop'),(T(1,3),'thud'),(I(2),'ding'),(T(2,2)-.02,'fischio'),(T(4,4),'pop'),(T(4,5),'pop'),(T(4,6),'fischio2'),(T(5,3),'fischio'),(T(6,2),'pop'),(T(6,4),'thud'),(I(7),'whoosh'),(I(8),'whoosh'),(T(8,1),'pop'),(vo.F(8)+.1,'fischio')]
if __name__=='__main__':
    cornice('fischio',draw,vo,eff,'Little Samba',4,[.02,T(0,1)+.5,T(0,2)+.7,T(1,0)+.6,T(1,2)+.3,T(1,3)+.8,I(2)+1.2,T(2,2)+1.2,I(3)+1.3,T(3,1)+.8,T(4,0)+.6,T(4,2)+.6,T(4,5)+.4,T(4,6)+.7,T(4,7)+1.2,I(5)+.6,T(5,2)+.8,T(5,4)+.6,T(6,1)+.4,T(6,3)+.6,T(6,4)+.5,I(7)+.8,I(8)+1.4,T(8,1)+1.2,FIN-.2],{'fischia','capiscono','maiale','gomera','canarie','spagnolo','due','quattro','gallina','balena','burroni','tre','chilometri','scuola','obbligatorio','voi','prossima','aereo','bar','torre','eiffel'})
