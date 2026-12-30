from pezzi import *
SC=[]
def sc(t0): 
    def d(f): SC.append((t0,f)); return f
    return d
def zoom(c,t,t0,t1,da=(960,540,1.),a_=(960,540,1.08)): metti_cam(c,cam([(-9,*da,0),(t0,*a_,max(.1,t1-t0))],t))
def lento(c,e,v=.012,cx=960,cy=540): q=1.02+v*e; c.translate(cx,cy); c.scale(q,q); c.translate(-cx,-cy)
AP=[dict(cap='riga',capk='#d9d4cc',vest='giacca',vk='#46698f',v2='#f3ead6',occhiali='stanghe',cappello='basco',ck='#7a3f52',naso='l',sciarpa='#e9a23a',fase=.3),
    dict(cap='lunghi',capk='#8a4b2a',vest='cappotto',vk='#c8553d',v2='#fff6df',ciglia=1,naso='p',w=82,fase=1.4,cappello='cloche',ck='#2f8f8a',cf='#f4c542'),
    dict(cap='calvo',capk='#5b4a3a',vest='maglia',vk='#5b8a4a',v2='#f4c542',barba='piena',barbak='#5b4a3a',w=112,naso='g',fase=2.3,cappello='coppola',ck='#6b5a3a')]
CAL=dict(cap='ricci',capk='#7a4a2a',vest='camicia',vk='#4f7f8f',v2='#ffffff',grembiule='#9a6236',w=98,naso='g',pk='#5a4636',scarpe='#2b1c14',viso=(90,94),fase=.8,calze='#ffffff')
GIU=[dict(cap=cp,capk=hk,vest='giacca',vk=k,v2=v,naso=n,w=w,fase=f,cappello='tricorno',ck='#5a4632',cf=G,pk='#8a6a48',calze='#ffffff',sciarpa=None,papillon='#ffffff') for k,v,cp,hk,n,w,f in(('#7a9a4a','#e2564a','caschetto','#8a5a34','l',90,.2),('#c8752e','#f4e3b8','corti','#5b3a26','g',108,1.1),('#3f7f8f','#f4c542','caschetto','#d2a24a','a',84,2.),('#a8452e','#dfe8d0','corti','#3a2a22','g',94,2.7),('#4a6fa8','#e98a4a','caschetto','#7a4a2a','l',98,.7))]
# =========================================================== A1
x_=lambda p:lerp(690,1000,p)
@sc(0)
def a1_0(c,t,e):
    p=ease(t/a('A1.0','pietra',.35)); x=x_(p); c.save(); metti_cam(c,cam([(0,960,620,1.16,0),(.01,960,600,1.05,3)],t)); campo(c,t,x)
    asta(c,170,800,470,'be',t,260,172); asta(c,1500,800,470,'fr',t,260,172)
    mv=t<a('A1.0','pietra',.4)
    if mv: polvere(c,x-120,962,t)
    pietra(c,x+math.sin(t*40)*3*mv,970,1.42,t,occ='g',b=.5 if mv else 0,umore=-1,gx=-.6 if mv else .4,rot=.05*math.sin(t*15)*mv,bl=False); spinge(c,x-352,975,.98,t,occ='n',umore=2,bl=False); c.restore()
@sc(a('A1.0','belgio',-.1))
def a1_0b(c,t,e):
    sfondo('eu',lambda k:mappa(k,V_EU,NA),c); q=1+1.15*back((t-a('A1.0','diventa',-.1))/.6)*(t>a('A1.0','diventa',-.1)); X,Y=V_EU(4.6,50.6)
    c.save(); metti_cam(c,cam([(0,960,540,1.35,0),(SC[1][0],960,520,1.75,2)],t)); c.save(); c.translate(X,Y); c.scale(q*1.5,q*1.5); c.translate(-X,-Y); strada(c,V_EU,'Belgium'); c.set_line_width(12); col(c,'#ffffff'); c.stroke_preserve(); fs(c,G,5); 
    for d in(-1,1): ell(c,X+d*9,Y-3,6.5,7); fs(c,'#ffffff',2); ell(c,X+d*9+1,Y-2,2.6,3); col(c,INK); c.fill()
    c.arc(X,Y+5,7,.3,PI-.3); st(c,2.4); c.restore(); c.restore()
    if t>a('A1.0','grande',-.15): su(c,960,960,pop(t,a('A1.0','grande',-.15)),lambda:scr_nome(c,'PIÙ GRANDE',0,0,150,G))
@sc(a('A1.1',d=-.12))
def a1_1(c,t,e):
    raggi(c,960,700,'#30274f','#14102a',t,.05); alone(c,960,620,700,'#fff0b0',.5); c.save(); lento(c,e,.05); contadino(c,960,1180,1.45,t,mani=((-230,-420),(230,-420)),ditini=True,occ='g',umore=-1,bl=False); c.restore()
    su(c,960,190,back(e/.25),lambda:scr_nome(c,'È STATO DAVVERO LUI?',0,0,130,G))
