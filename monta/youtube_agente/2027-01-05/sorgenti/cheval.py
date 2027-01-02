"""Ferdinand Cheval (1879), «L'ha fatto davvero» n. 4. Uso: python3 cheval.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune06 import *
VAR=int(os.environ.get('VAR',2))
vo=Parlato(_H+'/voce_cheval',[
 ('a',["Un postino inciampa|in un sasso.","Trentatré anni dopo,","ha un palazzo."]),
 ('a',["Francia,|1879.","Ferdinand Cheval|consegna la posta|a piedi,","più di trenta|chilometri|al giorno.","Quel sasso|è così strano","che se lo mette|in tasca.","Il giorno dopo|ne trova altri,","ancora più belli."]),
 ('a',["Prima le tasche.","Poi un sacco.","Poi la carriola.","In paese dicono:","«È un povero matto,","si riempie|il giardino|di sassi.»"]),
 ('b',["Lui continua,|anche di notte.","93.000 ore,|da solo.","E alla fine,|nell'orto,|c'è questo:","torri,","grotte,","animali","e tre giganti."]),
 ('b',["Vuole farsi|seppellire|lì dentro.","Non glielo|permettono.","E allora?","Ha quasi|ottant'anni,","e non si ferma:","altri otto anni,","e la tomba|se la fa|al cimitero."]),
 ('b',["Oggi il palazzo|del matto","è un monumento|nazionale."]),
 ('b',["Domani:","un vigile|sepolto|dai regali."])],v=1.18,gap=.12,coda=.5)
I,T=vo.I,vo.T; FIN=vo.dur
def lettere(c,t,x,y):
    r=random.Random(2)
    for j in range(8): u=t+.18; vx=r.uniform(-60,520); vy=r.uniform(-760,-360); lettera(c,x+vx*u,y+vy*u+620*u*u,r.uniform(-1,1)+u*r.uniform(-4,4),.8)
def draw(c,t):
    i=max(j for j in range(7) if t>=I(j)-(0 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        d=T(0,1)-.05
        if t<d:
            if VAR==1:   # primo piano: lo scarpone contro il sasso
                strada_campagna(c,t); q=min(1,t/.35); sasso(c,690,1560,3.0,viso=1,t=t); z=-.25+.12*math.sin(t*3)
                c.save(); c.translate(250+30*q,1560); c.rotate(z); linea(c,[(0,-120),(-120,-900)],190,PC['pk'],b=22); poly(c,[(-110,0),(-120,-190,100,-190,130,-130),(300,-110,330,-20,300,0)]); forma(c,'#3a2618',14,30); c.restore(); lettere(c,t,420,860); beep(c,600,930,t,'TOC!',150)
            elif VAR==2 and t<.75:  # il postino con il sasso in mano, dietro il palazzo
                orto(c,t); palazzo(c,540,1330,1.02,t); z=1+.05*t; c.translate(540,1200); c.scale(z,z); c.translate(-540,-1200); postino(c,400,1990,1.9,t,umore=1,borsa=0,gx=.9,gy=-.1,mani=((-150,-240),(190,-400)),occ='g'); sasso(c,800,1240,1.75,rot=.05*math.sin(t*5),k=K0)
            else:
                u=cl((t-(.75 if VAR==2 else 0))/1.); strada_campagna(c,t,v=60*u); sasso(c,520,1610,1.25,viso=1,t=t,k=K0); R=lerp(.34,.72,ease(u)); postino(c,lerp(400,450,u),1600-30*math.sin(PI*min(1,u*1.2)),1.34,t,rot=R,occ='g',b=.8,gx=.8,gy=.6,mani=((-120,-500),(250,-430)),ditini=True); sasso(c,520,1610,1.25,viso=1,t=t,k=K0); lettere(c,u,720,820)
                if u<.9: beep(c,560,1350,t,'TOC!',120)
        else:
            orto(c,t); q=ease((t-d)/1.1); palazzo(c,540,1360,1.03,t,q); 
            if q<1: Z.polvere(c,540,1360,t); 
            postino(c,540,1800,.98,t,P=PV,borsa=0,umore=1,occ='g' if t<d+.5 else 'n',mani=((-210,-430),(210,-430)) if t>T(0,2) else ((-120,-170),(120,-170)),ditini=t>T(0,2))
    elif i==1:
        n,k,q,z,g,b=T(1,1),T(1,2),T(1,3),T(1,4),T(1,5),T(1,6)
        if t<q-.05:
            v=(t-I(1))*330; strada_campagna(c,t,v)
            for j in range(5):   # consegna le lettere
                sx=900+j*560-v; casetta(c,sx,1330,1.15,CK[j%6]); u=(1010-sx)/260
                if 0<u<1: w=ease(u); lettera(c,lerp(640,sx-10,w),lerp(1290,1250,w)-260*math.sin(PI*w),u*6,.9)
            postino(c,500,1600-22*abs(math.sin(t*8)),1.4,t,rot=.05,umore=1,gx=.6,mani=((-150-50*math.sin(t*8),-210),(150-50*math.sin(t*8),-210)))
            if t>k: u=pp(t,k); etich(c,'KM %d'%min(30,int((t-k)/max(.1,q-k-.4)*30)),800,760,76,'#2f6fc0',p=u,rot=.05)
        elif t<g-.05:
            strada_campagna(c,t); u=ease((t-z)/.55) if t>z else 0; X,Y=lerp(660,466,u),lerp(1190,1262,u); postino(c,400,1600,1.5,t,borsa=0,umore=1,occ='g',gx=.8,gy=.1+.5*u,mani=((-120,-170),((X-400)/1.5,(Y-1600)/1.5+20)))
            if u==0: brilla(c,X+50,Y-70,150,t)
            sasso(c,X+50*(1-u)+14*u,Y-14*u,lerp(1.15,.62,u),rot=.12*math.sin(t*3),viso=1,t=t,k=K0)
            if t>z: poly(c,[(430,1240),(534,1232),(540,1330,500,1346,484,1344),(450,1344,430,1320,430,1240)]); forma(c,scuro(PC['vk'],.12),10,10); c.move_to(432,1254); c.line_to(534,1246); st(c,6)
        else:
            strada_campagna(c,t); postino(c,260,1600,1.36,t,umore=1,occ='g',gx=.9,gy=.5,mani=((-190,-420),(190,-420)),ditini=True)
            for j,(x,y,s_) in enumerate(((560,1610,1.),(770,1640,.9),(930,1560,1.15),(690,1500,.8),(880,1420,.75))): w=pp(t,g+j*.13); c.save(); c.translate(x,y); c.scale(w,w); sasso(c,0,0,s_,rot=(-.2,.1,0,.2,-.1)[j],k=SK_[j],viso=t>b and j in(0,2),t=t+j); c.restore()
            if t>b: brilla(c,760,1480,290,t,8)
    elif i==2:
        s_,k,g,m,z=T(2,1),T(2,2),T(2,3),T(2,4),T(2,5)
        if t<g-.05:
            v=(t-I(2))*260; strada_campagna(c,t,v); hop=-20*abs(math.sin(t*8))
            if t<s_-.05:
                postino(c,540,1600+hop,1.5,t,borsa=0,umore=0,gx=.5,mani=((-170,-210),(170,-210)))
                for q in(-1,1): [sasso(c,540+q*(118+(j%2)*36)*1.,1390+hop-j*34,.4,rot=j*.5*q,k=SK_[j]) for j in range(4)]
                for q in(-1,1): x=540+q*128; poly(c,[(x-58,1352+hop),(x+58,1352+hop),(x+52,1430+hop,x+30,1446+hop,x,1446+hop),(x-30,1446+hop,x-52,1430+hop,x-58,1352+hop)]); forma(c,scuro(PC['vk'],.12),10,10); c.move_to(x-58,1368+hop); c.line_to(x+58,1368+hop); st(c,6)
            elif t<k-.05:
                saccone(c,408,1150+hop,1.02,t)
                postino(c,580,1600+hop,1.45,t,rot=.1,borsa=0,umore=0,b=.3,gx=.5,mani=((-160,-318),(150,-200)))
            else:
                postino(c,270,1600+hop,1.4,t,rot=.1,borsa=0,umore=1,gx=.8,mani=((60,-265),(150,-265))); carriola(c,820,1610,1.35,t,9,gira=t*7)
        else:
            orto(c,t); [sasso(c,80+j*92,1400-(j%3)*18,.62,rot=.3*math.sin(j*3),k=SK_[j%5]) for j in range(11)]; [sasso(c,160+j*110,1330,.56,k=SK_[(j+2)%5]) for j in range(8)]; sasso(c,420,1275,.7); sasso(c,540,1262,.7,k=SK_[2]); sasso(c,660,1280,.66,k=SK_[3])
            P_(c,540,1250,.8,PC,t,umore=1,mani=((-130,-190),(150,-400))); [sasso(c,160+j*150,1345,.6,k=SK_[(j+1)%5],rot=.2*j) for j in range(6)]
            for q,(x,y0,K) in enumerate(((250,1760,VA),(840,1760,VB))): P_(c,x,y0,1.2,K,t,umore=0 if q==0 else 2,b=parla(t+q,vo,2,(m,vo.F(2))) if t>m else 0,gx=.5-q,mani=((-110,-190),(100,-400)) if q==0 else ((-110,-400),(110,-190)))
            fumo(c,'È MATTO!',400,600,260,1010,t,m,1e9,92,520)
    elif i==3:
        o,a,t1,g1,b1,w=T(3,1),T(3,2),T(3,3),T(3,4),T(3,5),T(3,6)
        if t<a-.05:
            n=1 if t<o else (int((t-o)*5)%2==0); orto(c,t,n); q=lerp(.18,.72,cl((t-I(3))/(a-I(3)))); palazzo(c,610,1380,.86,t,q,best=0)
            c.save(); c.translate(0,0); sasso(c,390+10*math.sin(t*6),1290-40*abs(math.sin(t*6)),.62); c.restore(); postino(c,230,1700,1.16,t,borsa=0,umore=0,gx=.8,gy=-.2,mani=((60,-330+30*abs(math.sin(t*6))),(140,-340+34*abs(math.sin(t*6)))))
            if n: lampada(c,480,1700,1.2,t)
        else:
            orto(c,t); cavoli(c,1640,7,40,170); F=[(t1,-60,-620,1.5),(g1,90,-120,1.75),(b1,250,-290,1.8),(w,-316,-230,1.62)]; fx,fy,z=0,-330,1.02
            for tt,x_,y_,z_ in F:
                u=ease((t-tt+.14)/.2); fx,fy,z=lerp(fx,x_,u),lerp(fy,y_,u),lerp(z,z_,u)
            c.save(); c.translate(540,1170); c.scale(z,z); c.translate(-fx,-fy); palazzo(c,0,0,1.,t,ease((t-a+.3)/.8)); c.restore()
    elif i==4:
        n,a,h,f,o,g=T(4,1),T(4,2),T(4,3),T(4,4),T(4,5),T(4,6)
        if t<h-.05:
            orto(c,t); palazzo(c,620,1340,.95,t); P_(c,270,1690,1.25,PV,t,umore=1 if t<n else -1,occ='n' if t<n else 'g',gx=.7,gy=-.5 if t<n else 0,mani=((-130,-190),(200,-430)) if t<n else ((-130,-190),(130,-190)))
            if t<n: c.save(); c.translate(760,860); q=pp(t,I(4)+.5); c.scale(q,q); ell(c,0,-60,270,190); fs(c,'#ffffff',11); [ (ell(c,-220-j*60,150+j*56,30-j*9,24-j*6),fs(c,'#ffffff',8)) for j in range(2)]; palazzo(c,0,60,.36,t); c.restore()
            else: timbro(c,'VIETATO',715,890,112,t,n+.1)
        else:
            grad(c,0,1330,('#a9c4d8','#f3e6cf')); [ (linea(c,[(x,1330),(x,1130)],22,'#8d97a3'),linea(c,[(x-44,1196),(x+44,1196)],22,'#8d97a3')) for x in(90,1000)]; c.rectangle(-20,1330,1120,620); f_(c,'#9dbb7f',9); q=cl((t-f)/(g+.7-f)); tomba(c,690,1400,1.05,.08+.92*q,t)
            P_(c,lerp(160,250,ease((t-h)/.5)),1690-14*abs(math.sin(t*7))*(t<g),1.25,dict(PV,capk='#ffffff',bafk='#ffffff'),t,rot=.06,umore=1 if t>g+.5 else 0,gx=.7,mani=((20,-300),(160,-330)) if t<g+.6 else ((-130,-190),(210,-440)))
            if t<g+.5: sasso(c,lerp(330,420,abs(math.sin(t*3.5))),1265,.6,rot=t%1)
            if t>o: etich(c,'%d ANNI'%min(8,1+int((t-o)/max(.1,g-o)*8)),800,560,84,'#d8323c',p=pp(t,o))
    elif i==5:
        m=T(5,1); orto(c,t); palazzo(c,540,1350,1.03,t); [Z.band(c,x,y,150,100,'fr',t) if 0 else None for x,y in()]
        for x in(110,960): asta(c,x,1420,560,'fr',t,1,170,112) 
        for j,(x,K) in enumerate(((180,VA),(430,VB),(690,dict(VA,vk='#2f6fc0',capk='#c8873e')),(930,dict(VB,vk='#8f2f4a',cappello=None)))): P_(c,x,1740,.98,K,t+j,umore=1,occ='g',gx=.4 if j<2 else -.4,gy=-.8,mani=((-150,-420),(150,-420)) if t>m else None,ditini=t>m)
        if t>m: timbro(c,'MONUMENTO',530,600,120,t,m+.35,k='#2f7f5b')
    else:
        incrocio(c,t); mucchio(c,540,1600,24,t,larg=9); vig_testa(c,540,1120,1.15,t,occ='g',gx=.6*math.sin(t*4)); mucchio(c,540,1700,9,t,larg=9,seme=6); mano_g(c,330,1230,250+14*math.sin(t*9),960); mano_g(c,750,1230,830+14*math.sin(t*9+1),960)
        if e>.5: rr(c,244,420,560,82,40); f_(c,'#d8323c',10); txt(c,'segui per la prossima',524,478,48)
    c.restore()
    if i==0:
        if t<T(0,1)-.05: titolo2(c,[['TUTTA COLPA','DI UN SASSO'],['QUESTO SASSO','GLI CAMBIA LA VITA'],['LO VEDI','QUESTO SASSO?']][VAR],300,112,1,['#ffffff',Yl]); serie_tag(c,"L'HA FATTO DAVVERO · 4",120)
        else: tit(c,t,T(0,1),['33 ANNI DOPO'],[Yl],130)
    if i==1:
        if t<T(1,1): tit(c,t,I(1),['FRANCIA','1879'],['#ffffff',Yl],124)
        elif t<T(1,2): tit(c,t,T(1,1),['FERDINAND','CHEVAL'],['#ffffff',Yl],116)
        elif t<T(1,3): tit(c,t,T(1,2),['OGNI GIORNO'],['#ffffff'],116)
        elif t<T(1,5): tit(c,t,T(1,3),['CHE STRANO!'] if t<T(1,4) else ['IN TASCA!'],[Yl],124)
        else: tit(c,t,T(1,5),['IL GIORNO DOPO'],['#ffffff'],110)
    if i==2:
        if t<T(2,3)-.05: k=0 if t<T(2,1)-.05 else 1 if t<T(2,2)-.05 else 2; tit(c,t,(I(2),T(2,1)-.05,T(2,2)-.05)[k],[('LE TASCHE','IL SACCO','LA CARRIOLA')[k]],[Yl],130)
        else: tit(c,t,T(2,3),['IN PAESE…'],['#ffffff'],116)
    if i==3:
        if t<T(3,1): tit(c,t,I(3),['ANCHE DI NOTTE'],['#ffffff'],112)
        elif t<T(3,2)-.05: tit(c,t,T(3,1),['93.000 ORE','DA SOLO'],[Yl,'#ffffff'],124)
        else: k=max([j for j in range(3,7) if t>=T(3,j)-.05] or [2]); tit(c,t,T(3,k)-.05,[('GUARDA!','TORRI','GROTTE','ANIMALI','TRE GIGANTI')[k-2]],[Yl],140)
    if i==4:
        if t<T(4,1): tit(c,t,I(4),['L\'ULTIMO','DESIDERIO'],['#ffffff',Yl],112)
        elif t<T(4,2): tit(c,t,T(4,1),['NO.'],[Ro],170)
        elif t<T(4,3): tit(c,t,T(4,2),['E ALLORA?'],['#ffffff'],130)
        elif t<T(4,4): tit(c,t,T(4,3),['QUASI 80 ANNI'],[Yl],116)
        elif t<T(4,6): tit(c,t,T(4,4),['RICOMINCIA!'],[Yl],130)
        else: tit(c,t,T(4,6),['FATTA','ANCHE QUELLA'],['#ffffff',Yl],112)
    if i==5: tit(c,t,I(5),['OGGI'],[Yl],150)
    if i==6: tit(c,t,I(6),['DOMANI'],[Yl],140)
eff=[(.05,'pop'),(.78,'thud'),(T(0,1),'whoosh'),(T(0,2),'ding'),(I(1),'whoosh'),(T(1,3),'pop'),(T(1,4)+.5,'pop'),(T(1,5)+.05,'pop'),(T(1,5)+.3,'pop'),(T(1,5)+.55,'pop'),(T(2,1),'thud'),(T(2,2),'thud'),(T(2,4),'boing'),(I(3),'whoosh'),(T(3,2)-.1,'whoosh'),(T(3,3),'pop'),(T(3,4),'pop'),(T(3,5),'pop'),(T(3,6),'thud'),(T(4,1)+.1,'thud'),(T(4,3),'whoosh'),(T(4,6)+.5,'ding'),(T(5,1)+.35,'thud'),(I(6),'whoosh')]
if __name__=='__main__':
    cornice('cheval',draw,vo,eff,'Last Cappuccino in Rio',4,[.02,.6,T(0,1)+.5,T(0,2)+.6,I(1)+.4,T(1,1)+.9,T(1,2)+1.2,T(1,3)+.6,T(1,4)+.4,T(1,5)+.6,T(1,6)+.6,I(2)+.4,T(2,1)+.5,T(2,2)+.5,T(2,4)+.7,I(3)+.6,T(3,1)+.3,T(3,1)+1.2,T(3,2)+.9,T(3,3)+.35,T(3,4)+.35,T(3,5)+.35,T(3,6)+.7,I(4)+1.,T(4,1)+.6,T(4,3)+.4,T(4,5)+.5,T(4,6)+1.1,I(5)+.7,T(5,1)+.9,I(6)+.3,T(6,1)+.6,FIN-.1],{'sasso','palazzo','trentatré','1879','trenta','tasca','belli','sacco','carriola','matto','notte','93000','torri','grotte','animali','giganti','permettono','ottantanni','otto','tomba','monumento','nazionale','vigile','regali'})
