from scene1 import *
PH=[dict(cap='caschetto',capk='#2b2030',vest='camicia',vk='#8a5bd1',v2='#ffffff',w=80,fase=.3,ciglia=1),dict(cap='ciuffo',capk='#d2a24a',vest='maglia',vk='#e98a4a',v2='#ffffff',w=90,fase=1.),dict(cap='afro',capk='#2b1c14',pelle='#9a6240',vest='camicia',vk='#37a26c',v2='#ffffff',w=90,fase=1.8),dict(cap='chignon',capk='#c9b48a',vest='cappotto',vk='#3b6db3',v2='#fff6df',occhiali=1,w=80,fase=2.6)]
VI=[dict(cap='chignon',capk='#8a5a34',vest='abito',vk='#6a8fae',gonna=1,v2='#f3ead6',ciglia=1,grembiule='#f3ead6',w=82,fase=.6),dict(cap='corti',capk='#c9b48a',vest='camicia',vk='#b0895a',v2='#fff6df',w=96,naso='g',pk='#7a6a50',calze='#ffffff',fase=1.7)]
PA=[dict(cap='chignon',capk='#cfcac0',vest='cappotto',vk='#4f7a5a',v2='#f3ead6',occhiali=1,w=84,cappello='paglia',ck='#d9b27a',cf='#c8322e',fase=.4),dict(cap='calvo',capk='#cfcac0',vest='camicia',vk='#d9a23a',v2='#fff6df',barba='piena',barbak='#cfcac0',w=104,naso='g',cappello='coppola',ck='#5a4632',fase=1.6)]
def pietra_v(c,*a_,**k): pietra(c,*a_,**dict(k,data=0))   # pietre del 1735 e generiche: senza la data 1819
# =========================================================== B1
@sc(a('B1.0',d=-.5))
def b1_0(c,t,e):
    f=a('B1.0','contadino',-.2); p=a('B1.0','pietra',-.2)
    if t<p: manifesto(c,t,e,t>f); return
    u=t-p; m=a('B1.0','ha',-.1) if 0 else a('B1.0','spostata',-.75); q=ease((t-m)/.8); xp=lerp(1060,1330,q); fr=((u+.1)%1.0)
    x=(lerp(500,690,ease(fr/.45)) if fr<.45 else lerp(690,500,ease((fr-.45)/.5))) if t<m else lerp(560,960,q)
    c.save(); metti_cam(c,cam([(0,960,580,1.1,0),(m,1020,580,1.1,.8)],t)); campo(c,t,xp); polvere(c,x-220,985,t) if t<m or q<1 else None; trattore(c,x,1000,1.12,t,occ='s',umore=2); pietra(c,xp,975,1.25,t,occ='g',b=.6 if (.38<fr<.7 or 0<q<1) else 0,umore=-1,rot=.06*math.sin(t*30)*(.38<fr<.6 or 0<q<1),bl=False); c.restore()
    if t<m and .42<fr<.8: su(c,960,300,back((fr-.42)/.12),lambda:scr_nome(c,'DONG!',0,0,170,ROS),-.08)
def due_comuni(c,t,chi=None,b=0):
    grad(c,0,0,0,1080,[(0,'#9fd6e2'),(1,'#f4ecc8')]); c.paint(); c.rectangle(-700,880,1660,420); fs(c,'#d09a50',9); c.rectangle(960,880,1700,420); fs(c,'#8fc05c',9); tratti(c,[(960,890),(960,1100)],16)
    municipio(c,400,930,1.0,'#f0dcae','be',t,b=b if chi==0 else 0); municipio(c,1520,930,1.0,'#d9e2f2','fr',t+1,b=b if chi==1 else 0)
@sc(a('B1.1',d=-.12))
def b1_1(c,t,e): c.save(); lento(c,e,.02); due_comuni(c,t); pietra(c,960,960,.9,t,gx=math.sin(t*2)); c.restore()
@sc(a('B1.2',d=-.12))
def b1_2(c,t,e):
    c.save(); metti_cam(c,cam([(0,620,560,1.35,0),(a('B1.2'),640,560,1.42,3)],t)); due_comuni(c,t,0,parla(t,'B1.2') if t>a('B1.2','ero',-.1) else 0); c.restore()
    fumetto(c,'Ero contento, il mio comune era più grande!',1330,330,800,620,t,a('B1.2','ero',-.1),1e9,66,660)
@sc(a('B1.3',d=-.12))
def b1_3(c,t,e):
    c.save(); metti_cam(c,cam([(0,1300,560,1.35,0),(a('B1.3'),1280,560,1.42,3)],t)); due_comuni(c,t,1,parla(t,'B1.3') if t>a('B1.3','una',-.1) else 0); c.restore()
    fumetto(c,'Una nuova guerra di confine dovremmo riuscire a evitarla.',590,330,1120,620,t,a('B1.3','una',-.1),1e9,62,700)
@sc(a('B1.4',d=-.12))
def b1_4(c,t,e):
    u=a('B1.4','un',-.15)
    if t<u:
        raggi(c,960,540,'#b4453f','#6a2030',t,.10)
        for i in range(6):
            x,y=(330,960,1590)[i%3],(290,800)[i//3]; q=out((e-.1*i)/.35); s_=.56*q
            if q>0: giornale(c,x+(1-q)*(x-960)*1.5,y,s_,('LA BAGUETTE','THE DAILY SPOON','DER KLATSCH','EL CHISME','THE MORNING FROG','LE PETIT POTIN')[i],('Le tracteur a bougé la frontière','A farmer makes Belgium bigger','Ein Bauer versetzt die Grenze','El tractor que movió un país','Oops! Wrong stone','La Belgique s’agrandit')[i],(-.08,.05,.1,.07,-.05,-.1)[i],t=t)
    else:
        V=[a('B1.4','un',-.15),a('B1.4','trattore',-.2),a('B1.4','sasso',-.2),a('B1.4','frontiera',-.35)]; pf=a('B1.4','perfetta',-.3); raggi(c,960,600,'#f2b632','#e2782c',t,.18)
        for j,v in enumerate(V):
            q=pop(t,v)
            if not q: continue
            c.save(); c.translate(270+j*460,760); c.scale(q,q); c.save(); rr(c,-205,-380,410,480,34); fs(c,'#fff6df',10); rr(c,-205,-380,410,480,34); c.clip()
            if j==0: contadino(c,0,110,.72,t,umore=1)
            if j==1: trattore(c,0,60,.6,t)
            if j==2: pietra(c,0,40,.95,t,gx=.5)
            if j==3: c.rectangle(-210,-390,210,500); col(c,G); c.fill(); c.rectangle(0,-390,210,500); col(c,'#7f9fd6'); c.fill(); tratti(c,[(20*math.sin(t*4),-390),(20*math.sin(t*4),110)],16)
            c.restore(); rr(c,-205,-380,410,480,34); st(c,10); c.restore()
        if t>pf: timbro(c,'STORIA PERFETTA',960,250,130,t,pf)
@sc(a('B1.5',d=-.12))
def b1_5(c,t,e):
    q=ease((e-.5)/3.4); c.save(); metti_cam(c,cam([(0,960,540,1.0,0),(a('B1.5'),960,560,1.5,4)],t)); bosco(c,960+60*q); pietra(c,1010,960,.9,t,gx=-1,occ='g'); foglie(c,t); bosco_vicino(c,960+60*q); 
    for d in(-1,1):
        x=960+d*lerp(140,1040,q); poly(c,[(x,-150),(x,1230),(x+d*1300,1230),(x+d*1300,-150)]); fs(c,'#b3262e',12)
        for j in range(8): c.move_to(x+d*(60+j*130),-150); c.curve_to(x+d*(90+j*130),300,x+d*(40+j*130),800,x+d*(70+j*130),1230); st(c,12,'#8a1a22')
    c.restore(); vign(c,.45)
# =========================================================== B2
def albero(c,x,y,s,segno=0,t=0):
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-120,-1200),(-110,-300,-120,-120,-230,10),(230,10),(120,-120,110,-300,120,-1200)]); forma(c,'#7a5636',11,40,.18)
    for j in range(6): c.move_to(-80+j*30,-1150); c.curve_to(-70+j*30,-700,-95+j*34,-400,-80+j*34,-40); st(c,6,'#5b3f2c')
    if segno: poly(c,[(-104,-330),(-40,-300,-40,-120,-112,-90),(-118,-160,-112,-260,-104,-330)]); fs(c,'#e3bf86',8)
    c.restore()
def numero(c,n,t,t0): su(c,150,150,pop(t,t0),lambda:(ell(c,0,0,92,92),fs(c,NOTTE,10,G),txt(c,str(n),0,42,120,G,f=ID)))
@sc(a('B2.0',d=-.5))
def b2_0(c,t,e):
    s_,d=a('B2.0','tronco',-.3),a('B2.0','se',-.2)
    if t<s_: c.save(); metti_cam(c,cam([(0,960,540,1.0,0),(a('B2.0','spostata'),1010,600,1.25,2.5)],t)); bosco(c,960); foglie(c,t); albero(c,1180,1010,1.0,1); pietra(c,975,1000,1.05,t,umore=0,gx=.6); c.restore()
    elif t<d: c.save(); metti_cam(c,cam([(0,1080,780,1.7,0),(s_,1080,780,2.0,3)],t)); bosco(c,960); albero(c,1180,1010,1.0,1); q=ease((t-s_)/.6); pietra(c,lerp(975,760,q),1000,1.05,t,umore=0,gx=1); cerchio(c,1115,800,150,t,s_+.55,r2=170); c.restore()
    else:
        al=a('B2.0','lasciare',-.3); u=t-d; c.save(); metti_cam(c,cam([(0,960,560,1.02,0),(al,1050,560,1.12,.6)],t)); bosco(c,960); albero(c,1330,1010,1.05,1); x=lerp(200,540,ease(u/1.2)); trattore(c,x,1010,1.05,t,occ='g' if t>al else 'n',umore=-1 if t>al else 0); q=ease((t-a('B2.0','spostare',-.2))/.7); pietra(c,lerp(1080,880,q) if 0 else 1090,1000,.95*(1-q)+.001,t); c.restore()
        if t>al: su(c,1330,300,pop(t,al),lambda:scr_nome(c,'E L’ALBERO?',0,0,130,'#ffffff'))
    numero(c,1,t,a('B2.0',d=0))
