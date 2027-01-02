"""La Befana del vigile (anni Cinquanta), esce il 6 gennaio. Uso: python3 befana_vigile.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_H,os.path.join(_H,'..','..','2027-01-05','sorgenti')]
from comune06 import *
VAR=int(os.environ.get('VAR',1))
vo=Parlato(_H+'/voce_befana',[
 ('a',["Questo vigile|non riesce più|a dirigere|il traffico.","È sepolto|dai regali."]),
 ('a',["È il 6 gennaio,|negli anni Cinquanta.","In tante città|italiane","chi passa|si ferma|all'incrocio,","scende|dalla macchina","e lascia un pacco|ai piedi|della pedana.","È la Befana|del vigile."]),
 ('a',["Panettoni,","vino,","torroni.","Poi la cosa|sfugge di mano.","A Roma arrivano|un televisore","e uno scooter.","A Palermo|un materasso,","una lavatrice","e una gallina."]),
 ('b',["Ma perché fare|un regalo","a chi ti fa|le multe?","Per dirgli grazie.","I semafori|sono ancora pochi,","e tutto il traffico|lo dirige lui,","a braccia,","al freddo."]),
 ('b',["E la gallina,|chi se la tiene?","A Palermo,|a fine turno,","un furgone|porta via tutto:","regali|per i poveri,","o per le famiglie|dei vigili."]),
 ('b',["Poi arrivano|i semafori.","E chi la porta,","una gallina|a un semaforo?"]),
 ('b',["E voi,|al vostro vigile,","che cosa|portereste?"])],v=1.18,gap=.12,coda=1.2)
I,T=vo.I,vo.T; FIN=vo.dur
SG=dict(cap='riga',capk='#5a3b26',vest='cappotto',vk='#7a5a8f',v2='#ffffff',cravatta='#d8323c',pk='#3a3148',cappello='bombetta',ck='#4a3a4a',cf='#d8323c',w=90,naso='l',fase=1.3)
DN=dict(cap='caschetto',capk='#6b2a1e',vest='cappotto',vk='#d8624a',v2='#fff6df',cappello='cloche',ck='#8f2f38',cf='#ffd23c',w=82,naso='p',ciglia=1,fase=2.2)
SC=dict(cap='corti',capk='#8a5a34',vest='maglia',vk='#8fae9a',pk='#5a4636',w=84,naso='a',fase=.8)
def sepolto(c,t,gal=0,z=1.,cima=0):
    incrocio(c,t); auto(c,80+10*math.sin(t*20)*.3,1330,.95,'#4f8fc0',t); auto(c,1010+3*math.sin(t*23),1330,.95,'#d8624a',t,-1)
    c.save(); c.translate(540,1560); c.scale(z,z); c.translate(-540,-1560); g=math.sin(t*9); mano_g(c,330,1230,215+22*g,930); mano_g(c,750,1230,860-22*g,930)
    vig_testa(c,540,1090,1.5,t,occ='g',gx=.7*math.sin(t*3.4),b=.5+.3*math.sin(t*8)); mucchio(c,540,1660,26,t,larg=9,s=1.12); mucchio(c,540,1790,9,t,larg=9,seme=6,s=1.14)
    if gal: gallina(c,540,792,.76,t)
    c.restore(); beep(c,150,1150,t,rot=-.16); beep(c,920,1165,t+.4,'BIIIP!',66,.14,1)
def braccia(t): a=math.sin(t*2.6); return ((-250,-380+40*a),(140,-560)) if a>0 else ((-140,-560),(250,-380-40*a))
def fischia(c,x,y,t):
    for j in range(3): r_=40+j*34+30*((t*2)%1); c.new_path(); c.arc(x,y,r_,-.5,.5); st(c,9,'#ffffff')
def draw(c,t):
    i=max(j for j in range(7) if t>=I(j)-(0 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        if VAR==0: sepolto(c,t,0,1+.03*t)
        elif VAR==2:
            incrocio(c,t); mucchio(c,540,1620,30,t,larg=9,s=1.1); gallina(c,540,1000,1.5,t); mano_g(c,760,1230,870+20*math.sin(t*9),960); mucchio(c,540,1740,9,t,larg=9,seme=6,s=1.14)
        else: sepolto(c,t,1 if t<T(0,1)-.05 else 1,1+.01*t)
    elif i==1:
        ci,f,s_,p,b=T(1,1),T(1,2),T(1,3),T(1,4),T(1,5); incrocio(c,t); n=0
        if t<b-.05:
            fiocchi(c,t,26) if t<ci else None
            pedana(c,700,1560,1.); vig(c,700,1470,1.12,t,umore=0 if t<p else 1,occ='n' if t<p else 'g',gx=-.8 if t>f else 0,mani=braccia(t) if t<p else ((-140,-200),(140,-200)))
            x=lerp(-420,190,ease((t-f+.5)/1.)); 
            if t>f-.5: auto(c,x,1760,1.12,'#e2b04a',t,gira=t*9*(x<185))
            if t>s_:
                u=ease((t-s_)/.35); xx=lerp(250,420,ease((t-p+.1)/.5)); P_(c,xx,1830-10*abs(math.sin(t*8))*(t>p and t<p+.5),1.05*max(.05,u),DN,t,umore=1,gx=.6,gy=-.3,mani=((40,-385),(120,-385)) if t<p+.55 else ((-120,-190),(150,-480)))
                if t<p+.55: pacco(c,xx+82,1830-355*1.05,150,110,0)
                else: pacco(c,520,1710,150,110,0)
        else:
            pedana(c,540,1560,1.1); vig(c,540,1460,1.22,t,umore=1,occ='g',mani=((-190,-430),(190,-430))); mucchio(c,540,1720,9,t,b,.05,larg=9,s=1.06); mucchio(c,250,1620,5,t,b+.3,.06,larg=3,seme=4); mucchio(c,840,1620,5,t,b+.3,.06,larg=3,seme=5); fiocchi(c,t,30)
    elif i==2:
        w,to,sf,tv,sc,ma,la,ga=[T(2,j) for j in range(1,9)]; incrocio(c,t); cad=lambda tt,y: lerp(-300,y,min(1,(t-tt)/.22)**2)+(0 if t<tt+.22 else -26*abs(math.sin((t-tt-.22)*11))*math.exp(-(t-tt-.22)*7))
        k=t>=tv-.1; pedana(c,540,1560,1.); vig(c,540,1470,1.12,t,umore=1 if t<sf else -1,occ='n' if t<sf else 'g',gx=(-.8 if t<sc or ma<t<la else .8) if k else 0,gy=.2,b=.5 if t>la else 0,mani=((-130,-190),(130,-190)) if t<sf else ((-200,-440),(200,-440)),ditini=t>sf)
        if t<ma-.1:
            if t<tv-.1: panettone(c,190,cad(I(2)-.1,1640),1.35)
            if w-.1<t<sc-.1: fiasco(c,900,cad(w-.1,1650),1.15)
            if to-.1<t<tv-.1: torrone(c,540,cad(to-.1,1700),1.5,-.06)
            if t>sf: mucchio(c,540,1830,9,t,sf,.04,larg=9,s=1.)
            if t>tv: tele(c,240,cad(tv,1560),1.15,t)
            if t>sc: scooter(c,830,cad(sc,1660),1.15,t)
        else:
            mucchio(c,540,1830,9,t,larg=9,seme=11)
            if t>ma: materasso(c,250,cad(ma,1640),1.15,-.05)
            if t>la: lavatrice(c,860,cad(la,1660),1.2,t)
            if t>ga: gallina(c,540,cad(ga,850),.95,t); [ (c.save(),c.translate(540+q*(170+40*((t*1.5+j*.3)%1)),760-70*j),c.rotate(t*3+j),ell(c,0,0,26,9),fs(c,'#ffffff',5),c.restore()) for q in(-1,1) for j in range(3)]
    elif i==3:
        m,g,s_,d,b,f=[T(3,j) for j in range(1,7)]; incrocio(c,t)
        if t<g-.05:
            P_(c,330,1640,1.35,SG,t,umore=0 if t<m else -1,occ='n' if t<m else 'g',gx=.7,mani=((-120,-190),(150,-300))); pacco(c,330+170,1640-300*1.35+90,150,110,2) if t<m else None
            vig(c,790,1640,1.35,t,umore=0,gx=-.7,mani=((-150,-400),(130,-200))); 
            if t>m: c.save(); c.translate(540,1110); c.rotate(-.08); q=pp(t,m); c.scale(q*1.3,q*1.3); c.rectangle(-90,-120,180,240); f_(c,'#fff6df',9); txt(c,'MULTA',0,-70,44,'#d8323c'); [ (c.move_to(-66,-36+j*34),c.line_to(66 if j%2 else 30,-36+j*34),st(c,6,'#b9ae98')) for j in range(4)]; c.restore()
        elif t<s_-.05:
            P_(c,300,1640,1.35,DN,t,umore=1,occ='f',gx=.7,mani=((-120,-190),(210,-300))); vig(c,790,1640,1.35,t,umore=1,gx=-.7,mani=((-190,-320),(130,-200))); pacco(c,566,1290,170,130,0); fumo(c,'GRAZIE!',390,760,330,1000,t,g,1e9,100,520); [txt(c,'♥',560+j*70,930-60*((t*1.2+j*.3)%1)-j*26,70,'#ff5a7a',f='DejaVu Sans',st=INK,sw=14) for j in range(3)]
        elif t<d-.05:
            pedana(c,420,1600,1.); vig(c,420,1510,1.15,t,gx=.6,mani=((-130,-190),(130,-190))); q=pp(t,s_); c.save(); c.translate(860,1600); c.scale(q,q); semaforo(c,0,0,.9,t,0); c.rotate(.0); rr(c,-130,-660,260,92,14); f_(c,'#ffd23c',9); txt(c,'RARO',0,-594,72,INK); c.restore()
        else:
            v=t*420; k=('#4f8fc0','#e2b04a','#d8624a','#6fae7e')
            for j in range(3): auto(c,(v+j*520)%1560-240,1350,.82,k[j],t,gira=t*9)
            pedana(c,540,1600,1.1); vig(c,540,1500,1.26,t,umore=0 if t<f else -1,rot=.012*math.sin(t*50)*(t>f),mani=braccia(t*1.6)); 
            for j in range(3): auto(c,1320-(v*.9+j*520)%1560,1800,1.,k[(j+1)%4],t,-1,gira=-t*9)
            if t>f-.3: fiocchi(c,t,70)
            if t>f: [ (ell(c,620+30*((t*1.3+j*.33)%1)*2,1080-60*((t*1.3+j*.33)%1),26,20),col(c,'#ffffff',.6),c.fill()) for j in range(3)]
    elif i==4:
        a,f,p,v=[T(4,j) for j in range(1,5)]
        if t<a-.05:
            c.translate(540,1000); c.scale(1.12,1.12); c.translate(-540,-1000); incrocio(c,t); vig(c,360,1640,1.45,t,umore=0,occ='g',gx=.9,mani=((-130,-190),(200,-330))); gallina(c,745,1560,1.2,t)
        elif t<p-.05:
            incrocio(c,t); x=lerp(1500,680,ease((t-a)/.9)) if t<f+.9 else lerp(680,1760,((t-f-.9)/1.)**2); pedana(c,190,1560,.8); q=cl((t-f)/.9)
            c.save(); c.translate(x,1740); c.scale(1.35,1.35); c.restore(); furgone(c,x,1740,1.45,t,t>f+.3,gira=t*8)
            if t<f+.9: [pacco(c,lerp(150+j*70,x-250+j*90,ease(q*1.4-j*.1)),lerp(1750,1270,ease(q*1.4-j*.1))-260*math.sin(PI*ease(q*1.4-j*.1)),100,90,j) for j in range(4)]
            gallina(c,x-20,1740-480+14*math.sin(t*9),.72,t); vig(c,190,1480,.9,t,umore=1,gx=.8,mani=((-130,-190),(190,-500))) if t<f+1.6 else vig(c,190,1480,.9,t,umore=-1,gx=.8,mani=((-130,-190),(190,-500)))
        else:
            for lato in(0,1):
                if lato and t<v-.1: continue
                u=1 if not lato else ease((t-v+.1)/.25); xs=lerp(1080,540,u); c.save(); c.rectangle(xs if lato else 0,0,1080,1920) if lato else c.rectangle(0,0,1080,1920); c.clip()
                grad(c,0,1920,('#f2c98a','#d98f5a') if not lato else ('#a9c9b8','#5f9a86')); cx=540 if not lato else xs+270
                if not lato: cx=lerp(540,270,ease((t-v+.1)/.25)) if t>v-.1 else 540
                if not lato: P_(c,cx-70,1600,1.2,SC,t,umore=1,occ='g',mani=((-60,-300),(90,-300))); P_(c,cx+130,1620,.82,dict(VA,gonna=None,vest='maglia',vk='#e2464f',cap='code',pk='#5a4636'),t,umore=1,mani=((-130,-430),(130,-430)),ditini=True); panettone(c,cx-54,1290,.95)
                else: vig(c,cx-50,1600,1.15,t,umore=1,mani=((-120,-190),(130,-200))); P_(c,cx+150,1620,.8,dict(SC,cap='ciuffo',vk='#f2a02e'),t,umore=1,occ='g',mani=((-130,-430),(130,-430)),ditini=True); torrone(c,cx,1700,1.1)
                c.restore()
            if t>v-.1: xx=lerp(1080,540,ease((t-v+.1)/.25)); c.move_to(xx,-20); c.line_to(xx,1940); st(c,14)
    elif i==5:
        g=T(5,1); incrocio(c,t)
        if t<g-.05: q=back((t-I(5)-.1)/.35); c.save(); c.translate(540,1640); c.scale(1.,max(.02,q)); semaforo(c,0,0,1.25,t,0,0); c.restore(); [auto(c,x,1830,.95,k,t) for x,k in((190,'#4f8fc0'),(830,'#e2b04a'))]
        else:
            semaforo(c,780,1640,1.25,t,0,1); u=ease((t-g)/.6); P_(c,lerp(-200,300,u),1660-12*abs(math.sin(t*8))*(u<1),1.3,SG,t,umore=1 if t<T(5,2)+.5 else 0,gx=.8,gy=-.4,mani=((40,-330),(190,-330))); gallina(c,lerp(-200,300,u)+170,1660-300*1.3,.8,t)
    else:
        q=T(6,1); incrocio(c,t); pedana(c,540,1560,1.1); vig(c,540,1460,1.24,t,umore=1 if t>q else 0,occ='g',gx=.5*math.sin(t*2.4),mani=((-210,-330),(210,-330)) if t>q else ((-130,-190),(130,-190)),ditini=t>q); gallina(c,862,1620,.8,t); panettone(c,190,1620,1.1)
    c.restore()
    if i==0: titolo2(c,[['SEPOLTO','DAI REGALI'],['PERCHÉ HA UNA','GALLINA IN TESTA?'],["DOV'È FINITO",'IL VIGILE?']][VAR],300,110,1,['#ffffff',Yl])
    if i==1:
        if t<T(1,1): tit(c,t,I(1),['6 GENNAIO','ANNI CINQUANTA'],[Yl,'#ffffff'],116)
        elif t<T(1,5): tit(c,t,T(1,1),['UN PACCO','AL VIGILE'] if t>T(1,4) else ['ALL\'INCROCIO'],['#ffffff',Yl] if t>T(1,4) else ['#ffffff'],116)
        else: tit(c,t,T(1,5),['LA BEFANA','DEL VIGILE'],['#ffffff',Yl],124)
    if i==2:
        if t<T(2,3): pass
        elif t<T(2,4): tit(c,t,T(2,3),['EHM…'],['#ffffff'],150)
        elif t<T(2,6): tit(c,t,T(2,4),['ROMA'],[Yl],150)
        elif t<T(2,8): tit(c,t,T(2,6),['PALERMO'],[Yl],150)
        else: tit(c,t,T(2,8),['COCCODÈ!'],[Yl],150)
    if i==3:
        if t<T(3,2): tit(c,t,I(3),['MA PERCHÉ?'],['#ffffff'],130)
        elif t<T(3,3): tit(c,t,T(3,2),['PER DIRGLI'],['#ffffff'],116)
        elif t<T(3,4): tit(c,t,T(3,3),['POCHI SEMAFORI'],[Yl],112)
        else: tit(c,t,T(3,4),['FA TUTTO LUI'],[Yl],124) if t<T(3,6)-.1 else tit(c,t,T(3,6)-.1,['BRRR!'],['#9fdcf2'],160)
    if i==4:
        if t<T(4,1): tit(c,t,I(4),['E LA GALLINA?'],[Yl],124)
        elif t<T(4,3): tit(c,t,T(4,1),['FINE TURNO'],['#ffffff'],124)
        else: etich(c,'AI POVERI',lerp(540,275,ease((t-T(4,4)+.1)/.25)),700,64,'#d8323c',p=pp(t,T(4,3))); etich(c,'AI VIGILI',805,700,64,'#2f6fc0',p=pp(t,T(4,4)+.1)) if t>T(4,4) else None
    if i==5: tit(c,t,I(5),['I SEMAFORI'],[Ro],130) if t<T(5,1) else tit(c,t,T(5,1),['È PER LEI…'],['#ffffff'],120) if t>T(5,2) else None
    if i==6: tit(c,t,I(6),['E VOI?','COSA PORTERESTE?'],[Yl,'#ffffff'],118)
eff=[(.05,'pop'),(.5,'boing'),(T(0,1),'thud'),(I(1),'whoosh'),(T(1,2)-.3,'whoosh'),(T(1,4)+.55,'pop'),(T(1,5),'ding'),(I(2)+.1,'thud'),(T(2,1)+.1,'thud'),(T(2,2)+.1,'thud'),(T(2,4)+.22,'thud'),(T(2,5)+.22,'thud'),(T(2,6)+.22,'thud'),(T(2,7)+.22,'thud'),(T(2,8)+.2,'boing'),(T(3,1),'pop'),(T(3,2),'ding'),(T(3,3),'pop'),(T(3,4),'whoosh'),(I(4),'pop'),(T(4,1),'whoosh'),(T(4,2)+.9,'whoosh'),(T(4,3),'pop'),(T(4,4),'pop'),(I(5)+.1,'boing'),(T(5,2)+.45,'tick'),(I(6),'whoosh')]
if __name__=='__main__':
    cornice('befana',draw,vo,eff,'Bossa Sonsa',4,[.02,T(0,1)+.4,I(1)+.6,T(1,2)+.4,T(1,3)+.5,T(1,4)+.3,T(1,4)+.9,T(1,5)+.7,T(2,2)+.4,T(2,3)+.5,T(2,4)+.5,T(2,5)+.5,T(2,6)+.4,T(2,7)+.5,T(2,8)+.5,I(3)+.5,T(3,1)+.5,T(3,2)+.6,T(3,3)+.6,T(3,4)+.8,T(3,6)+.3,I(4)+.8,T(4,1)+.9,T(4,2)+.5,T(4,2)+1.4,T(4,3)+.5,T(4,4)+.7,I(5)+.8,T(5,2)+.3,T(5,2)+1.2,I(6)+.6,T(6,1)+.6,FIN-.1],{'traffico','regali','gennaio','cinquanta','pedana','befana','panettoni','vino','torroni','televisore','scooter','materasso','lavatrice','gallina','multe','grazie','semafori','lui','freddo','furgone','poveri','famiglie','semaforo','portereste'})