TV=[('NEWS',lambda c,t:(c.translate(0,0),trattore(c,-20,130,.42,t))),('TELE',lambda c,t:pietra(c,0,130,.72,t,occ='g')),('ニュース',lambda c,t:contadino(c,0,240,.55,t,umore=1))]
@sc(a('A1.2',d=-.1))
def a1_2(c,t,e):
    c.save(); lento(c,e,.03); sfondo('mare',lambda k:(raggi(k,960,540,'#2f6f8f','#1c3f5f',0,.06)),c)
    X=[(-1,430,440),(0,960,430),(1,1490,440)]
    for i,x,y in X:
        q=back((e-.12*(i+1))/.3); c.save(); c.translate(x,y); c.scale(max(.01,q),max(.01,q)); c.rotate(i*.05); rr(c,-240,-190,480,380,30); fs(c,'#2b2f3c',10); rr(c,-212,-162,424,300,18); fs(c,['#f2b632','#8ccbe0','#e98a6a'][i+1],6); rr(c,-212,-162,424,300,18); c.clip(); TV[i+1][1](c,t); c.restore()
        c.save(); c.translate(x,y+180); c.scale(max(.01,q),max(.01,q)); rr(c,-120,-30,240,60,12); fs(c,'#c8322e',6); testo(c,TV[i+1][0],0,16,42,'#ffffff',f=ID if i<1 else 'Noto Sans CJK JP'); c.restore()
    for q in range(3): giornale(c,[330,960,1590][q],lerp(1500,900+20*(q%2),out((e-.35-q*.12)/.4)),.52,['THE DAILY SPOON','LA BAGUETTE','EL CHISME'][q],['Farmer moves a border','Un tracteur, une borne','Un campesino mueve la frontera'][q],(-.12,.04,.1)[q],t=t)
    c.restore()
    su(c,960,150,pop(t,a('A1.2','giro',-.1)),lambda:scr_nome(c,'IN TUTTO IL MONDO',0,0,96,'#ffffff'))
@sc(a('A1.2','raccontata',-.75))
def a1_2b(c,t,e):
    raggi(c,960,560,'#f2b632','#e2782c',t,.18); q=back(e/.35); c.save(); c.translate(960,560); c.scale(q,q); c.rotate(.03*math.sin(t*2)); rr(c,-250,-450,500,900,60); fs(c,'#1d1a2b',12); rr(c,-222,-420,444,840,40); c.save(); c.clip(); c.scale(.78,.78); xx=930+110*min(1,e/1.6); c.translate(-960,-640); campo(c,t,xx); spinge(c,xx-265,1000,.8,t,occ='n',umore=2); pietra(c,xx,1000,1.1,t,occ='g',b=.5,umore=-1); polvere(c,xx-90,1000,t); c.restore(); rr(c,-222,-420,444,840,40); st(c,8); c.restore()
    scr_nome(c,'ANCHE NOI!',355,480,88,'#ffffff'); su(c,1570,480,pop(t,a('A1.2','mezzo',-.1)),lambda:scr_nome(c,'30 SECONDI',0,0,84,'#ffffff'))
@sc(a('A1.3',d=-.12))
def a1_3(c,t,e):
    g=a('A1.3','contadino',.1); q=ease((t-g)/.45); c.save(); metti_cam(c,cam([(0,960,560,1.1,0),(SC[5][0],930,560,1.02,3)],t)); bosco(c,960+40*e); foglie(c,t); pietra(c,1350,985,1.15,t,gx=-1,occ='g' if q>.1 else 'n',umore=0); 
    c.save(); c.translate(820,1010); c.scale(1,1-.9*q); cartone(c,0,0,1.2,t,rot=.02*math.sin(t*3)*(1-q)); c.restore()
    if 0<t-g-.4<.9:
        for n in range(8): u=(t-g-.4)/.9; ell(c,820+(n-3.5)*110*(1+u),1000-60*u,40*(1-u)+6,24*(1-u)+4); col(c,'#f6e4bd',.9*(1-u)); c.fill()
    bosco_vicino(c,960+40*e); c.restore()
    if t>g+.3: su(c,900,260,pop(t,g+.3),lambda:scr_nome(c,'NON È STATO LUI?',0,0,120,'#ffffff'))
@sc(a('A1.4',d=-.12))
def a1_4(c,t,e):
    if e>1.5:
        raggi(c,960,700,'#5a3f7a','#2a1a44',t,.10)
        for j,x in enumerate((380,960,1540)):
            q=back((e-1.5-j*.14)/.25); c.save(); c.translate(x,1110); c.scale(max(.01,q)*1.15,max(.01,q)*1.15); ell(c,0,-520,140,160); col(c,INK); c.fill(); rr(c,-190,-390,380,420,120); c.fill(); (rr(c,-230,-630,460,50,25),c.fill(),rr(c,-105,-740,210,130,50),c.fill()) if j==1 else None; txt(c,'?',0,-440+10*math.sin(t*5+j),250,G,f=ID); c.restore()
        return
    c.save(); metti_cam(c,cam([(0,960,540,1.25,0),(SC[6][0],1000,560,1.5,3)],t)); sfondo('bx',lambda k:mappa(k,V_BX,NA),c); x=20*math.sin(t*2)
    c.restore(); 
    for T,x,y in(('BELGIO',1010,330),('FRANCIA',560,900)): scr_nome(c,T,x,y,96)
    su(c,900,660,back(e/.3)*(1+.05*math.sin(t*5)),lambda:(ell(c,0,0,150,150),fs(c,'#c8322e',12),scr_nome(c,'?',0,78,220)))
@sc(a('A1.4','rimettere',-.5))
def a1_4b(c,t,e):
    c.save(); lento(c,e,.03,960,700); bosco(c,1010); pietra(c,960,960,1.6,t,umore=-1,gx=math.sin(t*1.5)); bosco_vicino(c,1010); c.restore()
    for y,r in((470,-.06),(835,.05)):
        q=out((e-.1-(y>600)*.25)/.35); c.save(); c.translate(960,y); c.rotate(r); c.rectangle(-1100,-42,2200*q,84); fs(c,G,8); c.rectangle(-1100,-42,2200*q,84); c.clip()
        for j in range(-12,13): poly(c,[(j*120,-50),(j*120+50,-50),(j*120+10,50),(j*120-40,50)]); col(c,INK); c.fill()
        c.restore()
    timbro(c,'NON TOCCARE',960,230,120,t,a('A1.4','nemmeno',-.1))