@sc(a('B2.1',d=-.12))
def b2_1(c,t,e):
    p=a('B2.1','proprietario',-.3); c.save(); lento(c,e,.015); bosco(c,860); foglie(c,t)
    for j in range(4): c.save(); c.translate(330+j*150,1000); poly(c,[(-9,0),(-7,-190),(7,-190),(9,0)]); fs(c,'#8a5a33',7); ell(c,0,-220,46,60); fs(c,'#7f9b4a',8); c.restore()
    if t>p:
        c.rectangle(1090,560,560,430); forma(c,'#e8d9b4',11,30); poly(c,[(1040,570),(1370,390),(1700,570)]); fs(c,'#9f4a3a',11); rr(c,1300,700,150,290,12); fs(c,'#5b6f4a',10); ell(c,1425,850,10,10); fs(c,G,5); rr(c,1510,690,100,110,8); fs(c,'#ffe7a0',9)
    else:
        c.rectangle(1300,560,26,440); fs(c,'#8a5a33',8); rr(c,1080,420,470,220,20); fs(c,'#fff6df',10); testo(c,'BOSCO',1315,520,84,INK,f=ID); testo(c,'non è un campo',1315,595,54,'#6a4a30',f=ID)
    c.restore(); fumetto(c,'Mai spostata, quella pietra.',760,330,1290,600,t,a('B2.1','aver',-.3),1e9,72,660); numero(c,2,t,a('B2.1',d=0))
@sc(a('B2.2',d=-.12))
def b2_2(c,t,e):
    m=a('B2.2','molto',-.25); grad(c,0,0,0,1080,[(0,'#4f7a86'),(1,'#2b4a58')]); c.paint(); c.save(); metti_cam(c,cam([(0,960,540,1.,0),(m-1.8,960,420,1.25,2)],t)); c.translate(960,540); c.rotate(-.02); carta(c,1250,1060,'#f6eed8'); testo(c,'IL GIORNALE DELLA ZONA',0,-400,82,INK,f='Fraunces',maxw=1100); c.move_to(-570,-365); c.line_to(570,-365); st(c,6); testo(c,'14 maggio 2021',0,-315,40,'#7a6a50',f='Fraunces')
    q=ease((t-m)/.7); 
    if q>0: c.rectangle(-500,-128,1000*q,92); col(c,'#ffe04a',.95); c.fill()
    testo(c,'La pietra è stata spostata,',0,-170,68,INK,f='Fraunces'); testo(c,'quasi di sicuro, molto tempo fa',0,-60,68,INK,f='Fraunces')
    for j in range(9): c.move_to(-540,40+j*48); c.line_to(540-(200 if j==8 else 0),40+j*48); st(c,9,'#cfc4a8')
    c.restore(); numero(c,3,t,a('B2.2',d=0))
@sc(a('B2.3',d=-.12))
def b2_3(c,t,e):
    s_=a('B2.3','sola',-.9)
    if t<s_: manifesto(c,t,e,0); timbro(c,'NON SI SA',960,560,170,t,a('B2.3','non',-.05)); 
    else: q=ease((t-s_)/.8); c.save(); metti_cam(c,cam([(0,960,560,1.1,0),(s_,960,640,1.5,2.5)],t)); bosco(c,960,2); alone(c,960,800,620,'#fff0b0',.55); pietra(c,960,985,1.25,t,occ='g',gx=math.sin(t*2)); c.restore(); vign(c,.6)
def microfono(c,x,y,s,rot): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rr(c,-22,0,44,330,18); fs(c,'#2b2f3c',9); rr(c,-52,-20,104,56,14); fs(c,'#c8322e',9); ell(c,0,-78,62,72); fs(c,'#7a8090',10); [ (c.move_to(-50,-78+q*26),c.line_to(50,-78+q*26),st(c,5,'#4f5564')) for q in(-1,0,1)]; c.restore()
@sc(a('B2.4',d=-.2))
def b2_4(c,t,e):
    c.save(); lento(c,e,.03,960,480); bosco(c,960,2); alone(c,960,560,800,'#fff0b0',.45); pietra(c,960,1130,2.7,t,b=bocca(t,'B2.4'),occ='s',umore=0,gx=-.4); c.restore()
    for x,r in((560,.75),(1390,-.75),(1210,-.35)): microfono(c,x,980+6*math.sin(t*3+x),.95,r)
@sc(a('B2.5',d=-.12))
def b2_5(c,t,e):
    n=a('B2.5','bella',-.1); c.save(); lento(c,e,.018); raggi(c,960,700,'#5a2a5f','#2a1238',t,.10); poly(c,[(760,700),(1160,700),(1420,1100),(500,1100)]); fs(c,'#c8322e',10); alone(c,960,600,620,'#fff0b0',.6); cartone(c,960,985,1.12,t,rot=.02*math.sin(t*2))
    for j,x in enumerate((230,520,1400,1690)):
        c.save(); c.translate(x,1180); c.scale(.95,.95); pers(c,PH[j],t,mani=((-50,-420),(60,-420)),gx=(1 if x<960 else -1)); rr(c,-70,-470,140,96,14); fs(c,'#2b2f3c',9); ell(c,0,-422,34,34); fs(c,'#8fb6c4',8); c.restore(); f=(t*.9+j*.31)%1
        if f<.14: alone(c,x+40,720,190,'#ffffff',.75*(1-f/.14))
    c.restore(); su(c,960,150,pop(t,a('B2.5','famoso',-.1)),lambda:scr_nome(c,'FAMOSO',0,0,140,G))
    if t>a('B2.5','smentita',-.3): timbro(c,'SMENTITA',960,820,110,t,a('B2.5','smentita',-.3)); 
@sc(a('B2.6',d=-.12))
def b2_6(c,t,e):
    i=a('B2.6','iscrivetevi',-.15); c.save(); lento(c,e,.015); bosco(c,1000); foglie(c,t,8); pietra(c,1330,985,1.25,t,gx=-.8,umore=1); u=abs(math.sin(t*2.6)); ell(c,760,1030,190,44); fs(c,'#5b3f22',9); poly(c,[(430,1030),(520,900,620,930,640,1030)]); fs(c,'#8a6236',9)
    P_(c,880,1010,.98,AP[1],t,mani=((-150,-240-60*u),(-60,-330-60*u)),gx=-.6,umore=1); c.save(); c.translate(745,1000-70*u); c.rotate(.22); c.move_to(0,0); c.line_to(0,-360); st(c,26); c.move_to(0,0); c.line_to(0,-360); st(c,14,'#d9b27a'); poly(c,[(-46,-20),(46,-20),(40,70),(0,104),(-40,70)]); fs(c,'#aab2c0',9); c.restore(); bosco_vicino(c,1000); c.restore()
    if t>i: su(c,960,190,pop(t,i),lambda:(rr(c,-420,-86,840,150,40),fs(c,'#c8322e',10),txt(c,'ISCRIVETEVI',0,28,112,'#ffffff',f=ID)))
# =========================================================== B3
OP=[dict(cap='corti',capk='#2b2030',vest='maglia',vk='#e98a2c',v2='#f4e36a',cappello='coppola',ck='#3b6db3',w=104,naso='g',barba='pizzo',fase=.2),dict(cap='ciuffo',capk='#d2a24a',vest='maglia',vk='#e98a2c',v2='#f4e36a',w=86,naso='a',fase=1.3)]
@sc(a('B3.0',d=-.5))
def b3_0(c,t,e):
    r=a('B3.0','rimettiamo',-.2); q=ease((t-r)/.9); X=lerp(1300,640,q); c.save(); metti_cam(c,cam([(0,960,570,1.06,0),(a('B3.0'),960,590,1.16,5)],t)); bosco(c,960); foglie(c,t,8); tratti(c,[(640,830),(640,1180)],16)
    if q<1: c.save(); c.translate(640,985); poly(c,[(-120,0),(-122,-240),(-122,-370,122,-370,122,-240),(120,0)]); col(c,'#ffffff',.22); c.fill_preserve(); c.set_dash([24,18]); st(c,8,'#ffffff'); c.set_dash([]); c.restore()
    if t>a('B3.0','andava',-.6) and q<.05: 
        u=ease((t-a('B3.0','andava',-.6))/.4); [ (c.move_to(1160,560),c.curve_to(1100,440,820,440,lerp(1160,700,u),lerp(560,540,u)),st(c,w,k)) for w,k in((30,INK),(16,ROS))]; poly(c,[(690,570),(680,490),(760,530)]); fs(c,ROS,8)
    pietra(c,X,985-150*math.sin(PI*q),1.12,t,umore=1 if q>0 else 0,gx=-.8); bosco_vicino(c,960); c.restore()
    if t>a('B3.0','finisce',-.1): su(c,960,240,pop(t,a('B3.0','finisce',-.1)),lambda:scr_nome(c,'TUTTO RISOLTO',0,0,130,'#7ee08a'))
@sc(a('B3.1',d=-.12))
def b3_1(c,t,e):
    x=lerp(200,620,out(e/3)); c.save(); lento(c,e,.015); bosco(c,960+30*e); tratti(c,[(1180,830),(1180,1180)],16); pietra(c,1440,965,1.12,t,gx=-1,umore=1)
    for j in(1,0): P_(c,x+j*-10+(260 if j==0 else 0),1000-abs(math.sin(t*6+j))*10,.98,OP[j],t,umore=1,gx=1,mani=((40,-190),(150,-190)) if j==0 else ((-110,-180),(60,-420)))
    c.save(); c.translate(x+470,1000); poly(c,[(-90,-190),(150,-190),(110,-80),(-40,-80)]); forma(c,'#3b8f6b',10,24); ell(c,130,-36,42,42); fs(c,'#2b2f3c',9); ell(c,130,-36,16,16); fs(c,G,6); c.move_to(-30,-84); c.line_to(-60,-4); st(c,14); c.restore(); c.restore()
@sc(a('B3.2',d=-.35))
def b3_2(c,t,e):
    k=a('B3.2','no',-.25); raggi(c,960,540,'#c8322e','#7a1420',t,.10); q=pop(t,k,.25); c.save(); c.translate(960,540); c.scale(.8+.2*q,.8+.2*q); P=[(math.cos(PI/8+j*PI/4)*380,math.sin(PI/8+j*PI/4)*380) for j in range(8)]; poly(c,P); fs(c,'#ffffff',14); poly(c,[(x*.9,y*.9) for x,y in P]); fs(c,'#e23a45',8); testo(c,'E INVECE' if t<k else 'NO',0,60 if t<k else 120,150 if t<k else 340,'#ffffff',f=ID,maxw=600); c.restore()
@sc(a('B3.3',d=-.12))
def b3_3(c,t,e):
    d,m=a('B3.3','nemmeno',-.1),a('B3.3','nemmeno',-.1,2); c.save(); lento(c,e,.02); bosco(c,960); pietra(c,960,965,1.25,t,occ='g',umore=-1,gx=math.sin(t*3))
    for j,x in enumerate((450,1470)): P_(c,x+(1 if j else -1)*60*ease((t-d)/.6),1000,1.0,OP[j],t,mani=((-120,-450),(120,-450)),ditini=True,occ='g',umore=-1,gx=(1,-1)[j])
    c.restore()
    if t<d: su(c,960,200,pop(t,a('B3.3','operai',-.2)),lambda:scr_nome(c,'GIÙ LE MANI',0,0,140,'#ffffff'))
    elif t<m: su(c,960,200,pop(t,d),lambda:scr_nome(c,'NEMMENO DI 2 METRI',0,0,120,G))
    else: su(c,960,200,pop(t,m),lambda:scr_nome(c,'NEMMENO PER RIMETTERLA A POSTO',0,0,88,G))
