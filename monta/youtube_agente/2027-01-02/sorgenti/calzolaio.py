"""Il calzolaio e la pietra (1735): porta al video lungo WMwE7GlYzrw. Uso: python3 calzolaio.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune02 import *
vo=Parlato(_H+'/voce_calzolaio',[
 ('a',["Rimette una pietra|al suo posto…","e lo puniscono!"]),
 ('a',["Siamo nel 1735,","in un villaggio|tedesco.","Jacob Marquart|fa il calzolaio,","ed è anche|il borgomastro."]),
 ('a',["Nel suo campo|trova una pietra|di confine:","l'ha tirata fuori|l'aratro."]),
 ('a',["Lui sa benissimo|dove va,","e la rimette lì."]),
 ('a',["Lo ringraziano?","Macché:","non è più|borgomastro,","e deve pure|pagare una multa."]),
 ('b',["Quelle pietre","le poteva toccare|solo chi aveva fatto|un giuramento."]),
 ('b',["Perché sotto|ci nascondevano|un segreto:","cocci,","vetro,","gusci d'uovo.","Se non c'erano,","qualcuno aveva|spostato la pietra."]),
 ('b',["Nel 2021|qualcuno ne ha|spostata un'altra,","e il Belgio|si è preso|un pezzo di Francia."]),
 ('b',["Tutti hanno dato la colpa|a un contadino.","Ma è stato|davvero lui?"]),
 ('b',["Tutta la storia|è nel video lungo,","sul canale."])],v=1.2,gap=.14,coda=.9)
I,T=vo.I,vo.T; FIN=vo.dur
CAL=dict(cap='ricci',capk='#7a4a2a',vest='camicia',vk='#4f7f8f',v2='#ffffff',grembiule='#9a6236',w=98,naso='g',pk='#5a4636',scarpe='#2b1c14',viso=(90,94),fase=.8,calze='#ffffff')
GIU=[dict(cap=cp,capk=hk,vest='giacca',vk=k,v2=v,naso=n,w=w,fase=f,cappello='tricorno',ck='#5a4632',cf=Z.G,pk='#8a6a48',calze='#ffffff',papillon='#ffffff') for k,v,cp,hk,n,w,f in(('#7a9a4a','#e2564a','caschetto','#8a5a34','l',90,.2),('#c8752e','#f4e3b8','corti','#5b3a26','g',108,1.1),('#3f7f8f','#f4c542','caschetto','#d2a24a','a',84,2.),('#a8452e','#dfe8d0','corti','#3a2a22','g',94,2.7))]
def collana(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,-70,92,.15,PI-.15); st(c,20); c.arc(0,-70,92,.15,PI-.15); st(c,10,Z.G); ell(c,0,34,32,32); fs(c,Z.G,8); c.restore()
def scarpa(c,x,y,s,r=0): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,[(-150,0),(-160,-210),(-30,-210),(-20,-110,120,-110,180,-30),(186,0)]); forma(c,'#6b3f22',11,26); c.rectangle(-150,0,110,34); fs(c,'#2b1c14',8); c.move_to(-40,8); c.line_to(186,8); st(c,18); rr(c,20,-128,74,62,8); fs(c,Z.G,9); c.restore()
def coccio(c,k,x,y,s):
    if s<=0: return
    c.save(); c.translate(x,y); c.scale(s,s)
    if k==0: poly(c,[(-70,-30),(-30,-60),(60,-44),(74,20),(10,50),(-60,34)]); forma(c,'#c8653a',9,14)
    if k==1: poly(c,[(-50,40),(-20,-70),(56,-20),(30,48)]); col(c,'#a8dcd0',.9); c.fill_preserve(); st(c,9); c.move_to(-14,-40); c.line_to(24,-12); st(c,6,'#ffffff')
    if k==2: poly(c,[(-56,-6),(-34,-26),(-16,-4),(6,-28),(26,-6),(52,-24),(60,2),(58,60,-54,60,-56,-6)]); forma(c,'#fff6e6',9,12)
    c.restore()
def campo_(c,t,cx=960,x=5000): c.save(); largo(c,cx); Z.campo(c,t,x,conf=0); c.restore()
def casa(c,x,y,w,h,k):
    c.rectangle(x,y-h,w,h); fs(c,'#f3e6c8',8)
    for a in(.02,.5,.98): c.move_to(x+w*a,y); c.line_to(x+w*a,y-h); st(c,16,'#6b4228')
    for a in(0,.5): c.move_to(x,y-h*a); c.line_to(x+w,y-h*a); st(c,14,'#6b4228'); c.move_to(x,y-h*a); c.line_to(x+w*.5,y-h*(a+.5)); st(c,12,'#6b4228')
    rr(c,x+w*.62,y-h*.88,w*.24,h*.28,6); fs(c,'#8fd0e8',7); rr(c,x+w*.6,y-h*.4,w*.27,h*.4,6); fs(c,'#7a3f2a',7)
    c.move_to(x-26,y-h); c.line_to(x+w/2,y-h-w*.6); c.line_to(x+w+26,y-h); c.close_path(); fs(c,k,9)
def villaggio(c):
    grad(c,0,1100,('#7fc4e6','#cfeaf2','#fbf0cf')); casa(c,-60,1120,330,400,'#c8553d'); casa(c,820,1120,340,440,'#a8452e'); casa(c,300,1100,220,280,'#d2703e'); casa(c,560,1100,230,310,'#b8503a')
    c.rectangle(-20,1100,1140,840); f_(c,'#d3b487',8); r=random.Random(3)
    for i in range(70): ell(c,r.uniform(0,1080),r.uniform(1140,1900),r.uniform(16,34),9); col(c,'#b89566',.8); c.fill()
def terra(c,t,quad=0):
    grad(c,0,800,('#9fd0dc','#f3e8c4')); grad(c,790,1920,('#9a6632','#6b4222','#4a2c16')); r=random.Random(6)
    for i in range(80): ell(c,r.uniform(0,1080),r.uniform(850,1900),r.uniform(8,22),r.uniform(6,14)); col(c,('#a87a48','#5a381c','#c29a6a')[i%3],.7); c.fill()
    c.rectangle(-20,772,1120,38); f_(c,'#7aa84a',8)
    if not quad: poly(c,[(280,790),(300,1240),(320,1310,760,1310,780,1240),(800,790)]); fs(c,'#2e1a10',11)
def draw(c,t):
    i=max(j for j in range(10) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        campo_(c,t,960); u=ease(t/max(.5,T(0,1)-.5)); y=lerp(1010,1330,u)
        if VAR==0:
            ell(c,390,1330,230,40); fs(c,'#6b4420',9); Z.pietra(c,390,lerp(1240,1340,u),2.0,t,data=0,umore=1,occ='g',gx=.5)
            P_(c,800,1400,1.45,CAL,t,mani=((-150,-370),(-120,-240)),gx=-1,umore=-1,occ='g'); collana(c,800,1400-315*1.45,1.45)
        if VAR==1:
            P_(c,540,1560,1.9,CAL,t,mani=((-100,-560),(100,-560)),occ='g',umore=-1); Z.pietra(c,540,lerp(560,500,0),1.2,t,data=0,umore=-1,occ='g',gy=.5)
        if VAR==2:
            Z.pietra(c,540,1420,2.7,t,data=0,occ='g',gx=.8,umore=-1); P_(c,900,1440,1.0,CAL,t,mani=((-190,-330),(100,-250)),gx=-1,umore=1); collana(c,900,1125,1.)
    elif i==1:
        z=1+.03*e; c.translate(540,900); c.scale(z,z); c.translate(-540,-900); villaggio(c); b=T(1,3); P_(c,540,1440,1.45,CAL,t,umore=1,mani=((-150,-330),(150,-330)) if t<b else ((-150,-160),(150,-160)),b=0)
        if t<b: (scarpa(c,540,1080,.85,.04*math.sin(t*4)) if t>T(1,2) else None)
        else: collana(c,540,1440-1.45*315,1.45*pp(t,b+.05))
    elif i==2:
        campo_(c,t,900); q=ease((t-T(2,0))/1.5); poly(c,[(520,1350),(600,1270),(900,1270),(1040,1360)]); fs(c,'#8a5a2a',9)
        c.save(); Z.pietra(c,630,1340,1.35,t,data=0,rot=1.2,occ='g',umore=-1); c.restore(); P_(c,lerp(80,270,q),1400,1.35,CAL,t,gx=1,occ='g' if q>.7 else 'n',mani=((-150,-250),(150,-330)) if q>.7 else None); collana(c,lerp(80,270,q),1400-1.35*315,1.35)
        if t>T(2,1): p=pp(t,T(2,1)); c.save(); c.translate(lerp(560,60,ease((t-T(2,1))/.35)),-150); [ (c.move_to(1140,q),c.line_to(860,1010),st(c,w,k)) for q in(800,900) for w,k in((34,INK),(18,'#9a6236'))]; c.move_to(1160,1030); c.line_to(740,1040); st(c,48); c.move_to(1160,1030); c.line_to(740,1040); st(c,30,'#8a5a34'); poly(c,[(800,1050),(900,1050),(880,1180),(700,1200)]); forma(c,'#aab2c0',10,20); c.restore()
    elif i==3:
        campo_(c,t,1050); r=T(3,1); g=ease((t-r)/.45); X=lerp(420,420,1); ell(c,X,1350,190,34); fs(c,'#6b4420',9)
        yy=lerp(880-14*abs(math.sin(t*7)),1360,g); Z.pietra(c,X,yy,1.65,t,data=0,umore=1,occ='f' if g>=1 and t<r+.8 else 'n',gx=.4); P_(c,800,1400,1.4,CAL,t,mani=((-318,-366),(-170,-366)) if g<1 else ((-150,-430),(150,-430)),ditini=g>=1,umore=1,gx=-1); collana(c,800,1400-315*1.4,1.4)
        if 0<t-r-.4<.8: poof(c,X,1350,(t-r-.4)/.8,200,'#f6e4bd')
    elif i==4:
        villaggio(c); m,n,z=T(4,1),T(4,2),T(4,3)
        for j,(x,s) in enumerate(((150,1.05),(930,1.05),(330,.92),(760,.92))): P_(c,x,1300 if j>1 else 1370,s,GIU[j],t,umore=2 if t>m else 0,occ='n',gx=.7*(1 if x<540 else -1),mani=((-110,-200),(190,-330)) if t>m and x<540 else ((-190,-330),(110,-200)) if t>m else None)
        P_(c,540,1440,1.5,CAL,t,umore=1 if t<m else -1,occ='n' if t<m else 'g',mani=((-170,-330),(170,-330)) if t<m else ((-140,-130),(140,-130)),ditini=t<m)
        q=ease((t-n)/.7); 
        if q<1: collana(c,540+q*420,1440-1.5*315-q*900,1.5)
        if t>z:
            for j in range(10):
                u=out((t-z-j*.08)/.35)
                if u>0: x,y=290+(j%5)*124,1230-(j//5)*124; ell(c,lerp(540,x,u),lerp(900,y,u),52,52); fs(c,Z.G,9); txt(c,'1',lerp(540,x,u),lerp(900,y,u)+20,56,'#a8741a')
    elif i==5:
        villaggio(c); g=T(5,1)
        for j,(x,y,s) in enumerate(((190,1290,1.1),(880,1290,1.1),(540,1310,1.15))): P_(c,x,y,s,GIU[j],t,mani=((-110,-200),(178,-520)) if t>g else None,ditini=t>g,umore=0,gx=.2)
        P_(c,540,1440,.1,GIU[3],t) if 0 else None
        Z.pietra(c,540,1440,1.0,t,data=0,gy=-.8,occ='g')
    elif i==6:
        vu=T(6,4); no=t>vu; due=t>T(6,5)
        if not due:
            terra(c,t); Z.pietra(c,540,800,1.15,t,data=0,occ='g' if no else 's',gx=math.sin(t*2) if not no else .3,umore=-1 if no else 0)
            for k,(x,y,s) in enumerate(((420,1100,1.7),(660,1060,1.7),(540,1200,1.8))): coccio(c,k,x,y+6*math.sin(t*3+k),s*pp(t,T(6,1+k)-.03)) if not no else None
            if t<T(6,1)-.03: txt(c,'?',540,1190,330+14*math.sin(t*5),Yl,st=INK,sw=40)
        else:   # i cocci restano al posto vecchio, sotto la pietra spostata non c'e' niente
            q=ease((t-T(6,5))/.5); terra(c,t,1)
            for x in(270,810): poly(c,[(x-190,790),(x-176,1200),(x-160,1270,x+160,1270,x+176,1200),(x+190,790)]); fs(c,'#2e1a10',11)
            for k,(x,y,s) in enumerate(((200,1090,1.25),(345,1050,1.25),(270,1180,1.35))): coccio(c,k,x,y,s)
            c.save(); c.translate(270,800); poly(c,[(-120,0),(-124,-240),(-124,-385,124,-385,124,-240),(120,0)]); col(c,'#ffffff',.22); c.fill_preserve(); c.set_dash([24,18]); st(c,9,'#ffffff'); c.set_dash([]); c.restore()
            Z.pietra(c,lerp(270,810,q),800-150*math.sin(PI*q),1.1,t,data=0,occ='g',gx=-.6,umore=-1)
            u=ease((t-T(6,5)-.45)/.3); [ (c.move_to(420,905),c.line_to(lerp(420,640,u),905),st(c,w,h)) for w,h in((34,INK),(18,Ro))] if u>0 else None
    elif i==7:
        q=ease((t-T(7,0,1))/1.6); X=lerp(330,760,q); c.save(); largo(c,960); Z.campo(c,t,960+(X-540)/1.5,conf=0); c.restore(); Z.tratti(c,[(X,1110),(X,1436)],26); Z.tratti(c,[(X,1590),(X,1900)],26); Z.asta(c,110,1170,560,'be',t,200,132); Z.asta(c,800,1170,560,'fr',t,200,132) if q<.98 or 1 else None
        Z.polvere(c,X-160,1350,t) if 0<q<1 else None; Z.pietra(c,X+math.sin(t*40)*3*(0<q<1),1370,1.9,t,occ='g',b=.5 if 0<q<1 else 0,umore=-1,gx=.5)
        if t>T(7,1): p=pp(t,T(7,1)+.3); txt(c,'+ 2 METRI',520,560,110*max(.05,p),Yl,st=INK,sw=28)
    elif i==8:
        d=T(8,1); c.save(); largo(c,1000,1.55,40); Z.bosco(c,960+20*e); c.restore(); P_(c,540,1420,1.75,Z.CON,t,occ='g',umore=-1,mani=((-190,-400),(190,-400)) if t<d else ((-150,-300),(150,-300)),ditini=True)
        for q,(x,y) in enumerate(((60,860),(1020,860),(40,1180),(1040,1180))):
            if t>T(8,0)+q*.18:
                s=1 if x<540 else -1; u=out((t-T(8,0)-q*.18)/.3); X=x-s*200*(1-u)+s*8*math.sin(t*9+q); 
                if t<d: c.save(); c.translate(X,y); c.scale(s,1); c.move_to(-160,0); c.line_to(40,0); st(c,78); c.move_to(-160,0); c.line_to(40,0); st(c,60,('#4a6fa8','#c8553d','#37a26c','#8a5bd1')[q]); rr(c,60,-40,90,80,30); f_(c,SK,9); rr(c,130,-34,110,30,15); f_(c,SK,9); c.restore()
    else:
        c.save(); largo(c,1000,1.55,40); Z.bosco(c,960+30*e); c.restore(); Z.pietra(c,540,1420,2.35,t,occ='n',umore=1,gx=1.1*math.sin(t*1.9),b=0)
    c.restore()
    if i==0:
        serie_tag(c,'STORIE DI CONFINE')
        if t<T(0,1): titolo2(c,[['FA LA COSA GIUSTA','E PAGA'],['PERCHÉ LO','PUNISCONO?'],['CHI LA TOCCA','PAGA']][VAR],322,104,1,['#ffffff',Yl])
        else: timbro(c,'PUNITO!',540,400,170,t,T(0,1))
    if i==1: titolo2(c,['1735'],300,170,1,[Yl]) if t<T(1,2) else tit(c,t,T(1,2),['CALZOLAIO'],[Yl],120) if t<T(1,3) else tit(c,t,T(1,3),['E BORGOMASTRO'],[Yl],110)
    if i==2: tit(c,t,T(2,0),['UNA PIETRA','DI CONFINE'],['#ffffff',Yl])
    if i==3: tit(c,t,T(3,1),['AL SUO POSTO'],[Ve],116)
    if i==4: (tit(c,t,I(4),['GRAZIE?'],[Yl],150) if t<T(4,2) else timbro(c,'DESTITUITO',540,360,120,t,T(4,2)) if t<T(4,3) else tit(c,t,T(4,3),['10 FIORINI','DI MULTA'],['#ffffff',Yl],110))
    if i==5: tit(c,t,T(5,1),['SOLO CHI','HA GIURATO'],['#ffffff',Yl],116)
    if i==6:
        k=[j for j in(1,2,3) if t>T(6,j)]
        if t>T(6,4): tit(c,t,T(6,4),['NON C\'È NIENTE?'],[Ro],104) if t<T(6,5) else tit(c,t,T(6,5),['L\'HANNO','SPOSTATA!'],['#ffffff',Ro],110)
        elif k: tit(c,t,T(6,k[-1]),[['COCCI','VETRO',"GUSCI D'UOVO"][k[-1]-1]],[Yl],130)
        else: tit(c,t,I(6)+.3,['UN SEGRETO'],[Yl],130)
    if i==7: tit(c,t,I(7),['2021'],[Yl],170,300)
    if i==8: tit(c,t,T(8,0),['È STATO LUI!'],['#ffffff'],120) if t<T(8,1) else tit(c,t,T(8,1),['DAVVERO?'],[Yl],150)
    if i==9: tit(c,t,I(9),['LA STORIA INTERA','È SUL CANALE'],['#ffffff',Yl],96); p=pp(t,I(9)+.5); (c.save(),c.translate(530,520),c.scale(p,p),rr(c,-380,-46,760,92,46),f_(c,'#d8323c',8),txt(c,'video lungo: la pietra del Belgio',0,16,42),c.restore()) if p>0 else None
eff=[(T(0,1),'thud'),(T(1,2),'pop'),(T(1,3),'ding'),(T(2,0),'whoosh'),(T(2,1),'pop'),(T(3,1)+.35,'thud'),(T(4,1),'pop'),(T(4,2),'thud'),(T(4,2)+.1,'whoosh')]+[(T(4,3)+j*.08,'tick') for j in range(10)]+[(T(5,1),'pop')]+[(T(6,j),'pop') for j in(1,2,3)]+[(T(6,4),'whoosh'),(T(6,5),'thud'),(T(7,0,1),'whoosh'),(T(7,1)+.3,'pop'),(T(8,0),'whoosh'),(T(8,1),'pop'),(I(9),'ding')]
if __name__=='__main__':
    cornice('calzolaio',draw,vo,eff,'Mas Cafe',3,[.02,T(0,1)+.4,T(1,0)+.4,T(1,2)+.6,T(1,3)+.7,T(2,1)-.2,T(2,1)+.5,T(3,0)+.4,T(3,1)+.7,T(4,0)+.4,T(4,2)+.4,T(4,3)+1.,T(5,1)+.7,T(6,1)-.3,T(6,3)+.4,T(6,5)+.8,T(7,0,1)+.8,T(7,1)+1.,T(8,0)+1.,T(8,1)+.5,I(9)+.9,FIN-.2],{'puniscono','calzolaio','borgomastro','confine','macché','multa','giuramento','segreto','cocci','vetro','gusci','belgio','contadino','davvero','lungo','2021','1735'})