@sc(a('A1.5',d=-.15))
def a1_5(c,t,e):
    c.save(); lento(c,e,.03,960,480); bosco(c,900); foglie(c,t,8); pietra(c,960,1130,2.7,t,b=bocca(t,'A1.5'),gx=.7*math.sin(t*1.2),occ='s' if t>a('A1.5','ma') else 'n',umore=0); c.restore()
@sc(a('A1.6',d=-.12))
def a1_6(c,t,e):
    ca,ba,fa=a('A1.6','calzolaio',-.5),a('A1.6','fiume',-.4),a('A1.6','davanti',-.1)
    if t<ca: bosco(c,960+80*e); pietra(c,960+60*e,960,1.35,t,gx=1,umore=1,rot=.04*math.sin(t*9)); bosco_vicino(c,960+80*e); return
    if t<ba: 
        c.save(); lento(c,t-ca,.04); villaggio(c,t); P_(c,960,1080,1.3,CAL,t,mani=((-190,-330),(190,-330)),ditini=True,umore=-1,occ='g'); c.restore()
        if t>a('A1.6','punito',-.1): timbro(c,'PUNITO',960,190,130,t,a('A1.6','punito',-.1))
    elif t<fa: c.save(); lento(c,t-ba,.04); fiume(c,t); barca(c,lerp(700,1150,(t-ba)/3),700,1.25,t); c.restore()
    else: c.save(); lento(c,t-fa,.06,960,500); brughiera(c,t); fantasma(c,980,1010,1.3,t,occ='g'); c.restore(); vign(c,.6)
# ------------------------------------------------- fondali comuni
def _vill(k):
    grad(k,0,-135,0,800,[(0,'#9fd0dc'),(1,'#f6e6bf')]); k.paint(); r=random.Random(5)
    for i,x in enumerate((-120,230,640,1090,1500,1900)):
        w,h=330+20*(i%3),430+60*(i%2); y=800; k.rectangle(x-w/2,y-h,w,h); forma(k,('#f6ead0','#efdcb8','#f8f0dc')[i%3],9,30,.14)
        for j in range(4): k.move_to(x-w/2+j*w/3,y-h); k.line_to(x-w/2+j*w/3,y); st(k,17,'#6b4228')
        for j in range(3): k.move_to(x-w/2,y-h+j*h/3+8); k.line_to(x+w/2,y-h+j*h/3+8); st(k,17,'#6b4228')
        for j in range(3): k.move_to(x-w/2+j*w/3,y-h*.66+8); k.line_to(x-w/2+(j+1)*w/3,y-h+8); st(k,12,'#6b4228')
        poly(k,[(x-w/2-40,y-h+6),(x,y-h-210),(x+w/2+40,y-h+6)]); forma(k,('#b4573f','#9f4a3a','#c0674a')[i%3],10,40,.16)
        rr(k,x-38,y-h*.6,76,90,8); fs(k,'#ffe7a0' if i%2 else '#7fa7b8',9); k.move_to(x,y-h*.6); k.line_to(x,y-h*.6+90); st(k,6)
    k.rectangle(-300,796,2700,600); fs(k,'#c9b38a',9)
    for i in range(70): ell(k,r.uniform(-240,2200),r.uniform(830,1200),r.uniform(20,44),r.uniform(8,14)); col(k,'#b09a70'); k.fill()
def villaggio(c,t): sfondo('vill',_vill,c,1.0)
def fiume(c,t,neb=0):
    grad(c,0,-135,0,520,[(0,'#a9cfd8'),(1,'#eef0dc')]); c.paint()
    for y,k in((470,'#8fb27a'),(505,'#6f9a62')):
        c.move_to(-200,700); c.line_to(-200,y)
        for i in range(12): c.curve_to(-200+i*200+50,y-70-20*(i%3),-200+i*200+140,y-70-20*(i%3),-200+(i+1)*200,y)
        c.line_to(2200,700); c.close_path(); fs(c,k,6)
    c.rectangle(-300,540,2600,800); fs(c,'#4f93ad',8); onde(c,t,-200,600,2100,1200)
AG=[dict(cap='corti',capk='#3a2a22',vest='divisa',vk='#2c4270',cappello='kepi',ck='#2c4270',baffi='folti',w=92,fase=.4),dict(cap='chignon',capk='#5a3326',vest='cappotto',vk='#4a4360',v2='#ffffff',ciglia=1,occhiali='stanghe',w=80,fase=1.5),dict(cap='riga',capk='#cfcac0',vest='cappotto',vk='#f1f1ec',v2='#8fb6c4',cravatta='#c8322e',occhiali=1,w=88,fase=2.4),dict(cap='riga',capk='#7a4a2a',vest='divisa',vk='#2c4270',cappello='kepi',ck='#2c4270',w=88,fase=3.)]
def barca(c,x,y,s,t,chi=(0,1,2),remi=1):
    c.save(); c.translate(x,y+math.sin(t*2)*8); c.rotate(.025*math.sin(t*1.7)); c.scale(s,s)
    for j,n in enumerate(chi):
        c.save(); c.translate(-250+j*(500/max(1,len(chi)-1)) if len(chi)>1 else 0,150); c.scale(.72,.72); pers(c,AG[n],t,gx=.7,mani=((60,-260),(120,-250)) if n==0 and remi else None); c.restore()
    if remi: u=math.sin(t*3); c.move_to(-190,-20); c.line_to(-330+60*u,170); st(c,20); c.move_to(-190,-20); c.line_to(-330+60*u,170); st(c,10,'#d9b27a'); ell(c,-338+62*u,186,20,38,.3); fs(c,'#d9b27a',7)
    poly(c,[(-430,-10),(-400,130,-330,150,-280,150),(260,150),(340,150,400,120,450,-30),(300,10,-300,20,-430,-10)]); forma(c,'#a8583a',11,30,.18); c.move_to(-412,40); c.curve_to(-200,72,220,70,424,26); st(c,16,'#f4e3c0'); c.restore()
    c.save(); c.translate(x,y+150*s+4); ell(c,0,0,470*s,20*s); col(c,'#dff0f2',.75); c.fill(); c.restore()