def ministero(c,x,y,s,k,ban,t):
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-330,-40,660,40); fs(c,scuro(k,.12),10); c.rectangle(-290,-330,580,290); forma(c,scuro(k,.18),10,20)
    for j in range(6): c.rectangle(-270+j*98,-330,48,290); forma(c,k,8,14,.14)
    c.rectangle(-320,-380,640,54); fs(c,k,10); poly(c,[(-340,-380),(0,-540),(340,-380)]); forma(c,k,10,30,.12); testo(c,'ESTERI',0,-405,62,INK,f=ID); c.restore(); asta(c,x,y-540*s,170*s,ban,t,170*s,112*s)
@sc(a('B3.4',d=-.12))
def b3_4(c,t,e):
    k=a('B3.4','commissione',-.4)
    if t<k: 
        c.save(); lento(c,e,.02); grad(c,0,0,0,1080,[(0,'#7fa7c9'),(1,'#dfe3d0')]); c.paint(); c.rectangle(-20,900,2000,220); fs(c,'#b9b09a',9); ministero(c,450,930,1.15,'#f0e2c0','be',t); ministero(c,1470,930,1.15,'#dde4f0','fr',t+1)
        for j in range(3): u=(e*.55+j*.33)%1; x=lerp(700,1220,u if j%2 else 1-u); c.save(); c.translate(x,470-240*u*(1-u)*2); c.rotate(math.sin(t*3+j)*.2); c.rectangle(-60,-40,120,80); fs(c,'#ffffff',8); poly(c,[(-60,-40),(0,14),(60,-40)],0); st(c,7); ell(c,0,6,13,13); fs(c,'#c8322e',5); c.restore()
        c.restore()
    else:
        u=t-k; c.save(); metti_cam(c,cam([(0,960,540,1.05,0),(k,960,520,1.2,3)],t)); stanza(c,'#5f6a4f','#8a6a48','#3a4030',3); 
        rr(c,720,190,480,630,12); forma(c,'#6b4228',12,30); [ (rr(c,760+j*210,240+i*280,190,240,8),fs(c,'#7d5235',7)) for i in(0,1) for j in(0,1)]; ell(c,1165,520,16,16); fs(c,G,6); rr(c,770,90,380,84,12); fs(c,'#e9d9a8',8); testo(c,'COMMISSIONE',960,130,44,INK,f=ID); testo(c,'DEI CONFINI',960,166,34,INK,f=ID)
        for (x,y,d) in((720,190,1),(1200,190,-1)):
            for r_ in(70,130,190): c.arc(x,y,r_,0 if d>0 else PI/2,PI/2 if d>0 else PI); st(c,4,'#f2f2ee')
            for an in(.1,.55,1.0,1.45): c.move_to(x,y); c.line_to(x+d*math.cos(an)*200,y+math.sin(an)*200); st(c,4,'#f2f2ee')
        y=430+60*math.sin(t*1.5); c.move_to(1080,190); c.line_to(1080,y); st(c,4,'#f2f2ee'); ell(c,1080,y,22,26); fs(c,INK,0); [ (c.move_to(1080,y),c.line_to(1080+d*40,y+q*16),st(c,5)) for d in(-1,1) for q in(-1,0,1)]
        c.restore(); su(c,960,930,pop(t,a('B3.4','millenovecentotrenta',-.1)),lambda:scr_nome(c,'ULTIMA RIUNIONE: 1930',0,0,110,G))
@sc(a('B3.5',d=-.12))
def b3_5(c,t,e):
    r=a('B3.5','una',-.15,2) if 1 else 0; inv=a('B3.5','invece',-.1)
    if t<inv:
        grad(c,0,0,0,1080,[(0,'#a9a38f'),(1,'#7a745f')]); c.paint(); 
        for j in range(3): 
            n=int(5+j*2+e*3)
            for i in range(min(n,14)): c.save(); c.translate(420+j*540+(7*math.sin(i*3+j)),960-i*46); rr(c,-190,-40,380,44,5); fs(c,('#f6eed8','#e3d5a8','#fffaf0')[i%3],7); c.restore()
    else:
        c.save(); metti_cam(c,cam([(0,960,540,1.02,0),(inv,960,600,1.25,6)],t)); sfondo('museo',lambda k:(stanza(k,'#5a3f6a','#9a7550','#38244a',1),alone(k,960,500,700,'#fff0b0',.5)),c); rr(c,730,900,460,130,8); forma(c,'#e6dfcf',10,30); pietra(c,960,902,1.35,t,gy=.2,umore=0,gx=math.sin(t))
        for x in(520,960,1400): 
            if x==960: continue
            c.rectangle(x-12,800,24,240); fs(c,G,8); ell(c,x,790,26,26); fs(c,G,8); ell(c,x,1042,60,14); fs(c,G,7)
        c.move_to(520,820); c.curve_to(700,1010,1220,1010,1400,820); st(c,44); c.move_to(520,820); c.curve_to(700,1010,1220,1010,1400,820); st(c,28,'#b3262e'); c.restore()
        if t>a('B3.5','tocca',-.2): su(c,960,170,pop(t,a('B3.5','tocca',-.2)),lambda:scr_nome(c,'SOLO CHI HA IL DIRITTO',0,0,104,'#ffffff'))
def scarpa(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-150,0),(-160,-210),(-30,-210),(-20,-110,120,-110,180,-30),(186,0)]); forma(c,'#6b3f22',11,26); c.rectangle(-150,0,110,34); fs(c,'#2b1c14',8); c.move_to(-40,8); c.line_to(186,8); st(c,18); rr(c,20,-128,74,62,8); fs(c,G,9); c.restore()
@sc(a('B3.6',d=-.12))
def b3_6(c,t,e): c.save(); lento(c,e,.05); raggi(c,960,560,'#9a6236','#5a3420',t,.10); scarpa(c,960,760,2.2); c.restore()
# =========================================================== C1
@sc(a('C1.0',d=-.5))
def c1_0(c,t,e):
    X,Y=V_EU(9.2,48.8); v=a('C1.0','villaggio',-.2)
    if t<v+.9: c.save(); metti_cam(c,cam([(0,960,540,1.,0),(a('C1.0',d=-.2),X,Y,2.4,2.4)],t)); sfondo('eude',lambda k:mappa(k,V_EU,{'Germany':'#c9b06a'}),c); spillo(c,X,Y,.34*pop(t,v),t); c.restore(); su(c,960,190,pop(t,a('C1.0',d=0)),lambda:scr_nome(c,'1735',0,0,170,G)); su(c,960,930,pop(t,v),lambda:scr_nome(c,'VICINO A STOCCARDA',0,0,96,'#ffffff'))
    else: c.save(); lento(c,t-v,.03); villaggio(c,t); c.restore(); scr_nome(c,'1735',960,190,170,G)
def collana(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,-70,92,.15,PI-.15); st(c,20); c.arc(0,-70,92,.15,PI-.15); st(c,10,G); ell(c,0,34,32,32); fs(c,G,8); c.restore()
def solchi(c,t,x=1800): campo(c,t,x,conf=0)
def scura(c): col(c,'#ffffff',.0)
@sc(a('C1.1',d=-.12))
def c1_1(c,t,e):
    b_,p=a('C1.1','borgomastro',-.2),a('C1.1','primavera',-.25)
    if t<p:
        c.save(); lento(c,e,.02); stanza(c,'#9a7a50','#7a5636','#4a3420',2); rr(c,180,250,520,30,6); fs(c,'#6b4228',9); rr(c,180,500,520,30,6); fs(c,'#6b4228',9); [scarpa(c,290+j*170,250 if i==0 else 500,.42) for i in(0,1) for j in range(3)]
        P_(c,1050,1030,1.2,CAL,t,umore=1,mani=((-110,-250),(120,-300)),gx=.3); scarpa(c,930,770,.5); 
        if t>b_: collana(c,1050,1030-1.2*(150+235-70),1.2)
        c.save(); c.translate(1190+0,640+24*math.sin(t*9)); c.rotate(-.5); c.rectangle(-9,-20,18,130); fs(c,'#d9b27a',7); rr(c,-50,-56,100,46,10); fs(c,'#8a90a0',8); c.restore(); c.restore()
        T='CALZOLAIO' if t<b_ else 'E BORGOMASTRO'; su(c,500 if 0 else 960,150,pop(t,a('C1.1','calzolaio',-.1) if t<b_ else b_),lambda:scr_nome(c,T,0,0,110,G))
    else:
        u=t-p; c.save(); metti_cam(c,cam([(0,960,560,1.02,0),(p,1060,620,1.22,3)],t)); solchi(c,t); pietra_v(c,1330,1000,1.05,t,rot=1.25,occ='g',umore=-1); poly(c,[(1100,1030),(1250,970),(1500,980),(1620,1040)]); fs(c,'#8a5a2a',8); x=lerp(300,820,ease(u/2.4)); P_(c,x,1000,1.0,CAL,t,gx=1,occ='g' if u>1.6 else 'n'); collana(c,x,1000-315,1.0); c.restore()
@sc(a('C1.2',d=-.12))
def c1_2(c,t,e):
    p,r=a('C1.2','prende',-.2),a('C1.2','rimette',-.1); q=ease((t-p)/.5); m=ease((t-p-.5)/max(.3,r-p-.2)); g=ease((t-r-.1)/.35); X=lerp(1250,760,m); c.save(); metti_cam(c,cam([(0,1000,580,1.12,0),(p+.5,860,580,1.12,1.4)],t)); solchi(c,t); ell(c,640,1010,140,28); fs(c,'#6b4420',8)
    if g<=0:
        P_(c,X,1000-abs(math.sin(t*7))*10*(0<m<1),1.0,CAL,t,mani=((-105,-470),(60,-470)) if q>.5 else ((-120,-200),(60,-180)),gx=-1,umore=0); collana(c,X,685,1.0) if q<.5 else None
        pietra_v(c,X-20,lerp(1000,640,q) ,1.0,t,rot=lerp(1.25,0,q),occ='g',gx=-.5)
    else: pietra_v(c,640,lerp(640,1012,g),1.0,t,umore=1,b=.4 if g<1 else 0); P_(c,1010,1000,1.0,CAL,t,mani=((-140,-420),(140,-420)) if g>=1 else None,umore=1,gx=-1); collana(c,1010,685,1.0); polvere(c,640,1000,t) if g>.9 and t<r+1 else None
    c.restore()
    if t>a('C1.2','quello',-.1): su(c,960,200,pop(t,a('C1.2','quello',-.1)),lambda:scr_nome(c,'QUELLO GIUSTO',0,0,130,'#7ee08a'))
@sc(a('C1.3',d=-.12))
def c1_3(c,t,e):
    c.save(); lento(c,e,.04); villaggio(c,t); P_(c,960,1130,1.45,CAL,t,umore=1,mani=((-170,-300),(170,-300)),ditini=True); collana(c,960,1130-1.45*315,1.45); [P_(c,x,1010,.9,GIU[j],t,umore=2,gx=(1 if x<960 else -1)) for j,x in enumerate((240,500,1420,1690))]; c.restore(); su(c,960,150,pop(t,a('C1.3','ringraziano',-.3)),lambda:scr_nome(c,'LO RINGRAZIANO?',0,0,130,G))
@sc(a('C1.4',d=-.12))
def c1_4(c,t,e):
    d=a('C1.4','dieci',-.2); q=ease((t-a('C1.4','carica',-.3))/.6); c.save(); lento(c,e,.015); villaggio(c,t); P_(c,960,1080,1.3,CAL,t,occ='g',umore=-1,mani=((-150,-120),(150,-120))); 
    if q<1: collana(c,960+q*500,1080-1.3*315-q*700,1.3)
    if t>d:
        for j in range(10):
            u=out((t-d-j*.09)/.35)
            if u>0: x,y=1320+(j%5)*96,800-(j//5)*100; ell(c,lerp(960,x,u),lerp(600,y,u)-120*math.sin(PI*u),44,44); fs(c,G,8); txt(c,'1',lerp(960,x,u),lerp(600,y,u)-120*math.sin(PI*u)+17,46,'#a8741a',f=ID)
    c.restore()
    if t<d: timbro(c,'DESTITUITO',960,210,130,t,a('C1.4','carica',-.1))
    else: su(c,960,170,pop(t,d),lambda:scr_nome(c,'10 FIORINI DI MULTA',0,0,120,'#ffffff')); (su(c,1510,990,pop(t,a('C1.4','spese',-.2)),lambda:scr_nome(c,'+ LE SPESE',0,0,96,'#ffffff')) if t>a('C1.4','spese',-.2) else None)
def pollice(c,x,y,s,k='#f1c29a'): c.save(); c.translate(x,y); c.scale(s,s); rr(c,-150,-20,70,180,14); fs(c,'#4f7f8f',11); poly(c,[(-80,0),(-20,-20),(10,-150),(20,-190,86,-180,76,-110),(60,-30),(130,-30),(176,-24,176,20,140,30),(176,40,170,84,132,86),(160,104,150,136,118,136),(130,160,110,174,80,172),(-80,160)]); forma(c,k,11,18,.12); [ (c.move_to(70,q),c.line_to(128,q+2),st(c,7)) for q in(30,84,134)]; c.restore()
@sc(a('C1.5',d=-.12))
def c1_5(c,t,e):
    m=a('C1.5','mettete',-.15); raggi(c,960,560,'#37a26c','#1f6f5a',t,.14); P_(c,560,1090,1.35,CAL,t,umore=-1 if t<a('C1.5','ragione',-.8) else 1,gx=.8); 
    if t>m: su(c,1310,600,pop(t,m)*(1+.04*math.sin(t*5)),lambda:pollice(c,0,0,1.9),-.05)
    su(c,960,150,pop(t,a('C1.5',d=.1)),lambda:scr_nome(c,'E VOI?' if t<m else 'AVEVA RAGIONE LUI',0,0,120,'#ffffff'))
@sc(a('C1.6',d=-.12))
def c1_6(c,t,e):
    g,s_=a('C1.6','giuramento',-.7),a('C1.6','segreto',-.6); c.save(); metti_cam(c,cam([(0,960,540,1.02,0),(a('C1.6'),960,560,1.08,2),(a('C1.6','solo',-.2),380,520,1.75,0),(a('C1.6','solo',0),1500,520,1.75,2.6),(g,960,560,1.08,0),(s_,960,560,1.0,0),(s_+.1,960,520,1.25,3)],t)); villaggio(c,t); col(c,'#1a1030',.45*dopo(t,s_)); c.paint()
    for j,x in enumerate((300,630,960,1290,1620)): P_(c,x,1050+(j%2)*20,1.05,GIU[j],t,mani=((-110,-200),(110,-500)) if t>g and t<s_ else (((-110,-200),(6,-430)) if t>s_ else None),ditini=t>g and t<s_,occ='s' if t>s_ else 'n',gx=(math.sin(t*2+j) if t>s_ else 0))
    c.restore()
    if t>s_: su(c,960,170,pop(t,s_),lambda:scr_nome(c,'UN SEGRETO',0,0,150,G))
# =========================================================== C2
def spaccato(c,t,x=960,w=430,notte=0,y0=520):
    grad(c,0,0,0,y0,[(0,'#22305a'),(1,'#5a6690')] if notte else [(0,'#9fd0dc'),(1,'#f3e8c4')]); c.rectangle(0,0,1920,y0+10); c.fill(); grad(c,0,y0,0,1080,[(0,'#8a5a2e'),(.5,'#6b4222'),(1,'#4a2c16')]); c.rectangle(0,y0,1920,600); c.fill()
    r=random.Random(6)
    for i in range(90): ell(c,r.uniform(0,1920),r.uniform(y0+50,1080),r.uniform(6,20),r.uniform(5,14)); col(c,('#a87a48','#5a381c','#c29a6a')[i%3],.7); c.fill()
    c.rectangle(-20,y0-14,1980,34); fs(c,'#7aa84a',8)
def buca(c,x,w=430,y0=520,h=440): poly(c,[(x-w/2,y0-18),(x-w/2+30,y0+h-60),(x-w/2+50,y0+h,x+w/2-50,y0+h,x+w/2-30,y0+h-60),(x+w/2,y0-18)]); fs(c,'#2e1a10',10)
def coccio(c,k,x,y,s,t,faccia=0,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if k==0: poly(c,[(-70,-30),(-30,-60),(60,-44),(74,20),(10,50),(-60,34)]); forma(c,'#c8653a',9,14)
    if k==1: poly(c,[(-50,40),(-20,-70),(56,-20),(30,48)]); col(c,'#a8dcd0',.9); c.fill_preserve(); st(c,9); c.move_to(-14,-40); c.line_to(24,-12); st(c,6,'#ffffff')
    if k==2: poly(c,[(-60,10),(-36,-44),(24,-52),(62,-6),(40,40),(-30,46)]); forma(c,'#2b2a33',9,14); c.move_to(-26,-20); c.line_to(10,-30); st(c,6,'#5a5866')
    if k==3: poly(c,[(-56,-6),(-34,-26),(-16,-4),(6,-28),(26,-6),(52,-24),(60,2),(58,60,-54,60,-56,-6)]); forma(c,'#fff6e6',9,12)
    if faccia:
        for q in(-1,1): ell(c,q*20,2,12,13); fs(c,'#ffffff',5); ell(c,q*20+4*math.sin(t*2),3,5,6); col(c,INK); c.fill()
        c.move_to(-18,28); c.line_to(18,28); st(c,6); [ (c.move_to(q,20),c.line_to(q,36),st(c,4)) for q in(-10,0,10)]
    c.restore()
@sc(a('C2.0',d=-.5))
def c2_0(c,t,e):
    f=a('C2.0','fondo',-.6)
    if t<f: 
        c.save(); lento(c,e,.02); campo(c,t,1800,conf=0); [P_(c,x,1000,.95,GIU[j],t,mani=((-110,-200),(190,-330)) if j==2 else None,gx=1) for j,x in enumerate((330,560,800))]; u=ease((e-.8)/3); [P_(c,1330+j*210+u*500,1000-abs(math.sin(t*7+j))*10,.92,VI[j],t,gx=1 if u>.1 else -1,umore=-1) for j in(0,1)]; pietra_v(c,1060,990,.9,t); c.restore(); su(c,960,190,pop(t,a('C2.0','mandavano',-.1)),lambda:scr_nome(c,'VIA TUTTI!',0,0,140,'#ffffff')); return
    W=['cocci','pezzi','carbone','gusci']; N=['TEGOLA','VETRO','CARBONE','GUSCI D’UOVO']; c.save(); metti_cam(c,cam([(0,960,540,1.0,0),(f,960,600,1.12,6)],t)); spaccato(c,t,notte=1); buca(c,960,620)
    X=[(760,890),(905,905),(1050,892),(1180,888)]
    for j,w in enumerate(W):
        t0=a('C2.0',w,-.15); q=cl((t-t0)/.4)
        if t>t0: coccio(c,j,X[j][0],lerp(200,X[j][1],q*q),1.15,t,rot=(1-q)*2)
    P_(c,430,512,.62,GIU[0],t,mani=((-60,-300),(170,-260)),gx=1,gy=.5); P_(c,1490,512,.62,GIU[3],t,mani=((-170,-260),(60,-300)),gx=-1,gy=.5); c.restore()
    k=[j for j,w in enumerate(W) if t>a('C2.0',w,-.1)]
    if k: j=k[-1]; su(c,960,170,pop(t,a('C2.0',W[j],-.1)),lambda:scr_nome(c,N[j],0,0,130,G))
@sc(a('C2.1',d=-.12))
def c2_1(c,t,e): c.save(); lento(c,e,.05); grad(c,0,0,0,1080,[(0,'#3a2214'),(1,'#1f100a')]); c.paint(); alone(c,960,560,800,'#ffdf9a',.5); [coccio(c,j,390+j*380,640+10*math.sin(t*2+j),2.5,t,1,(-.1,.06,-.04,.05)[j]) for j in range(4)]; c.restore(); su(c,960,220,pop(t,a('C2.1','testimoni',-.15)),lambda:scr_nome(c,'I TESTIMONI MUTI',0,0,140,G))
@sc(a('C2.2',d=-.12))
def c2_2(c,t,e):
    g,x_2=a('C2.2','sotto',-.2),a('C2.2','solo',-.6); c.save(); lento(c,e,.01); spaccato(c,t)
    for x,k in((520,0),(1400,1)):
        buca(c,x,520); (poly(c,[(x-226,850),(x-206,900),(x-190,960,x+190,960,x+206,900),(x+226,850)]),fs(c,'#7a4c28',6)) if k==1 else None; pietra_v(c,x,852,1.35,t,gx=0,umore=(1 if t>g else 0) if k==0 else (-1 if t>x_2 else 0),occ='g' if k and t>x_2 else 'n')
        if k==0: [coccio(c,j,x-150+j*100,900,.72,t) for j in range(4)]
        if (k==0 and t<g) or (k==1 and t<x_2): poly(c,[(x-226,850),(x-206,900),(x-190,960,x+190,960,x+206,900),(x+226,850)]); fs(c,'#7a4c28',6); txt(c,'?',x,940,100,'#f3e2b8',f=ID)
    c.restore()
    if t>g: su(c,820,330,pop(t,a('C2.2','giusto',-.3)),lambda:(ell(c,0,0,90,90),fs(c,VER,10),poly(c,[(-44,0),(-12,34),(48,-36)],0),st(c,24,'#ffffff')))
    if t>x_2: su(c,1700,330,pop(t,a('C2.2','spostata',-.4)),lambda:(ell(c,0,0,90,90),fs(c,ROS,10),[ (c.move_to(-34*q,-34),c.line_to(34*q,34),st(c,24,'#ffffff')) for q in(-1,1)]))
@sc(a('C2.3',d=-.12))
def c2_3(c,t,e):
    m=a('C2.3','segreto',-.3); c.save(); lento(c,e,.02); raggi(c,960,600,'#33305f','#15122e',t,.06); alone(c,960,520,700,'#ffdf9a',.35); P_(c,960,1330,1.75,GIU[0],t,mani=((-170,-140),(10,-440)) if t>m else None,occ='s' if t>m else 'n',gx=math.sin(t*1.6)); c.restore()
    if t<m: 
        for j in range(4): coccio(c,j,(330,520,1420,1610)[j],(520,700,700,520)[j]+12*math.sin(t*2+j),1.2,t)
    else: su(c,960,180,pop(t,a('C2.3','morte',-.3)),lambda:scr_nome(c,'FINO ALLA MORTE',0,0,140,G))
CUR=dict(cap='ciuffo',capk='#d2622a',vest='camicia',vk='#7a9a4a',v2='#fff6df',w=84,naso='l',pk='#5a4636',fase=.6)
def cespuglio(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); [ (ell(c,a_,b_,r_,r_*.8),fs(c,INK,0)) for a_,b_,r_ in((-130,-60,98),(0,-100,122),(130,-60,98))]; [ (ell(c,a_,b_,r_-9,r_*.8-9),col(c,'#5f9e4a'),c.fill()) for a_,b_,r_ in((-130,-60,98),(130,-60,98),(0,-100,122))]; c.rectangle(-210,-50,420,56); col(c,'#5f9e4a'); c.fill(); c.move_to(-220,6); c.line_to(220,6); st(c,9); c.restore()
@sc(a('C2.4',d=-.12))
def c2_4(c,t,e):
    w,v,g,m=a('C2.4','mentre',-.3),a('C2.4','gli',-.1,2),a('C2.4','gira',-.35),a('C2.4','risultato',-.15)
    if t<w: c.save(); lento(c,e,.03); villaggio(c,t); P_(c,lerp(300,900,ease(e/2)),1060,1.2,CUR,t,gx=1,occ='g' if e>1.8 else 'n'); c.restore(); return
    if t<g:
        c.save(); metti_cam(c,cam([(0,700,600,1.18,0),(w,760,600,1.24,2.5),(v,1150,580,1.14,.8)],t)); campo(c,t,2300,conf=0); buca2=ell(c,620,1010,170,34); fs(c,'#6b4420',8); pietra_v(c,620,1000,1.0,t,gx=math.sin(t*2),occ='g')
        P_(c,300,1000,.95,GIU[2],t,gx=.8,gy=.5 if t<v else 0,mani=((-100,-200),(150,-240)) if t<v else None,umore=0 if t<v else 2); P_(c,930,1000,.95,GIU[1],t,gx=-.8 if t<v else 1,gy=.5 if t<v else 0,mani=((-150,-240),(100,-200)) if t<v else ((-100,-200),(210,-370+16*math.sin(t*10))),umore=0 if t<v else 2)
        P_(c,lerp(1500,1720,ease((t-v-1)/1.3)),1000-abs(math.sin(t*7))*10*(t>v+1),1.0,CUR,t,gx=-1 if t<v+1 else 1,umore=0 if t<v else -1,occ='g' if t<v else 'n'); c.restore()
        (su(c,1400,240,pop(t,v),lambda:scr_nome(c,'VIA!',0,0,170,ROS)) if t>v else None)
    elif t<m:
        c.save(); metti_cam(c,cam([(0,960,560,1.0,0),(g,960,600,1.25,2.4)],t)); campo(c,t,2300,conf=0); q=back((t-g-.1)/.35); c.save(); c.rectangle(-300,-200,2600,1190); c.clip(); P_(c,960,1330-170*min(1.1,q),1.25,CUR,t,gx=-1,occ='g',bl=False); c.restore(); cespuglio(c,960+4*math.sin(t*14),1010,1.75); c.restore()
    else:
        c.save(); lento(c,t-m,.03); villaggio(c,t); P_(c,700,1080,1.3,CUR,t,umore=-1,occ='g',mani=((-150,-120),(150,-120))); c.restore()
        for j in(0,1): su(c,1220+j*230,620,pop(t,a('C2.4','due',-.1)+j*.15),lambda:(ell(c,0,0,96,96),fs(c,G,10),txt(c,'1',0,36,104,'#a8741a',f=ID)))
        su(c,960,180,pop(t,m),lambda:scr_nome(c,'MULTATO PER UN’OCCHIATA',0,0,104,'#ffffff'))
@sc(a('C2.5',d=-.12))
def c2_5(c,t,e):
    c.save(); metti_cam(c,cam([(0,960,500,1.05,0),(a('C2.5'),960,680,1.35,3.5)],t)); spaccato(c,t); 
    for x in(200,560,1420,1760): c.rectangle(x-30,-150,60,660); fs(c,'#7a5a3e',8)
    buca(c,960,480,h=430); pietra(c,960,760,1.35,t,gy=1,occ='g'); n_=a('C2.5','nelle',-.2); poly(c,[(744,780),(756,870),(770,944,1150,944,1164,870),(1176,780)]); fs(c,'#6b4222',7); [ (c.save(),c.translate(960+(j-1.5)*92+(j-1.5)*30*math.sin(t*2),872),c.scale(.6,.6),c.translate(-0,0),coccio(c,j,0,0,1,t),c.restore()) for j in range(4)] if a('C2.5','ci',-.2)<t<n_ else txt(c,'?',960,915,150+10*math.sin(t*5),G,f=ID,st=INK,sw=24); c.restore()
@sc(a('C2.6',d=-.2))
def c2_6(c,t,e): c.save(); lento(c,e,.03,960,480); bosco(c,1000); foglie(c,t,8); pietra(c,960,1130,2.7,t,b=bocca(t,'C2.6'),occ='n',umore=0,gx=1.1*math.copysign(1,math.sin(t*1.9)),gy=-.2); c.restore()
# =========================================================== C3
def _roma(k):
    grad(k,0,-135,0,820,[(0,'#7fb9dd'),(1,'#fbe6b4')]); k.paint(); 
    for y,kk in((720,'#b9b57a'),(760,'#9aa35f')): 
        k.move_to(-300,1100); k.line_to(-300,y); [k.curve_to(-300+i*260+80,y-80,-300+i*260+170,y-80,-300+(i+1)*260,y) for i in range(10)]; k.line_to(2400,1100); k.close_path(); col(k,kk); k.fill()
    for X,s in((330,1.15),(1640,.95)):
        k.save(); k.translate(X,840); k.scale(s,s); k.rectangle(-330,-50,660,50); fs(k,'#e6d8b8',9); k.rectangle(-280,-430,560,380); fs(k,'#c9a878',0)
        for j in range(6): k.rectangle(-290+j*104,-430,56,380); forma(k,'#f8efdc',8,14,.14)
        k.rectangle(-330,-490,660,62); fs(k,'#f1e4c6',9); poly(k,[(-350,-490),(0,-640),(350,-490)]); forma(k,'#e0785a',10,40); poly(k,[(-250,-510),(0,-605),(250,-510)]); fs(k,'#f8efdc',7); k.restore()
    k.rectangle(-300,836,2700,500); fs(k,'#e2cf9f',9)
    for x in(760,1180): poly(k,[(x-34,840),(x-60,560,x-20,360,x,330),(x+20,360,x+60,560,x+34,840)]); forma(k,'#3f6f4a',9,24)
def roma(c): sfondo('roma',_roma,c,1.0)
@sc(a('C3.0',d=-.5))
def c3_0(c,t,e):
    r=a('C3.0','roma',-.35)
    if t<r: c.save(); lento(c,e,.03); villaggio(c,t); P_(c,960,1080,1.3,CAL,t,umore=0,gx=.3); c.restore()
    else: c.save(); lento(c,t-r,.03); roma(c); P_(c,960,1080,1.3,dict(CAL,vest='toga',vk='#fbf6ea',grembiule=None,cap='ricci',pk='#f1c29a',scarpe='#a8743a'),t,umore=-1,occ='g',gx=math.sin(t*2)); c.restore(); poly_=0; su(c,960,170,pop(t,r),lambda:scr_nome(c,'ROMA ANTICA',0,0,140,G))
def termine(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-150,-40,300,40); fs(c,'#d9d2c0',10); poly(c,[(-92,-40),(-112,-420),(112,-420),(92,-40)]); forma(c,'#efe9da',11,34); c.translate(0,-520); testa(c,dict(cap='ricci',capk='#d9d2c0',pelle='#efe9da',barba='piena',barbak='#d9d2c0',naso='l',guance=0,viso=(92,104),sopk='#a8a08c'),t,umore=0,gx=math.sin(t*.8)*.6); c.restore()
@sc(a('C3.1',d=-.12))
def c3_1(c,t,e): 
    c.save(); lento(c,e,.025); roma(c); alone(c,960,480,640,'#fff6c8',.8); termine(c,960,1040,1.18,t)
    for x in(620,1300): rr(c,x-60,980,120,60,8); fs(c,'#d9d2c0',9); [ (ell(c,x+q*26,962-abs(q)*4,24,24),fs(c,('#c8322e','#f4c542','#7aa84a')[q+1],7)) for q in(-1,0,1)]
    c.restore(); su(c,960,150,pop(t,a('C3.1','termine',-.1)),lambda:scr_nome(c,'TERMINE, IL DIO DEI CONFINI',0,0,92,G))
RE=dict(pk='#f1c29a',scarpe='#a8743a',cap='ricci',capk='#e6e0d4',vest='toga',vk='#8a3f6a',barba='piena',barbak='#e6e0d4',naso='l',w=96)
ARA=dict(cap='corti',capk='#3a2a22',vest='toga',vk='#d9b27a',w=94,naso='g',pk='#f1c29a',scarpe='#a8743a',fase=.9)
@sc(a('C3.2',d=-.12))
def c3_2(c,t,e):
    d=a('C3.2','chi',-.2); k=a('C3.2','chiunque',-.15)
    if t<d: c.save(); lento(c,e,.03); roma(c); P_(c,960,1080,1.35,RE,t,mani=((-150,-300),(190,-420)),b=.2,gx=.4); c.save(); c.translate(960,1080-1.35*560); poly(c,[(-130,-10),(-120,-60),(120,-60),(130,-10)]); fs(c,G,9); [ (poly(c,[(q*50-22,-56),(q*50,-104),(q*50+22,-56)]),fs(c,G,8)) for q in(-2,-1,0,1,2)]; c.restore(); c.restore(); su(c,1500,300,pop(t,a('C3.2','numa',-.2)),lambda:scr_nome(c,'RE NUMA',0,0,110,'#ffffff')); return
    c.save(); lento(c,t-d,.02); roma(c); col(c,'#2a1a4a',.62); c.paint(); pietra(c,1230,1000,1.05,t,viso=0,data=0,rot=.12); q=t>k; P_(c,880,1010,1.15,ARA,t,occ='g',umore=-1,mani=((-150,-420),(150,-420)) if q else ((60,-260),(180,-230)),ditini=q,gx=1 if not q else math.sin(t*4)); nuvola_scura(c,880,240,1.6,t)
    if q:
        for j,x in enumerate((300,1560)):
            for i in range(3): poly(c,[(x+(i-1)*110+(70 if j==0 else -70),560+i*70),(x+(i-1)*110-(30 if j==0 else -30),540+i*70),(x+(i-1)*110-(30 if j==0 else -30),586+i*70)]) if 0 else None
    else:
        f=(t*1.3)%1
        if f<.5: poly(c,[(870,330),(820,460),(880,450),(840,560),(960,410),(900,418),(940,330)]); fs(c,G,9)
    c.restore()
    if t>a('C3.2','maledetto',-.15): (timbro(c,'MALEDETTO',960,900,150,t,a('C3.2','maledetto',-.15)) if not q else su(c,960,900,pop(t,k),lambda:scr_nome(c,'E NESSUNO È COLPEVOLE' if t>a('C3.2','colpa',-.9) else 'CHIUNQUE PUÒ UCCIDERLO',0,0,104,'#ffffff')))
@sc(a('C3.3',d=-.12))
def c3_3(c,t,e):
    b_=a('C3.3','buoi',-.3); c.save(); metti_cam(c,cam([(0,700,600,1.2,0),(b_-.6,1160,600,1.12,.9)],t)); roma(c); solc=0; P_(c,420,1010,1.0,ARA,t,umore=-1,mani=((60,-220),(150,-210)),gx=1); c.move_to(500,830); c.line_to(700,990); st(c,30); c.move_to(500,830); c.line_to(700,990); st(c,17,'#a8743a'); c.move_to(640,930); c.line_to(1000,800); st(c,24); c.move_to(640,930); c.line_to(1000,800); st(c,12,'#a8743a')
    c.save(); c.translate(1290,1010); c.scale(-1,1); bue(c,60,-26,.95,t+1,'#cdb98f',umore=-1); bue(c,0,0,1.0,t,umore=-1,occ='g' if t>b_ else 'n'); c.restore(); 
    if t>b_: nuvola_scura(c,1350,330,1.5*pop(t,b_),t)
    c.restore()
    if t>b_: su(c,960,170,pop(t,b_+.2),lambda:scr_nome(c,'MALEDETTI ANCHE LORO',0,0,112,'#ffffff'))
@sc(a('C3.4',d=-.12))
def c3_4(c,t,e): 
    c.save(); lento(c,e,.02,900,560); roma(c); c.save(); c.translate(1230,1290); bue(c,60,-40,2.0,t,umore=-1,occ='g'); c.restore(); c.restore()
    if t>a('C3.4','poveretti',-.1): su(c,1500,330,pop(t,a('C3.4','poveretti',-.1)),lambda:scr_nome(c,'MUH?',0,0,190,'#ffffff'),.08)
# =========================================================== D1
def mosa(c,t,q,tr=1,conf=0.):
    """mappa vista dall'alto: a sinistra il Belgio, a destra l'Olanda; q=0 fiume con le curve, 1 raddrizzato"""
    col(c,G); c.paint(); V=[(960+(240 if y<540 else 95)*math.sin(y/1080*2*PI*1.0),y) for y in range(-40,1130,20)]; D=[(960+20*math.sin(y/300),y) for y in range(-40,1130,20)]
    poly(c,[(lerp(a_[0],b_[0],conf),a_[1]) for a_,b_ in zip(V,D)]+[(1960,1130),(1960,-40)]); col(c,'#ef9a5a'); c.fill()
    r=random.Random(8)
    for i in range(70): x,y=r.uniform(0,1920),r.uniform(0,1080); poly(c,[(x-16,y+12),(x,y-22),(x+16,y+12)]); col(c,'#1d1a2b',.10); c.fill()
    F=[(lerp(a_[0],b_[0],q),a_[1]) for a_,b_ in zip(V,D)]
    if q>0: poly(c,V,0); st(c,96,'#a9c9b0')
    for w,k in((128,INK),(108,'#4f93ad')): poly(c,F,0); st(c,w,k)
    c.save(); poly(c,F,0); c.set_dash([26,60],-t*60); st(c,7,'#cfe8ee'); c.set_dash([]); c.restore()
    if tr: tratti(c,V,15,'#c8322e')
    return V,D
def nave(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-60,-130),(0,-210),(60,-130),(60,150),(-60,150)]); fs(c,'#7a3a2a',10); [ (c.rectangle(-42,-90+j*76,84,60),fs(c,('#3b6db3','#c8322e','#37b26c')[j],7)) for j in range(3)]; c.restore()
@sc(a('D1.0',d=-.5))
def d1_0(c,t,e):
    b_,s_=a('D1.0','belgio',-.9),a('D1.0','salire',-.6)
    if t<b_: raggi(c,960,560,'#4f8a8f','#24505f',t,.10); P=[(140,560),(550,500),(960,560),(1370,500),(1780,560)]; q=.5+.5*math.sin(t*2.4); P=[(x,y+(90*q-40)*(1 if i%2 else -1)) for i,(x,y) in enumerate(P)]; tratti(c,P,26,'#ffffff'); su(c,960,250,pop(t,a('D1.0','davvero',-.2)),lambda:scr_nome(c,'SI SPOSTANO DAVVERO',0,0,120,G))
    elif t<s_:
        c.save(); metti_cam(c,cam([(0,960,540,1.,0),(b_,1000,520,1.3,3)],t)); sfondo('bv',lambda k:mappa(k,V_BV,NA),c); X,Y=V_BV(5.69,50.79); spillo(c,X,Y,.55*pop(t,b_+.5),t); c.restore(); scr_nome(c,'BELGIO',860,580,100); scr_nome(c,'OLANDA',1290,250,90)
    else: c.save(); lento(c,t-s_,.03); fiume(c,t); barca(c,960,680,1.3,t,(0,3)); c.restore()