def _brug(k):
    grad(k,0,-135,0,900,[(0,'#131a3a'),(.7,'#33406e'),(1,'#5a6690')]); k.paint(); r=random.Random(9)
    for i in range(70): ell(k,r.uniform(-240,2200),r.uniform(-120,560),*(2*[r.uniform(1.5,4)])); col(k,'#ffffff',.8); k.fill()
    ell(k,1500,210,100,100); col(k,'#fbf1c6'); k.fill(); alone(k,1500,210,520,'#fbf1c6',.4)
    for y,kk in((720,'#27325c'),(800,'#1d2649'),(880,'#141b38')):
        k.move_to(-300,1400); k.line_to(-300,y)
        for i in range(9): k.curve_to(-300+i*300+90,y-60*((i+int(y))%2),-300+i*300+200,y+30,-300+(i+1)*300,y)
        k.line_to(2400,1400); k.close_path(); col(k,kk); k.fill()
def brughiera(c,t):
    sfondo('brug',_brug,c,1.0)
    for j in range(4): u=(t*.02+j*.27)%1; ell(c,-500+u*2900,820+j*46,520,34); col(c,'#c9d3f0',.10); c.fill()
LEG=dict(cap='caschetto',capk='#c9b48a',vest='maglia',vk='#39506f',v2='#39506f',cappello='coppola',ck='#2b2f3c',sciarpa='#b3262e',barba='pizzo',barbak='#c9b48a',w=88,pk='#6b5a44',scarpe='#d9b27a',naso='l',gambe=160,busto=225,viso=(80,98))   # il contadino della leggenda: un altro uomo
FAN=dict(LEG,vk='#9fb6dc',v2='#d8e4f7',pk='#7f97c4',pelle='#c9d8ef',ck='#aebfe0',cf='#7f97c4',capk='#8ea4cf',barbak='#8ea4cf',sciarpa='#6f86b4',scarpe='#6f86b4',guance=0)
def fantasma(c,x,y,s,t,b=0,occ='n',al=.86,porta=1,umore=-1,cont=1):
    c.push_group(); c.save(); c.translate(x,y+10*math.sin(t*1.8)); c.scale(s,s); alone(c,0,-300,520,'#bcd2ff',.55); c.rotate(.14 if porta else 0)
    if porta: 
        pietra(c,215,-425,1.12,t,viso=0,data=0,rot=-PI/2+.06); pers(c,FAN,t,mani=((-172,-440),(172,-440)),b=b,occ=occ,umore=umore)
    else: pers(c,FAN,t,b=b,occ=occ,umore=umore,mani=None)
    c.restore(); c.pop_group_to_source(); c.paint_with_alpha(al)
# =========================================================== A2
@sc(a('A2.0',d=-.5))
def a2_0(c,t,e):
    X,Y=V_EU(4.18,50.27); c.save(); metti_cam(c,cam([(0,960,540,1.,0),(a('A2.0',d=-.3),X,Y,3.0,2.6)],t)); sfondo('eu',lambda k:mappa(k,V_EU,NA),c); spillo(c,X,Y,.30*pop(t,a('A2.0','bosco',-.3)),t); c.restore()
    if t<a('A2.0','un',-.1): su(c,960,240,pop(t,a('A2.0',d=.1)),lambda:scr_nome(c,'PRIMAVERA 2021',0,0,130,G))
    else: scr_nome(c,'BELGIO',1230,430,90); scr_nome(c,'FRANCIA',760,860,90)
@sc(a('A2.1',d=-.12))
def a2_1(c,t,e):
    cx=880+70*e; bosco(c,cx); foglie(c,t,8)
    for j,x in enumerate((1330,980,630)): h=abs(math.sin(t*5+j))*14; P_(c,x-60+18*e,1010-h,.98,AP[j],t,gx=.8*math.sin(t*1.3+j),gy=.4,mani=((-60,-250),(110,-300)) if j==1 else None)
    bosco_vicino(c,cx)
@sc(a('A2.1','hanno',-.55))
def a2_1b(c,t,e):
    raggi(c,960,600,'#8fc05c','#4f8a5e',t,.14); n=a('A2.1','duecento',-.1)
    for j,x in enumerate((420,960,1500)):
        pietra(c,x,900,1.25,t+j,umore=1,gx=.4*(1-j),b=.3 if t>n else 0); q=pop(t,n+j*.12)
        if q: c.save(); c.translate(x,900-338*1.25+6); c.scale(q,q); poly(c,[(-62,0),(0,-150),(62,0)]); fs(c,('#e2464f','#f4c542','#3b6db3')[j],9); ell(c,0,-152,18,18); fs(c,'#ffffff',7); c.restore()
    su(c,960,200,pop(t,n),lambda:scr_nome(c,'200 ANNI',0,0,170,G)); 
    r=random.Random(3)
    if t>n:
        for i in range(40): u=(t-n)*(.35+.3*r.random()); xx=r.uniform(0,1920); c.save(); c.translate(xx,-60+u*1100); c.rotate(t*3+i); c.rectangle(-9,-14,18,28); col(c,('#e2464f','#ffffff','#f4c542','#3b6db3')[i%4]); c.fill(); c.restore()
@sc(a('A2.1','vogliono',-.3))
def a2_1c(c,t,e):
    c.save(); lento(c,e,.03); mappa_carta(c,t,e); c.restore()