@sc(a('D1.1',d=-.12))
def d1_1(c,t,e):
    r=a('D1.1','raddrizzato',-.3); q=ease((t-r)/1.4); c.save(); lento(c,e,.006); mosa(c,t,q); 
    if q>.9: u=(t-r-1.3)/5; nave(c,970,1250-1500*u,.95,t)
    c.restore(); scr_nome(c,'BELGIO',330,560,110); scr_nome(c,'OLANDA',1590,560,110)
    if t<r and t>a('D1.1','mosa',-.2): su(c,960,170,pop(t,a('D1.1','mosa',-.2)),lambda:scr_nome(c,'LA MOSA',0,0,110,'#cfe8ee'))
    if t>a('D1.1','confine',-.2,2): su(c,960,170,pop(t,a('D1.1','confine',-.2,2)),lambda:scr_nome(c,'IL CONFINE NO',0,0,120,ROS))
def auto(c,x,y,s,t): c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-230,-60),(-220,-130,-150,-130,-120,-140),(-70,-230),(90,-230),(150,-140),(230,-120,240,-90,240,-50),(230,-30),(-230,-30)]); forma(c,'#ffffff',10,24); c.rectangle(-226,-96,456,30); col(c,'#2c4270'); c.fill(); poly(c,[(-90,-146),(-56,-208),(-4,-208),(-4,-146)]); fs(c,'#8fb6c4',7); poly(c,[(16,-146),(16,-208),(80,-208),(118,-146)]); fs(c,'#8fb6c4',7); rr(c,-40,-262,80,32,10); fs(c,'#3b6db3' if (t*2)%1<.5 else '#8fc0ff',7); [ (ell(c,q,-28,46,46),fs(c,'#2b2f3c',9),ell(c,q,-28,18,18),fs(c,'#cfd4da',6)) for q in(-130,140)]; c.restore()
@sc(a('D1.2',d=-.12))
def d1_2(c,t,e):
    p=a('D1.2','arrivarci',-.25)
    if t<p:
        c.save(); metti_cam(c,cam([(0,1000,400,1.2,0),(a('D1.2','resta',-.4),1080,290,1.75,1.4)],t)); V,D=mosa(c,t,1,1); q=ease((t-a('D1.2','pezzetto',-.1))/.4); 
        P=[v for v in V if 0<=v[1]<=540]; poly(c,P+[(1035,520),(1035,20)]); col(c,'#ffe58a',.0+.75*q); c.fill(); tratti(c,V,15,'#c8322e'); c.restore(); su(c,1062,420,pop(t,a('D1.2','belgio',-.1)),lambda:scr_nome(c,'BELGIO',0,0,56,'#ffffff')); scr_nome(c,'OLANDA',1640,850,110); scr_nome(c,'BELGIO',260,850,110)
    else:
        u=t-p; c.save(); lento(c,u,.015); campo(c,t,-300,conf=0); c.rectangle(-300,860,2600,150); fs(c,'#6a6f7c',9); tratti(c,[(-250,935),(2200,935)],9); auto(c,lerp(200,700,out(u/1.6)),985,1.25,t); band(c,1500,330,230,150,'nl',t); c.rectangle(1480,320,20,680); fs(c,'#cfd4da',7); P_(c,1180,1010,1.05,AG[0],t,mani=((-110,-190),(66,-455)),gx=.8,b=parla(t,'D1.2')*.5); c.save(); c.translate(1180+72,1010-1.05*470); c.rotate(.2); rr(c,-15,-44,30,84,8); fs(c,'#2b2f3c',7); c.restore(); c.restore(); fumetto(c,'Buongiorno. Possiamo passare da voi?',640,260,1080,520,t,a('D1.2','polizia',-.1),1e9,70,640)
def _palude(k):
    grad(k,0,-135,0,700,[(0,'#6f8290'),(1,'#c9cfc4')]); k.paint(); r=random.Random(12)
    for i in range(26): x,h=-250+i*95+r.uniform(-20,20),r.uniform(180,420); poly(k,[(x-60,680),(x-70,680-h*.6,x-30,680-h,x,680-h),(x+30,680-h,x+70,680-h*.6,x+60,680)]); col(k,mix('#5f7a68','#8a9a94',r.random())); k.fill()
    k.rectangle(-300,670,2700,140); fs(k,'#6f93a0',8); k.rectangle(-300,790,2700,700); fs(k,'#6f8a55',8)
    for i in range(130): x,y=r.uniform(-250,2200),r.uniform(810,1200); h=r.uniform(40,130); k.move_to(x,y); k.curve_to(x+4,y-h*.5,x+10,y-h*.8,x+r.uniform(-10,26),y-h); st(k,6,'#4f6a3a')
OL_=None
def _d13(): pass
@sc(a('D1.3',d=-.12))
def d1_3(c,t,e):
    f=a('D1.3','cadavere',-.5); c.save(); metti_cam(c,cam([(0,960,540,1.02,0),(a('D1.3'),960,580,1.22,5)],t)); sfondo('pal',_palude,c,1.0)
    [P_(c,1330+j*190,1010,.92,PA[j],t,occ='g',umore=-1,gx=-1,mani=((-40,-470),(60,-440)) if j==0 else None) for j in(0,1)] if t>f-1.2 else None
    if t<=f-1.2: k_=parla(t,'D1.3')*0; P_(c,430,1010,1.05,AG[0],t,mani=((-110,-200),(230,-400+14*math.sin(t*8))),gx=1,umore=2); P_(c,1490,1010,1.05,OL,t+.4,mani=((-230,-400+14*math.sin(t*8+2)),(110,-200)),gx=-1,umore=2); band(c,130,250,190,126,'be',t); band(c,1600,250,190,126,'nl',t); su(c,960,430,pop(t,a('D1.3','nessuno',-.2)),lambda:scr_nome(c,'NO, VOI!' if int(t*1.6)%2 else 'TOCCA A VOI!',0,0,96,'#ffffff'))
    if t>f:
        [ (c.rectangle(x-9,760,18,230),fs(c,'#cfd4da',7)) for x in(380,1090)]; q=ease((t-f)/.4); c.rectangle(380,800,710*q,46); fs(c,G,8); c.rectangle(380,800,710*q,46); c.save(); c.clip(); [ (poly(c,[(380+j*90,790),(420+j*90,790),(390+j*90,856),(350+j*90,856)]),col(c,INK),c.fill()) for j in range(10)]; c.restore()
        poly(c,[(520,1010),(540,930,640,940,720,950),(830,930,900,950,930,1010)]); fs(c,'#f2f2ee',10); c.move_to(640,960); c.curve_to(700,985,760,970,820,985); st(c,6,'#b9b9b4')
    for j in range(5): u=(t*.03+j*.21)%1; ell(c,-500+u*2900,780+j*54,480,40); col(c,'#ffffff',.22); c.fill()
    c.restore(); vign(c,.4)
    if t>a('D1.3','testa',-.4): su(c,960,220,pop(t,a('D1.3','testa',-.4)),lambda:scr_nome(c,'SENZA TESTA',0,0,150,'#ffffff'))