def linea(u): return 300+u*1320,560+130*math.sin(u*7)+50*math.sin(u*17)
def mappa_carta(c,t,e,fuori=0):
    grad(c,0,0,0,1080,[(0,'#6b4a34'),(1,'#4a3224')]); c.paint(); c.save(); c.translate(960,540); carta(c,1640,900,'#f3e6c4',-.015); c.restore()
    P=[linea(i/60) for i in range(61)]
    for q,k in((-1,'#f0d58a'),(1,'#c9d8ee')): poly(c,P+([(1620,130),(300,130)] if q<0 else [(1620,950),(300,950)])); col(c,k); c.fill()
    tratti(c,P,12,'#c8322e'); txt(c,'BELGIO',960,300,90,'#a8843a',f='Fraunces'); txt(c,'FRANCIA',960,860,90,'#6a84b0',f='Fraunces')
    for j in range(8):
        u=.05+j*.128; x,y=linea(u); q=back((e-.1-j*.16)/.2) if e>.1+j*.16 else 0
        if q: c.save(); c.translate(x,y); c.scale(q*.34,q*.34); pietra(c,0,60,1,t,viso=0,data=0,muschio=0); c.restore(); c.save(); c.translate(x+40,y-60+(3000 if j==5 else 0)); c.scale(q,q); poly(c,[(-18,0),(-4,16),(24,-20)],0); st(c,17); poly(c,[(-18,0),(-4,16),(24,-20)],0); st(c,9,VER); c.restore()
@sc(a('A2.2',d=-.12))
def a2_2(c,t,e):
    m,p,r=a('A2.2','guarda',-.1),a('A2.2','guarda',-.1,2),a('A2.2','riguarda',-.1)
    if t<m or t>=r or t<p and t>=m+.75 and 0:
        c.save(); (metti_cam(c,(960,560,1.05)) if t<m else metti_cam(c,cam([(0,930,470,1.75,0),(r,930,460,1.95,2)],t))); bosco(c,1040); P_(c,900,1030,1.12,AP[0],t,mani=((-90,-330),(120,-330)),gy=.9 if t<m or t<r+.7 else 0,gx=0 if t<r+.7 else .9,occ='n' if t<r+.7 else 'g'); 
        c.save(); c.translate(918,655); c.rotate(-.05); carta(c,330,210,'#f3e6c4'); tratti(c,[(-140,30),(-40,-20),(60,40),(140,-10)],7,'#c8322e'); c.restore(); pietra(c,1390,985,1.0,t,gx=-1); bosco_vicino(c,1040); c.restore()
    elif t<p: c.save(); lento(c,t-m,.05); mappa_carta(c,t,9); c.restore(); x,y=linea(.05+5*.128); cerchio(c,x,y,90,t,m+.1)
    else: c.save(); lento(c,t-p,.05,960,500); bosco(c,1100); pietra(c,960,1080,2.2,t,gx=math.sin(t*3),umore=0,occ='g'); c.restore()
@sc(a('A2.3',d=-.12))
def a2_3(c,t,e):
    d=a('A2.3','due',-.1); q=ease((t-d)/1.1); f=a('A2.3','dentro',-.1); c.save(); metti_cam(c,cam([(0,960,580,1.08,0),(SC[-1][0] if 0 else d,960,600,1.14,4)],t)); bosco(c,960); X0,X1=560,1230
    tratti(c,[(X0,830),(X0,1180)],16); c.save(); c.translate(X0,985); 
    poly(c,[(-120,0),(-122,-240),(-122,-370,122,-370,122,-240),(120,0)]); col(c,'#ffffff',.22); c.fill_preserve(); c.set_dash([24,18]); st(c,8,'#ffffff'); c.set_dash([]); c.restore()
    pietra(c,X1,985,1.12,t,gx=-.8,umore=-1 if t>f else 0,occ='g' if t>d else 'n')
    if q>0:
        x=lerp(X0,X1-130,q); c.move_to(X0,1020); c.line_to(x,1020); st(c,52); c.move_to(X0,1020); c.line_to(x,1020); st(c,38,G)
        for n in range(int((x-X0)/27)): c.move_to(X0+n*27,1004); c.line_to(X0+n*27,1004+(26 if n%5==0 else 14)); st(c,4)
    bosco_vicino(c,960); c.restore()
    su(c,960,260,pop(t,d+.3),lambda:scr_nome(c,'2,29 METRI',0,0,170,G))
    if t>f: c.save(); c.translate(1500,560); z_=pop(t,f); c.scale(z_,z_); band(c,-130,-90,260,172,'fr',t); c.restore()
@sc(a('A2.4',d=-.12))
def a2_4(c,t,e):
    m=a('A2.4','sposti',-.1); q=back((t-m)/.4) if t>m else 0; grad(c,0,0,0,1080,[(0,'#c98f5a'),(1,'#a86f42')]); c.paint()
    for j in range(9): c.move_to(-50,60+j*130); c.curve_to(500,40+j*130+20*(j%2),1300,80+j*130,1970,50+j*130); st(c,5,'#8f5a34')
    X=[(140,540),(550,470),(960,560),(1370,480),(1780,560)]; P=list(X); P[2]=(960,560+190*q)
    if t>m-.1: 
        c.save(); c.set_dash([18,24]); c.move_to(*X[1]); c.line_to(*X[2]); c.line_to(*X[3]); st(c,8,'#ffffff'); c.set_dash([]); c.restore(); poly(c,[P[1],X[2],P[3],P[2]]); col(c,'#f7e08a',.55*min(1,q)); c.fill()
    if t<m: P=[(x,y+7*math.sin(t*9+i*1.7)*(0<i<4)) for i,(x,y) in enumerate(P)]
    nn=[pop(t,SC[-1][0]*0+a('A2.4','confine',-.2)+i*.22) for i in range(5)]; L_=a('A2.4','elastico',-.25); ql=ease((t-L_)/.7)
    if ql>0:
        c.save(); c.rectangle(0,0,140+1640*ql,1080); c.clip()
        for w,k in((34,INK),(20,'#e2464f')): poly(c,P,0); st(c,w,k)
        c.restore()
    for i,(x,y) in enumerate(P):
        if nn[i]: su(c,x,y,nn[i],lambda:(ell(c,8,18,34,18),col(c,INK,.25),c.fill(),ell(c,0,0,38,38),fs(c,'#cfd4da',9),ell(c,-10,-10,10,10),col(c,'#ffffff'),c.fill()))
    if t>m: c.save(); c.translate(960,560+190*q+60); c.scale(.9,.9); braccio(c,220,330,30,20,'#46698f','#f1c29a',70,1,30); c.restore()
    if t<m: scr_nome(c,'UN CONFINE',960,250,120,'#ffffff')
    else: su(c,960,250,pop(t,a('A2.4','centinaia',-.1)),lambda:scr_nome(c,'PER CENTINAIA DI METRI',0,0,100,G))