OL=dict(cap='corti',capk='#d9b45a',vest='divisa',vk='#3a5f8a',cappello='kepi',ck='#3a5f8a',cf='#ef8f4a',w=96,naso='p',fase=.5)
@sc(a('D1.4',d=-.12))
def d1_4(c,t,e):
    b_,k,m=a('D1.4','belgi',-.7,2) if 0 else a('D1.4','arrivano',-.7),a('D1.4','poliziotti',-.3),a('D1.4','chi',-.15)
    if t<b_: c.save(); lento(c,e,.03); sfondo('pal',_palude,c,1.0); P_(c,560,1080,1.35,OL,t,b=parla(t,'D1.4')*.6,mani=((-150,-200),(210,-380)),gx=1); band(c,150,300,230,150,'nl',t); c.restore(); fumetto(c,'Lì è Belgio. Tocca ai belgi.',1250,330,740,520,t,a('D1.4','li',-.1),1e9,82,640)
    elif t<m:
        u=t-b_; c.save(); fiume(c,t)
        if t<k: barca(c,lerp(300,960,ease(u/1.4)),680,1.35,t,(0,3)); 
        else: 
            v=t-k; x=960+520*math.sin(v*1.25-.6); barca(c,x,690,1.2,t,tuple(range(min(4,1+int(v/.75)))),1)
        c.restore()
        if t<k and t>a('D1.4','barca',-.1): su(c,960,190,pop(t,a('D1.4','barca',-.1)),lambda:scr_nome(c,'IN BARCA',0,0,150,G))
    else:
        raggi(c,960,560,'#4a5a6a','#232c38',t,.06); u=t-m
        for j,(T_,r_) in enumerate((('LA BAGUETTE',-.10),('DE KLETSKRANT',.07),('LE PETIT POTIN',-.02))):
            q=out((u-j*.75)/.4)
            if q>0: giornale(c,lerp(2300,(620,1300,960)[j],q),580,1.12,T_,'Chi era?',r_,t=t,fig=lambda:None if 0 else None) if 0 else giornale(c,lerp(2300,(620,1300,960)[j],q),600,1.08,T_,'Chi era?',r_,t=t,fig=lambda k:(ell(k,0,-150,62,70),col(k,'#8a98a8'),k.fill(),rr(k,-120,-74,240,120,50),k.fill(),txt(k,'?',0,-112,110,'#ffffff',f=ID)))