@sc(a('A2.5',d=-.12))
def a2_5(c,t,e):
    m=a('A2.5','mille',-.15); n=a('A2.5','quattro',-.25); c.save(); lento(c,e,.012); col(c,'#8fc05c'); c.paint(); r=random.Random(1)
    for i in range(160): x,y=r.uniform(-60,1980),r.uniform(-60,1140); c.move_to(x,y); c.line_to(x+6,y-20); st(c,5,'#7aac4a')
    if t<n: 
        q=ease((t-m+.8)/.8); poly(c,[(-200,440),(260,440),(960,440+430*q),(1660,440),(2200,440),(2200,-300),(-200,-300)]); fs(c,'#f0c95a',0); poly(c,[(260,440),(960,440+430*q),(1660,440)]); fs(c,'#ffe27a',0); c.set_dash([22,26]); c.move_to(260,440); c.line_to(1660,440); st(c,8,'#a8843a'); c.set_dash([]); tratti(c,[(-200,440),(260,440),(960,440+430*q),(1660,440),(2200,440)],16); txt(c,'BELGIO',300,370,72,'#a8843a',f='Fraunces'); txt(c,'FRANCIA',300,900,72,'#4f7a34',f='Fraunces')
    else:
        for j in range(4):
            q=back((t-n-j*.16)/.25) if t>n+j*.16 else 0; k=1 if j<3 else .83
            if q: c.save(); c.translate(330+j*420,580); c.scale(q,q); c.rectangle(-180,-330,360,660*k); fs(c,'#c8653a',9); 
            else: continue
            for z in((-150,-290,300,580*k),(-112,-290,224,580*k)): c.rectangle(*z); st(c,6,'#ffffff')
            for y in(-150,150*k): c.move_to(-112,y); c.line_to(112,y); st(c,6,'#ffffff')
            c.move_to(-190,-10); c.line_to(190,-10); st(c,13); c.move_to(-190,-10); c.line_to(190,-10); st(c,5,'#e8e8e8'); ell(c,60*math.sin(t*3+j),-10-200*math.cos(t*2+j)*.8,13,13); fs(c,'#e6f05a',5); c.restore()
    c.restore()
    if t<n: su(c,960,190,pop(t,m),lambda:scr_nome(c,'1.000 METRI QUADRATI',0,0,120,'#ffffff')); band(c,860,520,200,132,'be',t) if t>m else None
    else: scr_nome(c,'QUASI 4 CAMPI DA TENNIS',960,170,104,'#ffffff')
@sc(a('A2.6',d=-.12))
def a2_6(c,t,e):
    n=int(e/.85)%3; v=(3,1,2)[n]; c.save(); lento(c,e,.02,960,650); bosco(c,1010,v); pietra(c,960,985,1.3,t,occ='f' if v==2 else 'n',gx=math.sin(t),umore=0)
    if v==1: neve(c,t); ell(c,960,985-438,120,30); fs(c,'#ffffff',7)
    elif v==3: foglie(c,t,20,AUT)
    bosco_vicino(c,1010,v); c.restore(); su(c,960,230,pop(t,a('A2.6','nessuno',-.1,2)),lambda:scr_nome(c,'NESSUNO SE N’ERA ACCORTO',0,0,96,'#ffffff'))
# =========================================================== A3
@sc(a('A3.0',d=-.5))
def a3_0(c,t,e):
    k,d=a('A3.0','centocinquanta',-.3),a('A3.0','data',-.4)
    if t<d:
        raggi(c,960,560,'#e98a4a','#b4573f',t,.12); q=min(1,back((t-k)/.4)) if t>k else 0; y=880+16*q; rr(c,560,y,800,60,16); fs(c,'#d9dce6',10); pietra(c,960,y,1.55,t,gx=.3,umore=0,rot=0); poly(c,[(640,y+60),(1280,y+60),(1340,1100),(580,1100)]); fs(c,'#8a90a0',10); ell(c,960,1010,66,66); fs(c,'#ffffff',9); an=-PI/2+1.9*q+.04*math.sin(t*9); c.move_to(960,1010); c.line_to(960+46*math.cos(an),1010+46*math.sin(an)); st(c,8,'#c8322e')
        su(c,1510,520,pop(t,k),lambda:(scr_nome(c,'PIÙ DI',0,-70,70),scr_nome(c,'150 KG',0,60,130,G)))
    else: c.save(); metti_cam(c,cam([(0,960,900,1.4,0),(d,960,900,1.85,2.2)],t)); bosco(c,960); pietra(c,960,1040,2.6,t,gy=1); c.restore()
@sc(a('A3.1',d=-.15))
def a3_1(c,t,e): c.save(); lento(c,e,.03,960,480); bosco(c,1060); foglie(c,t,8); pietra(c,960,1130,2.7,t,b=bocca(t,'A3.1'),occ='s',umore=1 if e>1.2 else 0,gx=.5); c.restore()
@sc(a('A3.2',d=-.12))
def a3_2(c,t,e):
    f,b_,n=a('A3.2','effe',-.15),a('A3.2','bi',-.15),a('A3.2','enne',-.15); lt=a('A3.2','lettere',-.5)
    if t<lt:
        c.save(); metti_cam(c,cam([(0,700,560,1.1,0),(a('A3.2'),1220,560,1.1,3.2)],t)); bosco(c,960); tratti(c,[(-100,1030),(500,960),(1100,1010),(1700,950),(2100,1000)],14); [pietra(c,x,y,.95,t,viso=0,data=1,rot=r_) for x,y,r_ in((330,1000,-.03),(830,1005,.02),(1330,1000,-.02),(1830,985,.03))]; c.restore(); return
    raggi(c,960,560,'#4f8a8f','#24505f',t,.10)
    for x,k,T in((540,'fr','VERSO LA FRANCIA'),(1380,'be','DALL’ALTRA PARTE')):
        L='F' if x<900 and t>f else ('B' if b_<t<n-.35 else 'N' if t>n else None) if x>900 else None
        pietra(c,x,860,1.75,t,viso=0,data=0,lett=None)
        if L: c.save(); c.translate(x,640); z_=pop(t,f if x<900 else b_ if L=='B' else n); c.scale(z_,z_); [txt(c,L,d,80+d,300,q,f=ID) for d,q in((6,'#e0dccf'),(0,'#4f4a40' if L!='N' else '#c8322e'))]; c.restore()
        if t>(a('A3.2','verso',-.1) if x<900 else a('A3.2','altra',-.2)): testo(c,T,x,980,62,'#ffffff',f=ID)
    if b_+.35<t<n-.35 and t>a('A3.2','invece',-.3): 
        for w,k in((44,INK),(26,ROS)): c.move_to(1240,470); c.line_to(1520,760); c.move_to(1520,470); c.line_to(1240,760); st(c,w,k)
    if t>n: su(c,1700,420,pop(t,n+.1),lambda:scr_nome(c,'N?',0,0,170,G))
@sc(a('A3.3',d=-.12))
def a3_3(c,t,e):
    b_,p=a('A3.3','belgio',-.25),a('A3.3','pietra',-.35)
    if t<p:
        c.save(); metti_cam(c,cam([(0,960,540,1.02,0),(SC[-3][0] if 0 else b_-3,1000,560,1.16,4)],t)); sfondo('bv19',lambda k:mappa(k,V_BV,{'Netherlands':'#ef8f4a','Belgium':'#ef8f4a','Luxembourg':'#ef8f4a','France':'#7f9fd6'}),c)
        if t>b_: strada(c,V_BV,'Belgium'); c.set_dash([18,20]); st(c,9,'#ffffff'); c.set_dash([])
        X,Y=V_BV(4.18,50.27); pietra(c,X,Y+10,.30,t); c.restore(); scr_nome(c,'PAESI BASSI',1010,300,96); scr_nome(c,'1819',300,190,130,G)
        if t>b_: su(c,900,900,pop(t,b_),lambda:scr_nome(c,'IL BELGIO NON C’È ANCORA',0,0,92,'#ffffff'))
    else:
        raggi(c,960,560,'#f2b632','#e2782c',t,.16); u=t-p; pietra(c,560,930,1.7,t,gx=.9,gy=.5,umore=1); su(c,560,1030,pop(t,p),lambda:scr_nome(c,'1819',0,0,100,'#ffffff'))
        q=pop(t,p+.7); c.save(); c.translate(1340,930); c.scale(q or .01,q or .01); poly(c,[(-250,-150),(-210,0,210,0,250,-150)]); forma(c,'#a8683a',11,30); c.arc(0,-60,190,.35,PI-.35); st(c,18,'#6b3f22'); ell(c,0,-190,96,90); fs(c,'#f1c29a',9); 
        for d in(-1,1): c.arc(d*36,-196,14,PI*.12,PI*.88); st(c,7)
        ell(c,0,-152,16,14); fs(c,'#e8646a',6); rr(c,-230,-160,460,80,30); fs(c,'#ffffff',9); c.restore()
        if q: c.save(); c.translate(1340,430); c.scale(q,q); band(c,-110,-70,220,146,'be',t); c.restore(); su(c,1340,1030,q,lambda:scr_nome(c,'1830',0,0,100,'#ffffff'))