# =========================================================== D2
@sc(a('D2.0',d=-.5))
def d2_0(c,t,e):
    f,g,k=a('D2.0','firmano',-.9),a('D2.0','primo',-.3),a('D2.0','circa',-.25)
    if t<g:
        c.save(); lento(c,e,.015); stanza(c,'#3f5f7a','#9a7550','#26405a',3); band(c,560,190,230,150,'be',t); band(c,1130,190,230,150,'nl',t); P_(c,640,960,1.05,dict(AG[1],vk='#7a3f52'),t,umore=1,gx=.5,mani=((-80,-250),(150,-250))); P_(c,1280,960,1.05,dict(AG[2],vk='#3a4a66',v2='#ffffff'),t,umore=1,gx=-.5,mani=((-150,-250),(80,-250))); rr(c,330,770,1260,80,14); forma(c,'#8a5a33',11,20); c.rectangle(400,850,60,300); fs(c,'#8a5a33',9); c.rectangle(1460,850,60,300); fs(c,'#8a5a33',9); c.save(); c.translate(960,800); c.scale(1,.42); carta(c,340,260,'#fff9ea',.03); c.restore(); c.restore()
        if t>f: timbro(c,'FIRMATO, 2016',960,700,120,t,f)
    elif t<k:
        q=ease((t-a('D2.0','cambia',-.4))/1.1); V,D=mosa(c,t,1,0,q); P=[(lerp(v[0],d[0],q),v[1]) for v,d in zip(V,D)]
        tratti(c,P,15,'#c8322e'); scr_nome(c,'BELGIO',330,560,110); scr_nome(c,'OLANDA',1590,560,110); su(c,960,190,pop(t,g),lambda:scr_nome(c,'1 GENNAIO 2018',0,0,130,'#ffffff'))
    else:
        col(c,'#5f9e4a'); c.paint(); u=t-k
        for j in range(15):
            q=back((u-j*.05)/.2) if u>j*.05 else 0
            if q: c.save(); c.translate(240+(j%5)*360,420+(j//5)*230); c.scale(q,q); c.rectangle(-150,-92,300,184); fs(c,'#7ec05c',8); c.rectangle(-136,-78,272,156); st(c,5,'#ffffff'); c.move_to(0,-78); c.line_to(0,78); st(c,5,'#ffffff'); ell(c,0,0,30,30); st(c,5,'#ffffff'); [ (c.rectangle(*z_),st(c,5,'#ffffff')) for z_ in((-136,-42,44,84),(92,-42,44,84))]; c.restore()
        scr_nome(c,'CIRCA 15 CAMPI DA CALCIO',960,190,112,G)
@sc(a('D2.1',d=-.12))
def d2_1(c,t,e):
    c.save(); lento(c,e,.03); sfondo('pal',_palude,c,1.0); x,y=960,1010; c.save(); c.translate(x,y); c.scale(1.5,1.5); [ (c.move_to(q*16,-10),c.line_to(q*18,-170),st(c,10,'#c98a2c')) for q in(-1,1)]; poly(c,[(-130,-190),(-60,-270,70,-260,90,-200),(60,-140,-60,-140,-130,-190)]); forma(c,'#aeb9c4',9,18); c.move_to(76,-215); c.curve_to(150,-280,40,-330,96,-400); st(c,40); c.move_to(76,-215); c.curve_to(150,-280,40,-330,96,-400); st(c,24,'#dfe6ec'); ell(c,100,-410,36,28); fs(c,'#dfe6ec',9); poly(c,[(128,-420),(220,-402),(128,-394)]); fs(c,'#e9a23a',8); ell(c,108,-416,7,7) ; col(c,INK); c.fill(); c.restore(); c.restore(); su(c,960,200,pop(t,a('D2.1','nessuno',-.5)),lambda:scr_nome(c,'ABITANTI: 0',0,0,140,'#ffffff'))
@sc(a('D2.2',d=-.12))
def d2_2(c,t,e):
    raggi(c,960,640,'#37a26c','#1f6f5a',t,.12); V=[a('D2.2','fiume',-.25),a('D2.2','morto',-.25),a('D2.2','trattato',-.25)]
    if t<V[0]:
        X,Y=V_EU(4.6,50.6); m=1-.12*ease((t-a('D2.2','sposta',-.1))/.4); c.save(); c.translate(960,600); c.scale(7.2*m,7.2*m); c.translate(-X,-Y); strada(c,V_EU,'Belgium'); c.set_line_width(2.4); col(c,'#ffffff'); c.stroke_preserve(); fs(c,G,1.1); [ (ell(c,X+d*9,Y-3,6.5,7),fs(c,'#ffffff',1),ell(c,X+d*9+1,Y-2,2.6,3),col(c,INK),c.fill()) for d in(-1,1)]; c.arc(X,Y+5,7,.3,PI-.3); st(c,1.2); c.restore()
    for j,v in enumerate(V):
        q=pop(t,v)
        if not q: continue
        c.save(); c.translate(400+j*560,620); c.scale(q,q); rr(c,-230,-260,460,470,40); fs(c,('#dfeef2','#3a4250','#5a3f30')[j],11)
        if j==0: [ (c.move_to(-60,-250),c.curve_to(120,-120,-200,20,40,200),st(c,w,k)) for w,k in((130,INK),(108,'#4f93ad'))]
        if j==1: ell(c,0,-90,70,80); fs(c,'#8a98a8',10); rr(c,-120,0,240,200,70); fs(c,'#8a98a8',10); txt(c,'?',0,-46,120,'#ffffff',f=ID)
        if j==2: carta(c,280,360,'#f3e2b8',-.05); testo(c,'TRATTATO',0,-100,50,INK,f='Fraunces',maxw=225); [ (c.move_to(-100,-50+i*34),c.line_to(100,-50+i*34),st(c,6,'#b9a67e')) for i in range(4)]; ell(c,60,120,34,34); fs(c,'#b3262e',7)
        c.restore()
        if j<2 and t>V[j+1]-.2: scr_nome(c,'+',680+j*560,660,130)
    if t<V[1]: su(c,960,200,pop(t,a('D2.2','bene',-.2)),lambda:scr_nome(c,'PER BENE',0,0,130,'#ffffff'))
@sc(a('D2.3',d=-.12))
def d2_3(c,t,e):
    n,q_=a('D2.3','non',-.15),a('D2.3','qualcuno',-.15); v=1 if t<n else 0; c.save(); metti_cam(c,cam([(0,960,570,1.05,0),(a('D2.3'),960,620,1.35,8)],t)); bosco(c,1000,v); albero(c,1240,1010,1.0,1); pietra(c,1035,995,1.05,t,gx=-.5,umore=0 if t<q_ else 1); 
    if v: neve(c,t); ell(c,1035,995-352,100,24); fs(c,'#ffffff',7)
    else: foglie(c,t)
    c.restore()
    if t<n: su(c,700,240,pop(t,a('D2.3','ancora',-.2)),lambda:scr_nome(c,'ANCORA LÌ',0,0,130,'#ffffff'))
    elif t<q_: su(c,700,330,pop(t,n)*(1+.04*math.sin(t*4)),lambda:scr_nome(c,'?',0,60,320,G))
    else: su(c,960,190,pop(t,q_),lambda:scr_nome(c,'SCRIVETELO NEI COMMENTI',0,0,104,G))
# =========================================================== D3
@sc(a('D3.0',d=-.5))
def d3_0(c,t,e):
    c.save(); metti_cam(c,cam([(0,1100,420,1.3,0),(a('D3.0',d=-.4),960,560,1.02,3.6)],t)); brughiera(c,t); f=a('D3.0','fantasma',-.4); (fantasma(c,1080,1010,.8,t,al=.7*dopo(t,f,1.2)) if t>f else None); c.restore(); vign(c,.55)
@sc(a('D3.1',d=-.12))
def d3_1(c,t,e):
    m=a('D3.1','muore',-.3); n=a('D3.1','notte',-.4)
    if t<m:
        st_=[a('D3.1','sposta',0),a('D3.1','volta',-.35),a('D3.1','allarga',-.1)]; x=700+sum(170*ease((t-q)/.5) for q in st_); mv=any(0<t-q<.5 for q in st_); c.save(); lento(c,e,.012); campo(c,t,x); pietra(c,x,970,1.1,t,viso=0,data=0,rot=.05*math.sin(t*20)*mv); spinge(c,x-245,975,.85,t,fermo=not mv,P=LEG,occ='s',umore=1); polvere(c,x-100,970,t) if mv else None; c.restore()
    elif t<n: 
        c.save(); lento(c,t-m,.03); brughiera(c,t); rr(c,820,560,280,420,120); forma(c,'#8a90a8',11,30); c.rectangle(945,640,30,170); col(c,'#4f5570'); c.fill(); c.rectangle(900,690,120,30); c.fill(); c.save(); c.translate(960,560); c.scale(.8,.8); c.translate(0,34); cappello(c,LEG,88,60); c.restore(); c.restore(); vign(c,.6)
    else: c.save(); metti_cam(c,cam([(0,960,540,1.05,0),(n,960,520,1.2,4)],t)); brughiera(c,t); u=t-n; fantasma(c,lerp(500,960,ease(u/3.5)),1020,1.05,t); c.restore(); vign(c,.55)
@sc(a('D3.2',d=-.2))
def d3_2(c,t,e):
    c.save(); lento(c,e,.04,960,560); brughiera(c,t); fantasma(c,960,1090,1.45,t,b=bocca(t,'D3.2'),occ='g'); c.restore(); vign(c,.5); fumetto(c,'Dove la metto?',420,330,760,560,t,a('D3.2',d=0),1e9,84,420)
PRE=dict(cap='calvo',capk='#e6e0d4',vest='cappotto',vk='#23263a',v2='#ffffff',occhiali=1,w=94,naso='g',gambe=140,fase=.4,sciarpa='#8a90a0')
def lanterna(c,x,y,t): alone(c,x,y,360,'#ffd97a',.55+.05*math.sin(t*9)); rr(c,x-34,y-50,68,96,10); fs(c,'#ffe9a0',9); c.arc(x,y-54,24,PI,0); st(c,8); ell(c,x,y+4,12,22); col(c,'#f08a2c'); c.fill()
@sc(a('D3.3',d=-.12))
def d3_3(c,t,e):
    c.save(); lento(c,e,.02); brughiera(c,t); c.rectangle(-60,430,560,600); forma(c,'#3a3a5a',11,30); poly(c,[(-120,440),(220,190),(560,440)]); fs(c,'#23243f',11); rr(c,150,620,200,410,14); fs(c,'#ffd97a',11); x=lerp(300,640,ease(e/1.6)); P_(c,x,1020,1.1,PRE,t,gx=1,mani=((-120,-190),(150,-330)),umore=0,occ='n'); lanterna(c,x+165,700,t); fantasma(c,1420,1010,1.0,t,occ='g'); c.restore(); vign(c,.45)
@sc(a('D3.4',d=-.15))
def d3_4(c,t,e): c.save(); lento(c,e,.04); brughiera(c,t); P_(c,680,1180,1.5,PRE,t,gx=1,b=parla(t,'D3.4'),mani=((-150,-190),(150,-330)),umore=0); lanterna(c,905,745,t); c.restore(); vign(c,.4); fumetto(c,'Rimettila dove l’hai trovata.',1330,350,860,560,t,a('D3.4',d=0),1e9,80,640)
@sc(a('D3.5',d=-.12))
def d3_5(c,t,e):
    p=a('D3.5','posa',-.15); q=ease((t-p)/.5); s_=ease((t-a('D3.5','quella',-.2))/2.2); c.save(); metti_cam(c,cam([(0,960,560,1.1,0),(p,960,620,1.2,4)],t)); brughiera(c,t)
    if q<=0: fantasma(c,960,1010,1.0,t)
    else: pietra(c,960,lerp(500,1010,q),.95,t,viso=0,data=0); (fantasma(c,1200,1010-240*s_,1.0,t,porta=0,umore=1,al=.86*(1-s_)) if s_<1 else None)
    c.restore(); vign(c,.45)
@sc(a('D3.6',d=-.12))
def d3_6(c,t,e):
    v,k=a('D3.6','vero',-.15),a('D3.6','contadino',-.25)
    if t<k: c.save(); lento(c,e,.02); bosco(c,960); foglie(c,t,10); q=ease((t-a('D3.6','pietra',0))/1.); tratti(c,[(620,830),(620,1180)],14); pietra(c,lerp(620,1180,q),985,1.2,t,umore=1,gx=.5); bosco_vicino(c,960); c.restore(); (timbro(c,'VERO',960,260,170,t,v,VER) if t>v else None)
    else: u=ease((t-a('D3.6','essere',-.1))/.5); c.save(); lento(c,t-k,.02); bosco(c,960); foglie(c,t,10); pietra(c,1330,985,1.15,t,gx=-1,umore=0); c.save(); c.translate(800,1010); cartone(c,0,0,1.2,t,giu=1-.92*u); c.restore(); bosco_vicino(c,960); c.restore(); (timbro(c,'TROPPO BELLO',960,260,130,t,a('D3.6','bello',-.15)) if t>a('D3.6','bello',-.15) else None)
@sc(a('D3.7',d=-.12))
def d3_7(c,t,e):
    r=a('D3.7','ricordatevi',-.15)
    if t<r: c.save(); lento(c,e,.03); bosco(c,960); pietra(c,960,1010,1.7,t,gx=math.sin(t),umore=0); 
    if t<r: 
        q=ease((t-a('D3.7','voi',-.1))/.5); x=lerp(1300,560,q) if 0 else 0
        for s_ in(-1,1): braccio(c,960+s_*760,1150,960+s_*lerp(520,215,q),780,'#46698f','#f1c29a',84,s_,60,ditini=True)
        c.restore(); (su(c,960,170,pop(t,a('D3.7','non',-.1)),lambda:scr_nome(c,'NON DA SOLI!',0,0,140,ROS)) if t>a('D3.7','non',-.1) else None)
    else: c.save(); lento(c,t-r,.05); villaggio(c,t); P_(c,960,1130,1.45,CAL,t,umore=2,mani=((-140,-200),(130,-480+20*math.sin(t*9))),ditini=False); c.restore(); su(c,960,140,pop(t,a('D3.7','calzolaio',-.3)),lambda:scr_nome(c,'10 FIORINI…',0,0,120,G))
@sc(a('D3.8',d=-.2))
def d3_8(c,t,e):
    f=z('D3.8',.45)
    if t<f: c.save(); lento(c,e,.03,960,480); bosco(c,960); foglie(c,t,8); pietra(c,960,1130,2.7,t,b=bocca(t,'D3.8'),occ='s' if t>a('D3.8','io') else 'n',umore=1 if t>a('D3.8','scappo',.4) else 0,gx=.3); c.restore(); return
    # schermata finale: a sinistra il posto per il video, a destra l'iscrizione
    u=t-f; q=back(u/.4); bosco(c,960); foglie(c,t,16); pietra(c,1120,1010,.95,t,gx=(-1 if int(t/2)%2 else 1),umore=1); c.save(); c.translate(500,470); c.scale(q,q); rr(c,-420,-250,840,500,28); fs(c,NOTTE,14,G); poly(c,[(-50,-70),(80,0),(-50,70)]); col(c,G,.9); c.fill(); c.restore(); scr_nome(c,'E ADESSO, UN ENIGMA',500,160,66,G)
    c.save(); c.translate(1510,450); c.scale(q,q); ell(c,0,0,190,190); fs(c,NOTTE,14,G); ell(c,0,0,160,160); st(c,6,'#ffffff'); c.restore(); scr_nome(c,'ISCRIVETEVI',1510,750,86,'#ffffff')
    if u>3: su(c,960 if 0 else 500,810,pop(t,f+3),lambda:scr_nome(c,'30 pagine di giochi, gratis',0,26,64,'#ffffff'))