@sc(a('A3.4',d=-.12))
def a3_4(c,t,e):
    m,tr=a('A3.4','misura',-.5),a('A3.4','milleottocentoventi',-.6)
    if t<m:
        grad(c,0,0,0,1080,[(0,'#8a5a6a'),(.6,'#e0a070'),(1,'#8a6a4a')]); c.paint(); c.move_to(-50,820); c.curve_to(500,720,1300,740,1970,840); c.line_to(1970,1100); c.line_to(-50,1100); c.close_path(); fs(c,'#7a6a3f',9)
        for j in range(5): ell(c,200+j*400+30*math.sin(t+j),640-30*(j%2),170,60); col(c,'#efe0d0',.35); c.fill()
        for x in(250,1640): c.save(); c.translate(x,830); c.rotate(-.25 if x>900 else .25); c.move_to(0,0); c.line_to(0,-330); st(c,16); rr(c,0,-330,200,130,6) ; fs(c,'#e8dcc0',8); c.restore()
        n=a('A3.4','napoleone',-.1); q=ease((t-n)/.6); c.save(); c.translate(960,lerp(560,800,q)); c.rotate(.5*q+.05*math.sin(t*2)*(1-q)); c.scale(1.5,1.5); poly(c,[(-250,20),(-200,-130,-60,-190,0,-190),(60,-190,200,-130,250,20),(140,-30,-140,-30,-250,20)]); forma(c,'#23263a',11,30); ell(c,70,-90,30,30); fs(c,'#e23a45',7); ell(c,70,-90,18,18); fs(c,'#ffffff',4); ell(c,70,-90,8,8); col(c,'#2546a0'); c.fill(); c.restore()
        scr_nome(c,'WATERLOO, 1815',960,200,120,G)
    elif t<tr:
        u=t-m; c.save(); metti_cam(c,cam([(0,960,560,1.05,0),(m,1040,560,1.05,3)],t)); campo(c,t,980,conf=0); 
        for j,x in enumerate((420,980,1540)):
            q=out((u-.25-j*.55)/.22)
            if u>.25+j*.55: pietra(c,x,lerp(300,900,q),.95,t,viso=0); polvere(c,x,900,t) if q<1 or u<.7+j*.55 else None
        P_(c,700,1010,.85,dict(GIU[0],cappello='tricorno'),t,mani=((-60,-300),(130,-420)),gx=1); P_(c,1270,1010,.85,dict(GIU[3],cappello='tricorno'),t,mani=((-130,-420),(60,-300)),gx=-1); c.restore()
    else:
        u=t-tr; grad(c,0,0,0,1080,[(0,'#5a3f30'),(1,'#38261c')]); c.paint(); c.save(); lento(c,u,.04); c.translate(960,540); carta(c,1050,900,'#f3e2b8',-.03); c.rotate(-.03); testo(c,'TRATTATO',0,-290,120,INK,f='Fraunces'); testo(c,'Courtrai, 28 marzo 1820',0,-200,58,'#6a5a40',f='Fraunces')
        for j in range(7): c.move_to(-420,-120+j*52); c.line_to(420-(130 if j==6 else 0),-120+j*52); st(c,7,'#b9a67e')
        for x,k in((-250,'#2546a0'),(250,'#d9772e')):
            q=pop(t,tr+.5+(x>0)*.3)
            if q: c.save(); c.translate(x,330); c.scale(q,q); ell(c,0,0,84,84); fs(c,'#b3262e',10); ell(c,0,0,56,56); st(c,6,'#7a1420'); rr(c,-26,-26,52,52,8); fs(c,k,5); c.restore()
        c.restore()
@sc(a('A3.5',d=-.12))
def a3_5(c,t,e):
    s_,k_,m=a('A3.5','terreno',-.2),a('A3.5','carta',-.2),a('A3.5','due',-.3)
    if t<m:
        c.save(); c.rectangle(0,0,950,1080); c.clip(); c.translate(-480,0); q=ease((t-s_-.2)/.6); bosco(c,960); tratti(c,[(lerp(800,1130,q),830),(lerp(800,1130,q),1180)],16); pietra(c,lerp(800,1130,q),960,1.05,t,umore=0,occ='g'); c.restore()
        c.save(); c.rectangle(970,0,950,1080); c.clip(); col(c,'#6b4a34'); c.paint(); c.translate(1445,540); carta(c,820,900,'#f3e6c4',.01); c.rectangle(-410,-450,410,900); col(c,'#f0d58a'); c.fill(); tratti(c,[(0,-440),(0,440)],14,'#c8322e'); c.restore(); c.rectangle(945,-20,30,1120); fs(c,'#ffffff',8)
        if t<s_: rr(c,250,80,1420,140,30); fs(c,NOTTE,9,G); testo(c,'TRATTATO DEL 1820: ANCORA VALIDO',960,176,76,G,f=ID,maxw=1320)
        else:
            scr_nome(c,'SUL TERRENO',470,170,84); su(c,470,310,pop(t,a('A3.5','cresciuto',-.1)),lambda:scr_nome(c,'CRESCIUTO',0,0,92,G))
            if t>k_: scr_nome(c,'SULLA CARTA',1445,170,84); su(c,1445,310,pop(t,a('A3.5','no',-.1)),lambda:scr_nome(c,'NO',0,0,120,'#ff7a6a'))
    else: raggi(c,960,600,'#7a5fae','#3a2a66',t,.10); u=t-m; municipio(c,430,900,1.05,'#f0dcae','be',t,umore=0); municipio(c,1490,900,1.05,'#d9e2f2','fr',t,umore=0); pietra(c,960,930,1.15,t,gx=math.sin(t*5),occ='g',umore=-1)
@sc(a('A3.6',d=-.12))
def a3_6(c,t,e): manifesto(c,t,e,0)
def manifesto(c,t,e,pieno,T='RICERCATO',sott='per aver spostato il Belgio'):
    grad(c,0,0,0,1080,[(0,'#8a6242'),(1,'#5a3c28')]); c.paint()
    for j in range(9): c.move_to(j*240,-10); c.line_to(j*240,1100); st(c,8,'#4a3020')
    c.save(); lento(c,e,.02); c.translate(960,550); c.rotate(-.02); carta(c,720,960,'#f3e2b8'); testo(c,T,0,-340,126,INK,f='Fraunces',maxw=650); c.rectangle(-240,-290,480,540); fs(c,'#e2cd98',8); c.save(); c.rectangle(-240,-290,480,540); c.clip()
    if pieno: c.translate(0,560); c.scale(1.18,1.18); pers(c,CON,t,occ='g',umore=-1,bl=False)
    else: ell(c,0,-60,120,136); col(c,'#8a7a58'); c.fill(); rr(c,-190,90,380,300,90); c.fill(); txt(c,'?',0,10,220,'#f3e2b8',f=ID)
    c.restore(); testo(c,sott,0,335,54,'#6a4a30',f='Fraunces',maxw=640); c.restore()
