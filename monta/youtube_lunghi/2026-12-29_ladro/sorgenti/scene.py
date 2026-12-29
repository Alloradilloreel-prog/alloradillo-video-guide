from banco import *
import functools
# ================================================================= i casi: tempi
def _c(n,ini,q0,p0,sol,fine): return dict(n=n,ini=ini,q0=q0,p0=p0,sol=sol,fine=fine)
_i=dict(c1=0,c2=a('A2.0',d=-.45),c3=a('A2.2',d=-.45),c4=a('A3.0',d=-.5),c5=a('A3.2',d=-.45),c6=a('B1.0',d=-.5),c7=a('B1.6',d=-.4),c8=a('C1.0',d=-.5),c9=a('C1.6',d=-.45),c10=a('C2.0',d=-.5),c11=a('C3.0',d=-.5),c12=a('C3.2',d=-.45),c13=a('D1.0',d=-.5),c14=a('D2.0',d=-.5),c15=a('D3.0',d=-.5),fin=a('D3.7',d=-.3))
_f={2:_i['c3'],3:_i['c4'],4:_i['c5'],5:_i['c6'],6:_i['c7'],7:_i['c8'],8:_i['c9'],9:_i['c10'],10:_i['c11'],11:_i['c12'],12:_i['c13'],13:_i['c14'],14:_i['c15'],15:_i['fin'],1:a('A1.4',d=-.1)}
_Q={1:('A1.0','A1.2','A1.3'),2:('A2.0','A2.0','A2.1'),3:('A2.2','A2.2','A2.3'),4:('A3.0','A3.0','A3.1'),5:('A3.2','A3.2','A3.3'),6:('B1.0','B1.4','B1.5'),7:('B1.6','B1.8','B1.9'),8:('C1.0','C1.5','C1.5'),9:('C1.6','C1.6','C1.7'),10:('C2.0','C2.4','C2.5'),11:('C3.0','C3.0','C3.1'),12:('C3.2','C3.2','C3.3'),13:('D1.0','D1.0','D1.1'),14:('D2.0','D2.4','D2.5'),15:('D3.0','D3.4','D3.5')}
_Q[8]=('C1.0','C1.4','C1.5')
CA={n:dict(n=n,ini=_i[f'c{n}'],p0=z(_Q[n][1],.15),sol=a(_Q[n][2],d=-.05),fine=_f[n]) for n in range(1,16)}
def seg(n): return CA[n]['ini'],CA[n]['p0'],CA[n]['sol'],CA[n]['fine']
_BG={}
def sfondo(nome,f,c):
    """sfondo fermo disegnato una volta a 1,5x e riusato"""
    if nome not in _BG:
        if len(_BG)>3: _BG.pop(next(iter(_BG)))
        S=C.ImageSurface(C.FORMAT_RGB24,int(2400*1.5),int(1350*1.5)); k=C.Context(S); k.scale(1.5,1.5); k.translate(240,135); f(k); _BG[nome]=S
    c.save(); c.translate(-240,-135); c.scale(1/1.5,1/1.5); c.set_source_surface(_BG[nome],0,0); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
def P_(c,x,y,s,P,t,**k): ombra_t(c,x,y+4,130*s); c.save(); c.translate(x,y); c.scale(s,s); pers(c,P,t,**k); c.restore()
def sguardo(t,q=0): return .8*math.sin(t*1.1+q*2.1),.15*math.sin(t*.7+q)
# ================================================================= CASO 1
A1=[dict(cap='lunghi',capk='#a8452e',vest='abito',vk='#2f8f8a',gonna=1,v2='#f4c542',ciglia=1,naso='p',w=80,orecchini='#ffffff',fase=.4),
    dict(cap='riga',capk='#2b2030',vest='giacca',vk='#4a4f86',papillon='#e2464f',baffi='fini',viso=(82,98),naso='l',fase=1.3,guanti=(None,'#f0b429')),
    dict(cap='calvo',capk='#d9d4cc',vest='camicia',vk='#d9774a',barba='piena',barbak='#efeae0',viso=(94,92),w=116,busto=215,naso='g',occhiali='stanghe',fase=2.2)]
X1=[660,1140,1620]
def bg1(c):
    stanza(c,'#8c2f45','#b9764a','#5a1f30',1); alone(c,960,60,900,'#ffd9a0',.28)
    cornice(c,250,390,300,360,34,'#f0b429',dentro=scuro('#8c2f45',.30))
    c.move_to(250,226); c.line_to(250,250); st(c,10,'#d9dce6')
    for x,l,g_ in((88,26,12),(122,52,16),(215,18,11),(296,38,14),(352,14,10),(392,64,17)):
        poly(c,[(x-g_*.9,598),(x-g_*.5,612+l*.5,x-g_,612+l-g_,x-g_,612+l),(x-g_,612+l+g_*1.3,x+g_,612+l+g_*1.3,x+g_,612+l),(x+g_,612+l-g_,x+g_*.5,612+l*.5,x+g_*.9,598)]); fs(c,'#f0b429',7); c.rectangle(x-g_*.9-6,592,g_*1.8+12,12); col(c,'#f0b429'); c.fill()
    c.save(); c.translate(250,392); c.rotate(-.05); rr(c,-132,-56,264,112,10); fs(c,CREMA,8); txt(c,'VERNICE',0,-6,48,'#b3262e',f=ID); txt(c,'FRESCA',0,42,48,'#b3262e',f=ID); c.restore()
def caso1(c,t):
    i,p0,s,f=seg(1); m0=a('A1.1'); q3=[a('A1.0',d=1.5),a('A1.0',d=1.95),a('A1.0',d=2.4)]
    MM=[(m0,X1[0],480,1.55,0),(m0+.5,X1[1],480,1.55,0),(m0+1.0,X1[2],480,1.55,0),(m0+1.55,1140,560,1.12,0)]
    K=[(0,960,540,1,0),(.02,975,545,1.05,1.4),(a('A1.0','rubato',-.05),300,430,1.75,0),(a('A1.0','trovate',-.25),X1[0],520,1.7,0),(a('A1.0','trovate',.2),X1[1],520,1.7,0),(a('A1.0','trovate',.62),X1[2],520,1.7,0),(a('A1.0','trovate',1.05),1140,560,1.12,0),*MM,(a('A1.2',d=-.1),960,540,1,0),(p0+.4,990,560,1.06,5.4),(s,960,540,1,.2),(s+.35,X1[1]+60,480,1.75,.5),(a('A1.3','cornice',-.1),270,460,1.7,.45),(a('A1.3','mano',-.45),X1[1]+110,470,2.0,.45)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('1',bg1,c)
    A1[1]['guanti']=(None,'macchie') if t>m0-.2 else None
    su=ease((t-m0+.1)/.35)
    for j,x in enumerate(X1):
        P=A1[j]; g=sguardo(t,j); lx=((-120,-430),(120,-430)); y0=-164
        ma=tuple((lerp(q*(P.get('w',88)+34),lx[k][0]*1.15,su),lerp(y0,lx[k][1]-8*math.sin(t*3+j),su)) for k,q in enumerate((-1,1)))
        if j==1 and su<.12: ma=(ma[0],'b')
        col_=j==1 and t>s
        P_(c,x,1000,.92,P,t,mani=ma,ditini=su>.6,b=parla(t+j*.21,'A1.1') if m0<=t<z('A1.1') else (.35 if col_ else 0),occ='g' if col_ or t<z('A1.1') and t>m0 else 'n',gx=g[0] if not col_ else 0,gy=g[1],umore=-1 if col_ else 0)
        if j==1 and p0<t<s+2:
            for q in range(3): u=((t*.8+q*.33)%1); ell(c,x+(-96 if q%2 else 92),420+u*70,8,12); col(c,'#8fd6f5',1-u); c.fill()
        targa(c,x,1016,j+1,.86,col_)
    if t>s+.3:
        q=a('A1.3','cornice',-.1); r=a('A1.3','mano',-.45); hx,hy=X1[1]+138*.92,1000-438*.92
        if t<q or t>r+.3: cerchio(c,hx,hy-8,64,t,s+.45 if t<q else r+.3)
        if q<t<r+.1: cerchio(c,250,392,176,t,q+.25,r2=96)
    c.restore()
    if t<a('A1.1'): striscia(c,'CHI HA RUBATO IL QUADRO?',t,-.5)
    elif t<s: striscia(c,'UNO MENTE',t,a('A1.2','uno',-.05))
    if m0+1.55<=t<z('A1.1',.35):
        for j,x in enumerate(X1): fumetto(c,'Io no!',[560,1140,1700][j],175+20*(j==1),[620,1150,1650][j],285,t,m0+1.55,z('A1.1',.35),50)
    timer(c,t,p0,s); numero_giusto(c,2,t,s+.1,f)
# ================================================================= CASO 2
A2=[dict(cap='calvo',capk='#cfc8bd',vest='giacca',vk='#7a5a3a',cravatta='#3d8f6a',baffi='folti',bafk='#cfc8bd',cappello='coppola',ck='#7a5a3a',viso=(88,96),w=98,naso='g',occhiali='stanghe',fase=.2),
    dict(cap='caschetto',capk='#e0b04a',vest='abito',vk='#d9566f',gonna=2,v2='#ffffff',ciglia=1,naso='p',w=84,sciarpa='#4aa3c7',fase=1.1),
    dict(cap='ciuffo',capk='#33333f',vest='cappotto',vk='#6d6a86',v2='#d9dce6',pelle='#e3b58c',viso=(80,102),naso='l',fase=2.4)]
X2=[520,980,1440]
def giornale(c,x,y,s,seme,giu=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(PI if giu else 0)
    poly(c,[(-190,-128),(0,-116),(190,-128),(190,132),(0,146),(-190,132)]); fs(c,'#f7f2e4',8); c.move_to(0,-114); c.line_to(0,144); st(c,4,'#b9b2a0')
    txt(c,'LA GAZZETTA',0,-62,48,INK,f='Fraunces'); c.move_to(-172,-46); c.line_to(172,-46); st(c,5)
    c.rectangle(-170,-28,150,104); fs(c,['#a8d5e5','#f3c98b','#bfe3b4'][seme],5)
    if seme==0: poly(c,[(-160,72),(-118,10),(-92,46),(-66,20),(-30,72)]); fs(c,'#5f7f9e',4)
    if seme==1: ell(c,-96,34,34,28); fs(c,'#e88f3a',4); poly(c,[(-126,18),(-124,-14),(-104,8)]); fs(c,'#e88f3a',4); poly(c,[(-66,18),(-68,-14),(-88,8)]); fs(c,'#e88f3a',4); [ (ell(c,-96+q*13,30,4,5),fs(c,INK,0)) for q in(-1,1)]
    if seme==2: poly(c,[(-150,60),(-40,60),(-56,34),(-134,34)]); fs(c,'#c8454f',4); c.move_to(-95,34); c.line_to(-95,-20); st(c,5); poly(c,[(-92,-18),(-92,26),(-52,26)]); fs(c,'#ffffff',4)
    for q in range(6): c.move_to(18,-24+q*20); c.line_to(168-(q%3)*22,-24+q*20); st(c,6,'#8b8678')
    for q in range(2): c.move_to(-170,96+q*18); c.line_to(-30-q*30,98+q*18); st(c,6,'#8b8678')
    c.restore()
def bg2(c):
    stanza(c,'#2c7d84','#d8c39a','#1c5359',2); alone(c,960,0,900,'#fff0c0',.25)
    # biglietteria
    c.save(); c.translate(1730,470); rr(c,-190,-270,380,600,16); fs(c,'#8a4b2f',10); c.rectangle(-150,-170,300,250); fs(c,'#20313f',8); rr(c,-160,-250,320,64,12); fs(c,G,7); txt(c,'BIGLIETTI',0,-203,46,INK,f=ID); c.rectangle(-200,80,400,34); fs(c,'#c98a4e',8)
    c.rectangle(-110,-10,220,90); fs(c,'#c9ced9',8); c.rectangle(-92,8,184,52); fs(c,'#5a6070',6); txt(c,'VUOTA',0,48,38,'#ffffff',f=ID); c.restore()
    cornice(c,240,360,260,330,22,'#b97b3a',dentro='#f3e2c0'); paesaggio(c,240,360,260,330,4)
    cornice(c,760,250,300,180,20,'#e0a92e'); paesaggio(c,760,250,300,180,7); 
    # panca
    rr(c,290,560,1380,150,18); fs(c,'#9a5b32',10); 
    for y in(608,656): c.move_to(306,y); c.line_to(1654,y); st(c,6,'#6e3d20')
def cane(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); w=math.sin(t*9)*.25
    c.save(); c.translate(-86,-40); c.rotate(-.6+w); c.move_to(0,0); c.curve_to(-20,-20,-30,-50,-24,-74); st(c,24); c.move_to(0,0); c.curve_to(-20,-20,-30,-50,-24,-74); st(c,11,'#e8c38a'); c.restore()
    rr(c,-92,-84,170,72,36); forma(c,'#e8c38a')
    for q in(-66,-36,34,60): c.move_to(q,-20); c.line_to(q,-4); st(c,26); c.move_to(q,-24); c.line_to(q,-6); st(c,13,'#e8c38a')
    ell(c,84,-104,48,42); forma(c,'#e8c38a',8,10); ell(c,122,-92,24,18); fs(c,'#f6dcb0',6); ell(c,138,-100,10,8); fs(c,INK,0); poly(c,[(50,-136),(26,-130,20,-90,40,-76),(58,-84,62,-116,50,-136)]); fs(c,'#8a5426',7); ell(c,92,-112,6,8); fs(c,INK,0); c.restore()
def caso2(c,t):
    i,p0,s,f=seg(2)
    K=[(i,960,560,1,0),(i+.5,1910,400,2.6,.9),(a('A2.0','ladro',-.2),960,590,1.12,.6),(p0,960,560,1.02,.6),(p0+1,960,590,1.12,6),(s,X2[2],640,1.8,.55),(a('A2.1','signora',-.1),X2[1]+40,680,1.6,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('2',bg2,c)
    for j,x in enumerate(X2):
        P=A2[j]; y=960; sb=ease((((t+2.2)%6.5)-.2)/.5)*(1-ease((((t+2.2)%6.5)-1.9)/.4)) if j==1 else 0
        if t>s and j==1 and t>a('A2.1','sbadiglia',-.3): sb=max(sb,1-ease((t-a('A2.1','sbadiglia',1.2))/.4))
        co=j==2 and t>s
        ombra_t(c,x,y+4,130); c.save(); c.translate(x,y); c.scale(.98,.98)
        def G_(c,q,j=j):
            if q=='sopra': giornale(c,0,-245,.92,j,j==2)
        pers(c,P,t,siede=1,mani=((-168,-215),(168,-215)),tien=None,b=.9*sb,occ='f' if sb>.4 else 'g' if co else 's' if j==0 else 'n',gx=0 if j<2 else (.9*math.sin(t*1.7) if not co else 0),gy=.9 if j<2 else 0,umore=-1 if co else 0)
        giornale(c,0,-235,.92,j,j==2)
        for q in(-1,1): ell(c,q*172,-222,24,22); fs(c,P.get('pelle','#f1c29a'),7)
        if co:
            for q in range(3): u=((t*.9+q*.33)%1); ell(c,98+q*8,-480+u*60,7,10); col(c,'#8fd6f5',1-u); c.fill()
        c.restore(); targa(c,x,1010,j+1,.86,co)
    c.move_to(1152,742); c.curve_to(1190,860,1190,900,1160,918); st(c,13); c.move_to(1152,742); c.curve_to(1190,860,1190,900,1160,918); st(c,6,'#d9343c')
    c.save(); c.translate(1225,1006); c.scale(-1,1); cane(c,0,0,.92,t); c.restore()
    if t>s: cerchio(c,X2[2],960-235*.98,210,t,s+.5 if t<a('A2.1','signora',-.1) else 1e9,r2=150)
    c.restore()
    tag(c,2,t,i+.3); striscia(c,'CHI FINGE DI LEGGERE?',t,a('A2.0','fa',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,3,t,s+.1,f)
    scritta(c,'SOTTOSOPRA!',960,1010,84,t,a('A2.1','sottosopra',-.05),a('A2.1','signora',-.1),G)
# ================================================================= CASO 3
X3=[420,960,1500]
def rit1(c,t,big=0):
    P=dict(cap='lunghi',capk='#3a261c',baffi='su',barba='pizzo',viso=(80,100),pelle='#e6b993',naso='l',guance=1)
    col(c,'#4a3524'); c.paint(); alone(c,-60,-60,340,'#c79a5e',.5)
    poly(c,[(-200,330),(-190,150,-110,110,0,106),(110,110,190,150,200,330)]); forma(c,'#23222e',8); 
    for y in range(4): ell(c,0,168+y*36,7,7); fs(c,'#e0a92e',4)
    c.save(); c.translate(0,-40); capelli_dietro(c,P,80,100); c.restore()
    ell(c,0,76,150,52); fs(c,'#f6f1e6',7)
    for q in range(17): an=PI*q/16; c.move_to(math.cos(an)*70,66+math.sin(an)*18); c.line_to(math.cos(an)*146,76+math.sin(an)*50); st(c,4,'#b9b2a6')
    c.save(); c.translate(0,-50); testa(c,P,t,umore=0,gx=.2,bl=False); c.restore()
    # braccio con l'orologio
    c.move_to(176,300); c.curve_to(150,236,90,214,6,226); st(c,66); c.move_to(176,300); c.curve_to(150,236,90,214,6,226); st(c,50,'#2c2b3a'); 
    poly(c,[(26,196),(4,192),(4,256),(26,254)]); fs(c,'#f6f1e6',6); c.move_to(2,224); c.line_to(-44,218); st(c,44); c.move_to(4,224); c.line_to(-44,218); st(c,30,'#e6b993'); ell(c,-68,214,30,28); fs(c,'#e6b993',7)
    for q in(-14,0,14): c.move_to(-84,214+q); c.line_to(-104,206+q*1.1); st(c,16); 
    for q in(-14,0,14): c.move_to(-82,214+q); c.line_to(-104,206+q*1.1); st(c,7,'#e6b993')
    c.move_to(-24,196); c.line_to(-20,246); st(c,24,INK); ell(c,-22,221,23,23); fs(c,'#ffffff',7); c.move_to(-22,221); c.line_to(-22,206); c.move_to(-22,221); c.line_to(-11,226); st(c,5,'#b3262e')
def rit2(c,t):
    P=dict(cap='chignon',capk='#6e3b22',ciglia=1,naso='p',viso=(78,96),pelle='#f2cda9',orecchini='#ffffff')
    col(c,'#28433f'); c.paint(); alone(c,-60,-60,340,'#7fae94',.45)
    poly(c,[(-220,330),(-210,170,-120,120,0,116),(120,120,210,170,220,330)]); forma(c,'#a8343c',8)
    poly(c,[(-120,140),(-70,230,70,230,120,140),(70,108,-70,108,-120,140)]); fs(c,'#f6f1e6',7); rr(c,-30,20,60,110,18); fs(c,'#e0b48c',6)
    for q in range(9): an=.3+(PI-.6)*q/8; ell(c,math.cos(an)*60,104+math.sin(an)*36,10,10); fs(c,'#ffffff',4)
    c.save(); c.translate(0,-46); testa(c,P,t,umore=1,gx=-.2,bl=False); c.restore()
    c.save(); c.translate(128,250); c.rotate(.2)
    for q in range(7): poly(c,[(0,40),(math.cos(-2.5+q*.32)*130-9,40+math.sin(-2.5+q*.32)*130),(math.cos(-2.34+q*.32)*130,40+math.sin(-2.34+q*.32)*130)]); fs(c,'#e0a92e' if q%2 else '#fff3d2',5)
    ell(c,0,44,24,24); fs(c,'#f2cda9',6); c.restore()
def rit3(c,t):
    P=dict(cap='calvo',capk='#d6cfc2',barba='piena',barbak='#d6cfc2',viso=(84,98),pelle='#dba983',naso='g')
    col(c,'#3a2b45'); c.paint(); alone(c,-60,-60,340,'#a07fae',.4)
    poly(c,[(-220,330),(-200,150,-110,112,0,110),(110,112,200,150,220,330)]); forma(c,'#5a3a22',8); poly(c,[(-70,112),(0,190),(70,112),(90,140),(0,240),(-90,140)]); fs(c,'#f6f1e6',6)
    c.save(); c.translate(0,-50); testa(c,P,t,gy=.4,bl=False)
    for q in(-1,1): ell(c,q*34,-6,27,27); st(c,7,'#8a5a1e')
    c.arc(0,-14,11,PI,2*PI); st(c,7,'#8a5a1e'); c.restore()
    poly(c,[(-120,236),(0,256),(120,236),(120,340),(0,360),(-120,340)]); fs(c,'#f3e2c0',7); c.move_to(0,256); c.line_to(0,340); st(c,5)
    for q in range(3):
        for s in(-1,1): c.move_to(s*18,276+q*18); c.line_to(s*100,262+q*18); st(c,4,'#8b7a5a')
RIT=[rit1,rit2,rit3]
def bg3(c):
    stanza(c,'#33604a','#7a4a34','#1f3d2e',1)
    for j,x in enumerate(X3): alone(c,x,300,420,'#ffe9b0',.35)
def ritratto(c,j,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); cornice(c,0,0,400,520,34,['#e0a92e','#c98a2e','#d9a441'][j]); c.save(); c.rectangle(-196,-256,392,512); c.clip(); c.translate(0,-20); RIT[j](c,t); c.restore(); c.rectangle(-200,-260,400,520); st(c,8); c.restore()
def caso3(c,t):
    i,p0,s,f=seg(3); oc=a('A2.4','occhiali',-.4); br=a('A2.5',d=-.2)
    K=[(i,960,540,1,0),(i+.4,X3[0],480,1.35,0),(i+1.5,X3[1],480,1.35,0),(i+2.6,X3[2],480,1.35,0),(i+3.7,960,540,1,0),(p0,960,520,1.06,8),(s,960,520,1.0,.1),(s+.3,X3[0],450,1.5,.5),(a('A2.3','orologio',-.4),X3[0]-15,640,2.7,.5),(oc,X3[2],420,2.1,.5)]
    if t<br:
        c.save(); metti_cam(c,cam(K,t)); sfondo('3',bg3,c)
        for j,x in enumerate(X3): ritratto(c,j,x,460,1,1.0); targa(c,x,850,j+1,.95,j==0 and t>s)
        if t>s: cerchio(c,X3[0]-22,460-20+221,52,t,a('A2.3','orologio',-.1),w=9)
        if t>oc: cerchio(c,X3[2],460-20-58,76,t,oc+.4,VER,r2=46,w=9)
        c.restore()
        tag(c,3,t,i+.3); striscia(c,'QUALE RITRATTO È FALSO?',t,a('A2.2','uno',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,1,t,s+.1,oc)
        scritta(c,'SEICENTO',960,1015,70,t,a('A2.2','seicento',-.05),p0,'#ffffff'); scritta(c,"UN OROLOGIO DA POLSO?",960,1010,76,t,a('A2.3','orologio',-.1),oc,G); scritta(c,'OCCHIALI: IN REGOLA',960,1010,72,t,oc+.4,br,'#ffffff')
    else:   # la regina
        e=t-br; c.save(); metti_cam(c,cam([(br,960,540,1.0,0),(br+.05,960,540,1.08,9)],t)); stanza_regina(c); 
        P=dict(cap='ricci',capk='#3a2320',vest='abito',vk='#f2ead8',gonna=1,v2='#d9566f',ciglia=1,naso='p',w=78,collana='#ffffff',guance=1)
        c.save(); c.translate(560,1240); c.scale(1.35,1.35); pers(c,P,t,mani=((-120,-190),(150,-330)),umore=1,gx=.7,gy=-.1); c.save(); c.translate(0,-170-235-40-71-1.6-104); corona(c,.66); c.restore(); c.restore()
        px,py=560+150*1.35-18,1240-330*1.35+20
        c.save(); c.translate(1330,480); q=back(e/.4); c.scale(q,q); ell(c,0,0,310,310); col(c,'#fff6df'); c.fill_preserve(); st(c,12)
        # cinturino di capelli intrecciati e oro
        c.save(); ell(c,0,0,302,302); c.clip()
        for r in range(-24,25):
            y=r*26; x=20*math.sin(r*1.1); 
            if abs(y)>118:
                for h,kk,ww in((0,'#5b3a24',46),(1,'#f0b429',9)):
                    c.move_to(-62,y-10); c.curve_to(-20,y+26,20,y-26,62,y+10); st(c,ww,kk)
        for sx in(-72,72): c.move_to(sx,-330); c.line_to(sx,-120); c.move_to(sx,120); c.line_to(sx,330); st(c,10,'#3a2418')
        c.restore()
        ell(c,0,0,112,142); fs(c,'#e0a92e',10); ell(c,0,0,88,118); fs(c,'#ffffff',7)
        for q in range(12): an=q*PI/6; c.move_to(math.sin(an)*66,-math.cos(an)*92); c.line_to(math.sin(an)*76,-math.cos(an)*104); st(c,7)
        c.move_to(0,0); c.line_to(38,-34); st(c,10); an=e*.6; c.move_to(0,0); c.line_to(math.sin(an)*56,-math.cos(an)*78); st(c,7); ell(c,0,0,9,9); fs(c,'#b3262e',0); c.restore()
        c.restore()
        scritta(c,'CAROLINA MURAT',560,930,70,t,a('A2.5','carolina',-.1),k='#ffffff',kf=NOTTE); scritta(c,'REGINA DI NAPOLI',560,1015,50,t,a('A2.5','regina',-.1,2),k=G,kf=NOTTE)
        scritta(c,'1810',1330,900,120,t,a('A2.5','milleottocentodieci',-.1),a('A2.5','cinturino',-.1),G); scritta(c,'CAPELLI E FILI D’ORO',1330,900,62,t,a('A2.5','capelli',-.1),k=G,kf=NOTTE); tag(c,3,t,-9)
def corona(c,s=1.):
    c.save(); c.scale(s,s); poly(c,[(-92,0),(-108,-92),(-52,-44),(0,-116),(52,-44),(108,-92),(92,0)]); fs(c,G,10)
    for x,y in((-108,-98),(0,-124),(108,-98)): ell(c,x,y,13,13); fs(c,'#e23a45',7)
    for x in(-48,0,48): ell(c,x,-22,10,10); fs(c,'#2f9e8f',5)
    c.restore()
def stanza_regina(c): sfondo('3r',lambda k:(stanza(k,'#7b5aa6','#b98a5a','#4d3570',2),alone(k,960,300,900,'#ffe9c0',.35)),c)
# ================================================================= CASO 4
def suola(c,x,y,s,onde,stella,k,sc,contorno=INK,r=0,al=1):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s)
    poly(c,[(-10,-290),(80,-296,112,-190,100,-90),(92,-10,70,30,74,60),(-66,60),(-66,20,-98,-20,-104,-110),(-110,-210,-80,-286,-10,-290)]); 
    if al<1: col(c,k,al); c.fill()
    else: forma(c,k,10,0)
    poly(c,[(-72,96),(80,96),(96,180,70,262,4,264),(-66,262,-88,180,-72,96)])
    if al<1: col(c,k,al); c.fill()
    else: forma(c,k,10,0)
    c.save(); poly(c,[(-10,-276),(72,-282,98,-190,88,-90),(80,-10,60,20,62,48),(-54,48),(-54,14,-86,-20,-92,-110),(-98,-206,-70,-272,-10,-276)]); c.clip()
    for q in range(7):
        yy=-250+q*48
        if onde:
            c.move_to(-120,yy)
            for u in range(6): c.curve_to(-120+u*44+11,yy-26,-120+u*44+33,yy+26,-120+u*44+44,yy)
        else: c.move_to(-120,yy); c.line_to(130,yy)
        st(c,17,sc)
    c.restore()
    if stella:
        P=[(4+math.sin(q*PI/5)*(60 if q%2==0 else 25),176-math.cos(q*PI/5)*(60 if q%2==0 else 25)) for q in range(10)]; poly(c,P); col(c,sc); c.fill()
    else: ell(c,4,176,46,46); st(c,18,sc)
    c.restore()
def bg4(c):
    grad(c,0,0,1920,1080,[(0,'#b99a6b'),(1,'#8d6e47')]); c.paint(); r=random.Random(4)
    for y in range(-2,8): c.move_to(-240,y*170); c.line_to(2200,y*170); st(c,6,'#7a5c38')
    for y in range(-2,8):
        for x in range(4): xx=x*620+(300 if y%2 else 0)-200; c.move_to(xx,y*170); c.line_to(xx,y*170+170); st(c,6,'#7a5c38')
    # polvere
    alone(c,400,560,640,'#efe3c8',.95); alone(c,340,620,420,'#f4ead2',.8)
    for q in range(260): ell(c,r.gauss(400,240),r.gauss(560,250),r.uniform(1.5,5),r.uniform(1.5,4)); col(c,'#fffaf0',.5); c.fill()
def caso4(c,t):
    i,p0,s,f=seg(4); X=[860,1230,1600]; S=[(0,1),(1,0),(1,1)]; Kc=['#8c3d2e','#33507a','#3f7a55']
    K=[(i,960,540,1,0),(i+.45,400,560,1.55,.9),(a('A3.0','chi',-.3),960,540,1,.55),(p0,985,545,1.05,8),(s,960,540,1,.2),(a('A3.1','scarpa',-.3),1045,560,1.25,.5),(a('A3.1','numero',-.1,2),1230,560,1.25,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('4',bg4,c)
    suola(c,400,560,1.12,1,1,'#6d5233','#efe3c8',r=-.10,al=.72)
    rr(c,690,190,1130,800,34); col(c,NOTTE,.55); c.fill()
    for j,x in enumerate(X):
        g=back((t-i-.5-j*.12)/.4); co=j==2 and t>s
        c.save(); c.translate(x,540); c.scale(g,g); 
        if co: ell(c,0,20,196,340); col(c,G,.35); c.fill()
        suola(c,0,0,1.02 if not co else 1.02+.03*math.sin(t*5),*S[j],Kc[j],'#f3e2c0'); c.restore(); targa(c,x,930,j+1,.95,co)
    if t>s:
        q1=a('A3.1','scarpa',-.3); q2=a('A3.1','numero',-.1,2)
        if t<q1: 
            cerchio(c,X[2]+4,540+178,96,t,a('A3.1','stella',-.2),w=12); cerchio(c,400+22,560+196,104,t,a('A3.1','stella',-.2),w=12)
            cerchio(c,X[2],540-120,150,t,a('A3.1','onde',-.2),w=12)
        elif t<q2: cerchio(c,X[0],540-120,150,t,a('A3.1','righe',-.3),w=12)
        else: cerchio(c,X[1]+4,540+178,96,t,a('A3.1','cerchio',-.3),w=12)
    c.restore()
    tag(c,4,t,i+.3); striscia(c,'DI CHI È L’IMPRONTA?',t,a('A3.0','chi',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,3,t,s+.1,f)
# ================================================================= CASO 5
MA='#dcd9d2'; MO='#6f6c7c'
SB=dict(pelle=MA,capk='#cfcbc3',vest='toga',vk='#e6e3dc',pk=MA,scarpe='#c9c5bd',sclera='#efece6',iride='#efece6',guance=0,bafk='#cfcbc3',barbak='#cfcbc3',sopk='#9a96a0')
A5=[dict(SB,cap='ricci',barba='piena',viso=(86,96),naso='l',w=100),dict(SB,cap='corti',viso=(82,98),naso='a',w=92),dict(SB,cap='chignon',viso=(78,96),naso='p',w=82)]
X5=[460,960,1460]
def bg5(c):
    stanza(c,'#46598f','#a7abc2','#2b3763',0)
    for x in X5:
        c.move_to(x-190,800); c.line_to(x-190,280); c.arc(x,280,190,PI,2*PI); c.line_to(x+190,800); c.close_path(); fs(c,'#2f3f70',10); alone(c,x,330,330,'#cfe0ff',.35)
        c.rectangle(x-170,860,340,130); forma(c,'#cfcbc3',10,30); c.rectangle(x-190,836,380,34); fs(c,'#e6e3dc',9)
def battito(t):
    i,p0,s,f=seg(5); return any(u<=t<u+.17 for u in(p0+2.0,p0+5.0,p0+8.0)) or(t>s and any(u<=t<u+.2 for u in(a('A3.3','sbattuto',-.1),a('A3.3','sbattuto',.45),a('A3.3','sbattuto',1.0))))
def statua(c,j,t):
    O.INK=MO; m=[((-96,-240),(120,-470)),((-104,-190),(66,-260)),((-70,-270),(104,-190))][j]; pers(c,A5[j],1.0 if j!=1 else 1.0+.0*t,mani=m,bl=False,occ='f' if j==1 and battito(t) else 'n',umore=0)
    if j==0: ell(c,120,-470,30,30); c.new_path(); c.save(); c.translate(120,-490); ell(c,0,-10,34,34); forma(c,'#e6e3dc',8); c.restore()
    if j==2: poly(c,[(-110,-300),(-30,-300),(-46,-210),(-94,-210)]); forma(c,'#e6e3dc',8); [ (ell(c,-70+q*20,-306,15,15),forma(c,'#cfcbc3',6,6)) for q in(-1,0,1)]
    if j==1:
        O.INK=INK
        for q in(-1,1):
            x=q*92*.44; c.rectangle(x-24,-74,48,42); fs(c,'#f0ebe4',6,MO)
            for y in(-66,-50): c.move_to(x-21,y); c.line_to(x+21,y); st(c,8,'#cf7577')
        O.INK=MO
    O.INK=INK
def caso5(c,t):
    i,p0,s,f=seg(5)
    cal=a('A3.3','calzini',-1.6)
    K=[(i,960,540,1,0),(i+.4,960,520,1.1,2.5),(a('A3.2','quale',-.2),960,540,1,.4),(p0,960,520,1.12,10),(s,960,540,1,.1),(s+.3,960,360,2.1,.5),(cal,960,800,2.6,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('5',bg5,c)
    for j,x in enumerate(X5): c.save(); c.translate(x,838); c.scale(.86,.86); statua(c,j,t); c.restore(); (targa(c,x,926,j+1,.9,j==1 and t>s) if t<cal else None)
    if t>s:
        if t<cal: cerchio(c,960,838-.86*(170+235+40+71+14),118,t,s+.5,r2=66,w=10)
        else: cerchio(c,960,838-46,110,t,cal+.4,r2=56,w=9)
    c.restore()
    tag(c,5,t,i+.3); striscia(c,'QUALE STATUA È VIVA?',t,a('A3.2','una',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,2,t,s+.1,f); scritta(c,'I CALZINI!',960,1010,86,t,a('A3.3','calzini',-.1),k=G)
# ================================================================= CASO 6
A6=[dict(cap='calvo',capk='#b9a58c',vest='divisa',vk='#33507a',cappello='kepi',ck='#33507a',baffi='folti',bafk='#8a6a4a',viso=(92,94),w=110,naso='g',fase=.5),
    dict(cap='caschetto',capk='#8c3d2e',vest='camicia',vk='#7fb7d8',grembiule='#8fc27a',cappello='paglia',ck='#efd08a',cf='#d8452f',ciglia=1,naso='p',w=86,fase=1.2),
    dict(cap='corti',capk='#4a3524',vest='giacca',vk='#c9803a',v2='#ffffff',cravatta='#33507a',cappello='postino',ck='#c9803a',viso=(80,98),w=84,pelle='#b9794c',fase=2.1)]
def vetro(c,x,y,s,r,k='#bfe6f5'): c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); poly(c,[(-26,10),(-6,-26),(28,-4),(10,18)]); fs(c,k,6); c.move_to(-8,-10); c.line_to(6,8); st(c,4,'#ffffff'); c.restore()
def bg6(c):
    grad(c,0,-100,0,620,[(0,'#6fb8e0'),(1,'#d5effa')]); c.paint()
    for x,y,s in((1250,120,1),(1700,210,.8),(900,60,.7)):
        for dx,dy,r in((-60,10,40),(0,-14,54),(62,8,42)): ell(c,x+dx*s,y+dy*s,r*s*1.2,r*s); col(c,'#ffffff',.9); c.fill()
    # alberi lontani
    for x in range(820,2200,150): ell(c,x,470,96,110); col(c,'#7fc08a'); c.fill()
def siepe6(c):
    c.rectangle(740,560,1500,260); col(c,'#3f8f58'); c.fill()
    for q in range(26): ell(c,760+q*60,566+10*math.sin(q*2.3),44,38); fs(c,'#3f8f58',0)
    c.move_to(720,560)
    for q in range(26): c.new_sub_path(); c.arc(760+q*60,566+10*math.sin(q*2.3),42,PI*1.17,PI*1.83)
    st(c,8)
    c.rectangle(724,574,1500,260); col(c,'#3f8f58'); c.fill()
    r=random.Random(2)
    for q in range(120): x,y=r.uniform(760,2150),r.uniform(570,800); c.arc(x,y,12,PI*1.1,PI*1.9); st(c,5,'#2f7346')
def prato6(c):
    grad(c,0,800,0,1200,[(0,'#7ecb6a'),(1,'#5aa850')]); c.rectangle(-240,800,2500,500); c.fill(); c.move_to(700,800); c.line_to(2300,800); st(c,8)
    r=random.Random(9)
    for q in range(90): x,y=r.uniform(-200,2100),r.uniform(830,1180); c.move_to(x-7,y); c.line_to(x-3,y-15); c.move_to(x,y); c.line_to(x+3,y-20); st(c,4,'#3f8f43')
    # facciata
    c.rectangle(-240,-200,960,1010); fs(c,'#e9c79a',10); r=random.Random(5)
    for q in range(26): x,y=r.uniform(-200,640),r.uniform(-120,760); rr(c,x,y,70,30,6); col(c,'#cfa878'); c.fill()
    c.rectangle(-240,-20,980,30); fs(c,'#cfa878',8); c.rectangle(-240,740,980,66); fs(c,'#b98f62',9)
    rr(c,40,24,560,70,10); fs(c,CREMA,8); txt(c,'MUSEO',420,78,56,INK,f=ID)
    # finestra: interno
    c.rectangle(80,150,520,470); fs(c,'#ffffff',12); c.rectangle(112,182,456,406); fs(c,'#7a4a5e',8)
    c.rectangle(112,500,456,88); fs(c,'#c98a5a',0); c.rectangle(440,440,96,150); forma(c,'#e6e3dc',8); c.rectangle(428,420,120,26); fs(c,'#f4f1ea',7); txt(c,'?',488,400,90,G,f=ID,st=INK,sw=14)
def caso6(c,t):
    i,p0,s,f=seg(6); ve=a('B1.5','vetri',-.3)
    K=[(i,960,540,1,0),(i+.4,340,430,1.6,.8),(a('B1.1',d=-.15),330,420,1.75,0),(a('B1.2',d=-.15),1010,560,1.6,0),(a('B1.3',d=-.15),1530,560,1.6,0),(a('B1.4',d=-.1),960,540,1,0),(p0,960,550,1.05,8),(s,960,540,1,.1),(s+.25,330,420,1.6,.5),(ve,430,860,1.9,.55),(a('B1.5','dentro',-1.2),400,620,1.3,.6)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('6',bg6,c)
    # il capo passa dietro la siepe durante l'attesa
    u=(t-(p0+1.2))/6.4
    if 0<u<1: capo(c,lerp(2010,640,u),950,.88,t,-1)
    siepe_e_prato(c)
    # custode alla finestra
    c.save(); c.rectangle(112,182,456,406); c.clip(); c.save(); c.translate(270,930); c.scale(.92,.92); pers(c,A6[0],t,mani=((-150,-330),(150,-500 if a('B1.1')<t<z('B1.1') else -330)),b=parla(t,'B1.1'),umore=2 if t<s else -1,occ='g' if t>s else 'n',gx=.7 if t<s else .3); c.restore(); c.restore()
    # vetro rotto rimasto nella cornice
    for P in([(112,182),(200,182),(150,250),(112,320)],[(568,182),(470,182),(520,240),(568,330)],[(112,588),(112,500),(160,560),(210,588)],[(568,588),(568,520),(500,588)],[(300,182),(380,182),(340,220)]): poly(c,P); fs(c,'#cdeefa',6)
    c.rectangle(80,588,520,34); fs(c,'#ffffff',9)
    targa(c,130,700,1,.9,t>s)
    for q,(x,y) in enumerate(((180,850),(260,905),(340,858),(410,930),(470,862),(540,910),(600,850),(300,985),(450,1000),(140,940),(640,960),(220,1010),(560,1010))): vetro(c,x,y,1.15,q*1.3)
    P_(c,1010,1000,.86,A6[1],t,mani=((-60,-230),(140,-235)),b=parla(t,'B1.2'),gx=-.6 if t<a('B1.4') else sguardo(t,1)[0],tien=annaffia(t))
    P_(c,1530,1000,.86,A6[2],t,mani=((-110,-300),(96,-190)),b=parla(t,'B1.3'),gx=sguardo(t,2)[0],tien=borsa)
    targa(c,1010,1016,2,.86); targa(c,1530,1016,3,.86)
    if t>ve: cerchio(c,390,925,330,t,ve+.35,r2=120)
    c.restore()
    tag(c,6,t,i+.3); striscia(c,'CHI MENTE?',t,a('B1.4',d=-.05),t1=s); timer(c,t,p0,s); numero_giusto(c,1,t,s+.1,f)
    fumetto(c,'Il vetro l’hanno rotto DA FUORI!',1180,230,1000,370,t,a('B1.1','uomo',-.1),a('B1.1',d=0) if 0 else z('B1.1',.1),52,560)
    fumetto(c,'Non è entrato nessuno.',1330,240,1130,330,t,a('B1.2','non',-.1),z('B1.2',.1),52,420)
    fumetto(c,'Io porto la posta.',640,230,850,380,t,a('B1.3',d=.1),z('B1.3',.1),52,420)
    scritta(c,'I VETRI SONO FUORI',960,1040,64,t,a('B1.5','fuori',-.1),k=G,kf=NOTTE)
def siepe_e_prato(c):
    if '6s' not in _BG:
        S=C.ImageSurface(C.FORMAT_ARGB32,3600,2025); k=C.Context(S); k.scale(1.5,1.5); k.translate(240,135); siepe6(k); prato6(k); _BG['6s']=S
    c.save(); c.translate(-240,-135); c.scale(1/1.5,1/1.5); c.set_source_surface(_BG['6s'],0,0); c.paint(); c.restore()
def annaffia(t):
    def f(c,q):
        if q=='sopra':
            c.save(); c.translate(150,-200); c.rotate(.12*math.sin(t*2)+.1); poly(c,[(-44,-40),(44,-40),(54,50),(-54,50)]); forma(c,'#d9566f',8); c.move_to(48,20); c.line_to(120,-36); st(c,24); c.move_to(48,20); c.line_to(118,-34); st(c,10,'#d9566f'); c.arc(0,-40,40,PI,2*PI); st(c,18); c.arc(0,-40,40,PI,2*PI); st(c,7,'#d9566f'); ell(c,126,-42,20,26,.6); fs(c,'#d9566f',7)
            for n in range(6): u=(t*1.5+n/6)%1; ell(c,140+u*46+n%3*7,-34+u*u*180,4,9); col(c,'#4fa9dd',1-u*.4); c.fill()
            c.restore(); ell(c,150,-252,24,22); fs(c,'#f1c29a',7)
    return f
def borsa(c,q):
    if q=='sotto': c.move_to(-60,-400); c.line_to(90,-220); st(c,20); c.move_to(-60,-400); c.line_to(90,-220); st(c,9,'#7a4a2b'); rr(c,46,-250,130,104,14); fs(c,'#9a5b32',8); rr(c,46,-250,130,50,14); fs(c,'#7a4a2b',7)
    else: c.save(); c.translate(-128,-330); c.rotate(-.2); c.rectangle(-52,-36,104,70); fs(c,'#ffffff',7); c.move_to(-52,-36); c.line_to(0,8); c.line_to(52,-36); st(c,6); c.restore()
# ================================================================= CASO 7
def teiera(c): ell(c,0,-62,74,60); forma(c,'#e2564a'); poly(c,[(62,-80),(110,-90,100,-130,132,-134),(136,-120,124,-60,66,-40)]); fs(c,'#e2564a',8); c.arc(-84,-64,36,PI*.5,PI*1.5); st(c,22); c.arc(-84,-64,36,PI*.5,PI*1.5); st(c,9,'#e2564a'); ell(c,0,-120,44,14); fs(c,'#f2b0a4',7); ell(c,0,-140,13,13); fs(c,G,6); rr(c,-44,-14,88,16,6); fs(c,'#a8343c',7)
def lampada(c): c.move_to(0,-10); c.line_to(0,-120); st(c,22); c.move_to(0,-10); c.line_to(0,-120); st(c,10,'#c98a2e'); poly(c,[(-46,-190),(46,-190),(86,-104),(-86,-104)]); forma(c,'#f4e3a8'); ell(c,0,-8,54,14); fs(c,'#c98a2e',8)
def mappamondo(c):
    ell(c,0,-8,58,14); fs(c,'#7a4a2b',8); c.move_to(0,-14); c.line_to(0,-40); st(c,18); ell(c,0,-112,74,74); forma(c,'#5fb0dc'); c.save(); ell(c,0,-112,70,70); c.clip()
    poly(c,[(-60,-160),(-20,-180,10,-150,-6,-120),(-20,-90,-50,-96,-60,-160)]); fs(c,'#7ec46a',5); poly(c,[(16,-110),(50,-130,70,-90,40,-60),(20,-50,0,-80,16,-110)]); fs(c,'#7ec46a',5); c.restore(); c.arc(0,-112,90,-PI*.35,PI*.62); st(c,14); c.arc(0,-112,90,-PI*.35,PI*.62); st(c,6,G)
def clessidra(c):
    poly(c,[(-46,-176),(46,-176),(40,-120,10,-104,10,-94),(10,-84,40,-68,46,-14),(-46,-14),(-40,-68,-10,-84,-10,-94),(-10,-104,-40,-120,-46,-176)]); fs(c,'#dff3fa',8)
    poly(c,[(-34,-142),(34,-142),(20,-112,6,-102,0,-96),(-6,-102,-20,-112,-34,-142)]); col(c,'#e9a23a'); c.fill(); poly(c,[(-40,-18),(0,-62),(40,-18)]); col(c,'#e9a23a'); c.fill()
    for y in(-184,-10): rr(c,-62,y-8,124,20,8); fs(c,'#9a5b32',8)
def vaso(c): poly(c,[(-30,-176),(30,-176),(22,-140),(80,-110,70,-20,34,0),(-34,0),(-70,-20,-80,-110,-22,-140)]); forma(c,'#3f7fc0'); [ (poly(c,[(-58+q*39,-70),(-39+q*39,-96),(-20+q*39,-70),(-39+q*39,-44)]),fs(c,'#ffffff',5)) for q in range(3)]
def sveglia(c):
    for q in(-1,1): ell(c,q*46,-158,28,22,q*.6); fs(c,G,8); c.move_to(q*40,-20); c.line_to(q*54,-2); st(c,14)
    ell(c,0,-86,74,74); forma(c,'#46b08c'); ell(c,0,-86,54,54); fs(c,'#ffffff',7); c.move_to(0,-86); c.line_to(0,-122); c.move_to(0,-86); c.line_to(26,-74); st(c,8)
def maschera(c): poly(c,[(-74,-170),(-30,-190,30,-190,74,-170),(86,-90,50,-10,0,0),(-50,-10,-86,-90,-74,-170)]); forma(c,'#b06cc4'); [ (ell(c,q*32,-108,20,13,q*.2),fs(c,INK,0)) for q in(-1,1)]; c.arc(0,-70,28,.3,PI-.3); st(c,9); poly(c,[(-10,-160),(0,-186),(10,-160),(0,-136)]); fs(c,G,5)
def tromba(c):
    c.move_to(-90,-60); c.line_to(40,-60); st(c,28); c.move_to(-90,-60); c.line_to(40,-60); st(c,14,G); poly(c,[(36,-76),(80,-80,100,-110,106,-124),(106,4),(100,-10,80,-40,36,-44)]); forma(c,G); rr(c,-50,-56,70,48,22); st(c,18); rr(c,-50,-56,70,48,22); st(c,8,G)
    for q in range(3): c.move_to(-34+q*22,-64); c.line_to(-34+q*22,-96); st(c,15); c.move_to(-34+q*22,-70); c.line_to(-34+q*22,-94); st(c,6,'#ffffff')
OGG=[teiera,lampada,sveglia,vaso,mappamondo,clessidra,maschera,tromba]
PO=[(470,500),(790,500),(1130,500),(1450,500),(470,846),(790,846),(1130,846),(1450,846)]
def bg7(c):
    stanza(c,'#5a3f86','#8a6a4a','#38265a',1,y=940); rr(c,250,190,1420,760,24); fs(c,'#7a4a2b',14); rr(c,290,230,1340,680,12); fs(c,'#f0e4cc',10); alone(c,960,300,760,'#ffffff',.6)
    for y in(506,852): c.rectangle(290,y,1340,34); fs(c,'#b97b3a',9)
def caso7(c,t):
    i,p0,s,f=seg(7); bu=a('B1.7',d=-.1); lu=a('B1.8',d=-.1); dopo=t>lu-.05
    tei=a('B1.9','teiera',-.4)
    K=[(i,960,560,1,0),(z('B1.6'),960,570,1.08,8),(bu,960,560,1.0,0),(lu,960,560,1,0),(p0,960,570,1.08,8),(s,960,560,1.0,.2),(s+.3,760,660,1.3,.5),(tei,560,520,1.6,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('7',bg7,c)
    for j,g in enumerate(OGG):
        x,y=PO[j]
        if dopo:
            if j==5 and t<s+1.0: continue
            if j==5: q=back((t-s-1.0)/.35); c.save(); c.translate(x,y); c.scale(1.12*q,1.12*q); g(c); c.restore(); continue
            if j==0:
                x,y=PO[5]
                if t>s: q=ease((t-s-.35)/.7); x,y=lerp(x,PO[0][0],q),lerp(y,PO[0][1],q)-90*math.sin(q*PI)
        c.save(); c.translate(x,y); c.scale(1.12,1.12); g(c); c.restore()
    if t>s:
        if t<tei:
            q=back((t-s-.3)/.4); c.save(); c.translate(PO[5][0]-190*0,PO[5][1]-250); c.scale(.9*q,.9*q); c.restore()
            cerchio(c,PO[5][0],PO[5][1]-100,140,t,s+1.2)
        else: cerchio(c,PO[0][0]+10,PO[0][1]-82,160,t,tei+.5,VER,r2=125)
    c.restore()
    if bu<=t<lu: col(c,'#05040d'); c.paint()
    tag(c,7,t,i+.3); m0=z('B1.6',.1)
    striscia(c,'GUARDATE BENE' if t<bu else 'CHE COSA MANCA?',t,a('B1.6','avete',-.1) if t<bu else a('B1.8','quale',-.1),t1=s if t>bu else bu); timer(c,t,m0,bu); timer(c,t,p0,s); numero_giusto(c,'LA CLESSIDRA',t,s+.1,f)
    scritta(c,'LA TEIERA ERA QUI',960,1030,70,t,tei+.6,k='#ffffff',kf=NOTTE)
# ================================================================= CASO 8
A8=[dict(cap='calvo',capk='#e8e4dc',vest='divisa',vk='#5b6f4a',barba='piena',barbak='#e8e4dc',viso=(90,94),w=104,naso='g',cappello='kepi',ck='#5b6f4a',fase=.3),
    dict(cap='chignon',capk='#2b2030',vest='divisa',vk='#5b6f4a',ciglia=1,naso='l',w=84,viso=(78,102),orecchini='#e2464f',fase=1.4),
    dict(cap='ricci',capk='#d9a13a',vest='divisa',vk='#5b6f4a',viso=(80,94),w=80,naso='a',fase=2.6)]
X8=[330,960,1590]
def candela(c,x,y,h,usata):
    ell(c,x,y,52,14); fs(c,'#c98a2e',8); c.rectangle(x-21,y-h,42,h-4); forma(c,'#fff3d2',7,12)
    if usata:
        for dx,l in((-19,.7),(-4,.45),(14,.85)): c.move_to(x+dx,y-h+4); c.line_to(x+dx,y-h+h*l); st(c,17); c.move_to(x+dx,y-h+4); c.line_to(x+dx,y-h+h*l); st(c,8,'#fff3d2')
        ell(c,x,y-6,44,12); fs(c,'#fff3d2',6)
        c.move_to(x,y-h); c.curve_to(x,y-h-10,x+8,y-h-14,x+7,y-h-22); st(c,8)
    else: c.move_to(x,y-h); c.line_to(x,y-h-26); st(c,12); c.move_to(x,y-h); c.line_to(x,y-h-24); st(c,5,'#ffffff')
def bg8(c):
    col(c,'#1b1a33'); c.paint()
    for j,x in enumerate(X8):
        k=['#6b4a5e','#4a5f7a','#5a6b4e'][j]; c.save(); c.rectangle(x-295,170,590,830); c.clip(); c.translate(x-960,0); stanza(c,k,'#9a7350',None,0,y=800); alone(c,960,420,480,'#ffd890',.35); c.restore()
        c.rectangle(x-295,170,590,830); st(c,14,'#0f0e20')
    cornice(c,X8[0]-150,350,190,150,16); paesaggio(c,X8[0]-150,350,190,150,11); cornice(c,X8[1]+150,330,150,190,16); paesaggio(c,X8[1]+150,330,150,190,12)
    # porta aperta nella terza sala
    x=X8[2]+206; c.rectangle(x-92,300,184,500); fs(c,'#8a5a36',10); c.rectangle(x-74,320,148,480); fs(c,'#f0c46a',7)
def caso8(c,t):
    i,p0,s,f=seg(8); al=a('C1.5','sua',-.3)
    K=[(i,960,560,1,0),(a('C1.1',d=-.15),X8[0],590,1.7,0),(a('C1.2',d=-.12),X8[1],590,1.7,0),(a('C1.3',d=-.12),X8[2],590,1.7,0),(a('C1.4',d=-.1),960,560,1,0),(p0,960,580,1.05,9),(s,960,560,1.0,.1),(s+.25,X8[1],590,1.7,.5),(a('C1.5','candele',-.2),960,640,1.05,.5),(al,X8[1]+60,700,2.1,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('8',bg8,c)
    # il capo alla porta
    u=t-(p0+2.4); xd=X8[2]+206
    if 0<u<4.2:
        c.save(); c.rectangle(xd-74,320,148,480); c.clip(); xx=xd+lerp(150,8,ease(u/.9)) if u<3.2 else xd+lerp(8,150,ease((u-3.2)/.8)); capo(c,xx,812,.66,t,-1,passo=1 if u<.9 or u>3.2 else 0); c.restore(); c.rectangle(xd-74,320,148,480); st(c,8)
    if t<a('C1.1',d=-.15): c.rectangle(xd-74,320,148,480); col(c,'#15131f',.93); c.fill()
    for j,x in enumerate(X8):
        co=j==1 and t>s; rg=['C1.1','C1.2','C1.3'][j]; xx=x-70
        c.save(); c.rectangle(x-288,177,576,816); c.clip(); c.save(); c.translate(xx,1000); c.scale(.86,.86); pers(c,A8[j],t,mani=((-100,-250),(80,-250)),b=parla(t,rg),occ='g' if co else 'n',umore=-1 if co else 0,gx=sguardo(t,j)[0] if not co else .9,gy=0); c.restore()
        # tavolo, libro, candela
        c.rectangle(x-260,806,520,34); fs(c,'#8a5426',9); c.rectangle(x-246,840,492,170); fs(c,'#6e3d20',9)
        poly(c,[(xx-130,800),(xx-60,770,xx-20,776,xx,790),(xx+20,776,xx+60,770,xx+130,800),(xx+130,740),(xx+60,712,xx+20,716,xx,730),(xx-20,716,xx-60,712,xx-130,740)]); fs(c,['#a8343c','#33507a','#3f7a55'][j],8)
        (candela(c,x+[150,150,88][j],806,[122,218,114][j],j!=1) if t>a('C1.0','raccontano',-.2) else candela(c,x+[150,150,88][j],806,218,0)); c.restore(); (targa(c,x-10,926,j+1,.9,co) if t<al else None)
    if t>s:
        q=a('C1.5','candele',-.2)
        if q<t<al:
            for x,h in((X8[0]+150,122),(X8[2]+88,114)): cerchio(c,x,806-h/2-8,92,t,q+.3,VER,w=10)
        if t>al: cerchio(c,X8[1]+150,690,146,t,al+.3,w=10)
    c.restore()
    if t<a('C1.1') and t>a('C1.0','senza',-.1): col(c,'#05040d',.78*ease((t-a('C1.0','senza',-.1))/.15)*(1-ease((t-a('C1.0','guardiani',-.2))/.4))+.34*ease((t-a('C1.0','guardiani',-.2))/.4)); c.paint()
    tag(c,8,t,i+.3); striscia(c,'CHI MENTE?',t,a('C1.4',d=-.05),t1=s); timer(c,t,p0,s); numero_giusto(c,2,t,s+.1,f)
    fumetto(c,'Ho letto due ore, al lume di candela.',1290,215,1010,330,t,a('C1.1',d=.2),z('C1.1',.1),50,540); fumetto(c,'Anch’io.',1230,215,1000,330,t,a('C1.2'),z('C1.2',.1),60); fumetto(c,'Anch’io!',620,215,770,330,t,a('C1.3'),z('C1.3',.1),60)
    scritta(c,'2 ORE SENZA LUCE',960,560,110,t,a('C1.0','due',-.1),a('C1.0','sparisce',0),G); scritta(c,'UNA CANDELA NUOVA A TESTA',960,1040,62,t,a('C1.0','candela',-.2),a('C1.0','raccontano',-.2),'#ffffff'); scritta(c,'ANCORA INTERA',960,1010,84,t,a('C1.5','intera',-.2),k=G)
# ================================================================= CASO 9
A9=[dict(cap='lunghi',capk='#2b2030',vest='righe',vk='#f2e6d0',v2='#3f6fb0',barba='pizzo',viso=(80,98),w=80,naso='a',cappello='fascia',ck='#d8452f',fase=.2),
    dict(cap='caschetto',capk='#b9b4c4',vest='cappotto',vk='#c2527a',v2='#fff6df',cappello='cloche',ck='#8c2f55',cf='#f4c542',ciglia=1,naso='l',w=84,fase=1.4),
    dict(cap='ciuffo',capk='#7a4a24',vest='maglia',vk='#e9a23a',viso=(82,96),w=92,gambe=235,busto=275,naso='g',fase=2.3)]
X9=[430,980,1500]
def bg9(c):
    grad(c,0,-100,0,700,[(0,'#f2a65a'),(1,'#fbe0b0')]); c.paint(); 
    c.rectangle(-240,60,2400,760); fs(c,'#d8b88c',10); 
    for x in(-60,250,1560,1860): c.rectangle(x-44,200,88,620); forma(c,'#efd6ae',9,24); c.rectangle(x-60,190,120,34); fs(c,'#f6e4c4',8); c.rectangle(x-60,786,120,34); fs(c,'#f6e4c4',8)
    c.rectangle(740,230,440,590); fs(c,'#5a3422',12); c.rectangle(772,262,376,560); fs(c,'#2a1c1e',8); alone(c,960,560,260,'#f0c46a',.6); rr(c,840,276,240,74,10); fs(c,'#2f9a58',8); txt(c,'USCITA',960,332,52,'#ffffff',f=ID)
    grad(c,0,820,0,1200,[(0,'#b9b2a6'),(1,'#8f897e')]); c.rectangle(-240,820,2500,500); c.fill(); c.move_to(-240,820); c.line_to(2300,820); st(c,9)
def tavola9(c,x,y,h,al=1):
    w=h*.62; c.rectangle(x-w/2,y-h,w,h); fs(c,'#c98a4e',9); c.save(); c.rectangle(x-w/2+20,y-h+20,w-40,h-40); c.clip(); c.translate(x,y-h*.53); c.scale(h/620,h/620); col(c,'#2f4a4a'); c.paint(); P=dict(cap='lunghi',capk='#3a261c',naso='p',viso=(78,96),pelle='#e6b993'); poly(c,[(-220,330),(-190,150,-110,110,0,106),(110,110,190,150,220,330)]); forma(c,'#7a2f3a',8); c.translate(0,-30); testa(c,P,1.,umore=1,bl=False); c.restore()
def caso9(c,t):
    i,p0,s,f=seg(9); gi=a('C1.8',d=-.2); tu=a('C1.7','tubo',-.3); va=a('C1.7','valigia',-.4)
    if t>gi: return gioconda(c,t,gi,f)
    K=[(i,960,540,1,0),(a('C1.6','queste',-.2),960,560,1.04,.5),(p0,960,570,1.09,8),(s,960,540,1.0,.1),(s+.25,X9[2],560,1.35,.5),(tu,X9[0]+30,520,1.35,.5),(va,X9[1],700,1.5,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('9',bg9,c); w=math.sin(t*7)
    for j,x in enumerate(X9):
        co=j==2 and t>s; b=abs(math.sin(t*4+j))*8 if t<s else 0; y=1000-b
        if j==0: P_(c,x,y,.9,A9[0],t,mani=((-104,-300),(110,-360)),gx=sguardo(t,0)[0],tien=tubo)
        if j==1: P_(c,x,y,.9,A9[1],t,mani=((-118,-160),(124,-150)),gx=sguardo(t,1)[0],tien=valigia)
        if j==2:
            ap=ease((t-s-.8)/.7) if co else 0
            P_(c,x,y,.88,A9[2],t,mani='dietro' if 0 else None,occ='g' if co else 'n',gx=sguardo(t,2)[0] if not co else 0,umore=0)
            c.save(); c.translate(x,y); c.scale(.88,.88); L=lerp(0,520,ap)
            if ap>0: tavola9(c,0,-16,583)
            c.save(); c.translate(L,0); c.rotate(.08*ap); c.rectangle(-190,-604,380,600); forma(c,'#ffffff',10,20); c.rectangle(-190,-604,380,150); fs(c,'#d8452f',9); txt(c,'OGGI',0,-500,100,'#ffffff',f=ID); txt(c,'PIZZA',0,-350,104,'#d8452f',f=ID); ell(c,0,-190,130,130); fs(c,'#e9a23a',8); ell(c,0,-190,104,104); fs(c,'#f7dc8a',5)
            for q in range(6): an=q*1.05; ell(c,math.cos(an)*62,-190+math.sin(an)*62,20,20); fs(c,'#d8452f',5)
            c.restore(); c.restore()
        (targa(c,x,1022,j+1,.86,co) if t<tu else None)
    if t>tu:
        if t<va: cerchio(c,X9[0]+118,560,130,t,tu+.35,r2=330,w=12)
        else: cerchio(c,X9[1]+118,1000-88,120,t,va+.35,w=12)
    c.restore()
    # la tavola rubata, in un riquadro, durante la domanda
    q0=a('C1.6','ritratto',-.2); q1=a('C1.6','queste',-.2)
    if q0<t<q1:
        q=back((t-q0)/.35); col(c,NOTTE,.92); c.paint(); c.save(); c.translate(960,980); c.scale(q,q); tavola9(c,0,-40,760); c.move_to(320,-790); c.line_to(320,-46); st(c,10,G); 
        for y in(-790,-46): c.move_to(296,y); c.line_to(344,y); st(c,10,G)
        txt(c,'1 metro e mezzo',370,-400,72,G,f=ID,al='l'); txt(c,'LEGNO',-300,-400,90,'#ffffff',f=ID,al='r'); c.restore()
    tag(c,9,t,i+.3); striscia(c,'CHI HA IL QUADRO?',t,a('C1.6','chi',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,3,t,s+.1,f)
    if p0<t<s: scritta(c,'LEGNO · alto 1 metro e mezzo',960,214,58,t,p0,k='#ffffff',kf=NOTTE)
    scritta(c,'IL LEGNO NON SI ARROTOLA',960,1010,76,t,a('C1.7','legno',-.1),va,G); scritta(c,'TROPPO PICCOLA',960,1010,76,t,a('C1.7','non',-.1,2),k=G)
def tubo(c,q):
    if q=='sopra': c.save(); c.translate(118,-360); c.rotate(.10); rr(c,-44,-380,88,760,20); forma(c,'#c9a06a',10,18); ell(c,0,-376,42,16); fs(c,'#8a6a3e',8); [ (c.rectangle(-44,y,88,26),fs(c,'#d8452f',6)) for y in(-260,240)]; c.restore(); ell(c,82,-352,24,22); fs(c,'#f1c29a',7)
def valigia(c,q):
    if q=='sopra': rr(c,52,-132,156,118,16); forma(c,'#7a4a2b',9,20); c.arc(130,-134,26,PI,2*PI); st(c,12); [ (c.rectangle(x,-132,16,118),fs(c,'#c98a4e',5)) for x in(78,166)]; ell(c,130,-156,22,18); fs(c,'#f1c29a',7)
def gioconda(c,t,g0,f):
    c.save(); metti_cam(c,cam([(g0,960,540,1,0),(g0+.02,960,540,1.08,6)],t)); sfondo('9g',lambda k:(stanza(k,'#3a5f5a','#8a6a4a','#22403c',3),alone(k,960,380,800,'#ffe9b0',.4)),c)
    q=ease((t-a('C1.8','no',-.1))/.6)
    c.save(); c.translate(620,470); cornice(c,0,0,380,554,36,'#d9a441',dentro='#efe3c8')
    # tela che si toglie: sotto c'e' il legno
    for y in range(-270,276,14): c.move_to(-186,y); c.line_to(186,y); col(c,'#cbbd9c'); c.set_line_width(3); c.stroke()
    for x in range(-182,186,14): c.move_to(x,-272); c.line_to(x,272); col(c,'#cbbd9c'); c.set_line_width(3); c.stroke()
    c.save(); c.rectangle(-190,-277,380*q,554); c.clip(); col(c,'#cf9a5c'); c.paint()
    for x in range(-176,190,30): c.move_to(x,-280); c.curve_to(x+16,-90,x-18,90,x+6,280); st(c,5,'#a8743c')
    ell(c,-60,-70,24,46); st(c,6,'#a8743c'); ell(c,-60,-70,10,22); st(c,5,'#a8743c'); c.restore(); c.rectangle(-190,-277,380,554); st(c,8)
    txt(c,'LEGNO' if q>.5 else 'TELA?',0,24,92,'#ffffff',f=ID,st=INK,sw=22); c.restore()
    c.restore(); tag(c,9,t,-9)
    scritta(c,'LA GIOCONDA',1330,360,96,t,a('C1.8','gioconda',-.1),k='#ffffff'); scritta(c,'TAVOLA DI PIOPPO',1330,500,72,t,a('C1.8','tavola',-.1),k=G,kf=NOTTE); scritta(c,'Parigi, Louvre',1330,610,60,t,a('C1.8','gioconda',.2),k='#ffffff')
# ================================================================= CASO 10
A10=[dict(cap='afro',capk='#2b1b16',pelle='#8a5535',vest='abito',vk='#e2464f',gonna=2,v2='#ffffff',ciglia=1,naso='p',w=80,orecchini='#f4c542',fase=.3),
     dict(cap='calvo',capk='#efeae0',vest='giacca',vk='#4a6b5d',v2='#ffffff',cravatta='#c98a2e',baffi='folti',bafk='#efeae0',viso=(82,104),w=84,naso='l',occhiali='stanghe',fase=1.7),
     dict(cap='ricci',capk='#c4562c',vest='righe',vk='#ffffff',v2='#2f8f8a',viso=(80,88),w=72,busto=205,gambe=160,naso='a',fase=2.9)]
X10=[380,960,1540]; F10=['«Non sono stata io»','«È stato il ragazzo»','«Non sono stato io»']; R10=['C2.1','C2.2','C2.3']; NO10=['LA DONNA','IL VECCHIO','IL RAGAZZO']
def bg10(c):
    grad(c,0,0,0,1080,[(0,'#f6cf5a'),(1,'#eeb53a')]); c.paint(); c.save(); c.translate(960,900)
    for q in range(24): c.move_to(0,0); c.arc(0,0,2000,q*PI/12,q*PI/12+PI/24); c.close_path(); col(c,'#ffffff',.14); c.fill()
    c.restore(); ell(c,960,1130,1500,230); fs(c,'#d9902e',10)
def caso10(c,t):
    i,p0,s,f=seg(10); H1=a('C2.5','ragazzo',-.3); H2=a('C2.6',d=-.1); H3=a('C2.7',d=-.1); fin=a('C2.8',d=-.15)
    # ipotesi in prova: ladro -> verita' delle frasi
    ip=None
    if H1<=t<H2: ip=(2,[1,1,0],[a('C2.5','donna',-.15),a('C2.5','vecchio',-.1),1e9 if 0 else a('C2.5','donna',.7)])
    elif H2<=t<H3: ip=(1,[1,0,1],[a('C2.6','donna',-.15),a('C2.6','ragazzo',.6),a('C2.6','ragazzo',-.1)])
    elif t>=H3: ip=(0,[0,0,1],[a('C2.7','lei',-.15),a('C2.7','vecchio',-.1),a('C2.7','ragazzo',-.1)])
    if t>fin: return dieci(c,t,fin,f)
    c.save(); metti_cam(c,cam([(i,960,540,1,0),(R['C2.4']['t0'],960,540,1,.1),(p0,960,550,1.03,14),(s,960,540,1,.3)],t)); sfondo('10',bg10,c)
    for j,x in enumerate(X10):
        l=ip and ip[0]==j; pr=t>a('C2.7','presa',-.1) and j==0
        P_(c,x,1000,.74,A10[j],t,b=parla(t,R10[j]),gx=sguardo(t,j)[0],umore=(-1 if pr else 0),occ='g' if pr else 'n',mani=((-110,-420),(110,-420)) if pr else None,ditini=bool(pr))
        if l: 
            q=back((t-max(H1 if j==2 else H2 if j==1 else H3,0))/.3); c.save(); c.translate(x,1000-.74*245); c.rotate(-.1); c.scale(q,q); rr(c,-124,-40,248,80,14); fs(c,ROS,8); txt(c,'LADRA!' if j==0 and pr else 'LADRA?' if j==0 else 'LADRO?',0,20,54,'#ffffff',f=ID); c.restore()
        targa(c,x,1016,j+1,.86,bool(pr))
        # cartello con la frase
        t0=a(R10[j],d=-.1)
        if t>t0:
            q=back((t-t0)/.3); c.save(); c.translate(x,300); c.scale(q,q); rr(c,-270,-74,540,148,24); fs(c,CREMA,9); poly(c,[(-24,70),(26,70),(0,116)]); fs(c,CREMA,0); c.move_to(-24,74); c.line_to(0,116); c.line_to(26,74); st(c,8); testo(c,F10[j],0,18,48,INK,maxw=500)
            c.restore()
            if ip and t>ip[2][j]:
                q=back((t-ip[2][j])/.25); v=ip[1][j]; c.save(); c.translate(x+190,226); c.rotate(-.08); c.scale(q,q); T='VERO' if v else 'FALSO'; font(c,ID,52); w=wid(c,T); rr(c,-w/2-22,-38,w+44,76,14); fs(c,VER if v else ROS,8); txt(c,T,0,19,52,'#ffffff',f=ID); c.restore()
    c.restore(); tag(c,10,t,i+.3)
    striscia(c,'UNA SOLA FRASE È VERA',t,a('C2.4','una',-.1),t1=H1,y=92); timer(c,t,p0,s)
    va1=a('C2.5','non',-.1); va2=a('C2.6','non',-.1)
    if va1<t<H2+.05 or va2<t<H3: scritta(c,'2 VERE: NON VA',960,118,72,t,va1 if t<H2 else va2,k='#ffffff',kf='#c8322e')
    if t>a('C2.7','ragazzo',.1): numero_giusto(c,1,t,a('C2.7','ragazzo',.1),f)
    if t<a('C2.4') and t>a('C2.0','ladro',-.1): scritta(c,'IL LADRO È UNO SOLO',960,120,72,t,a('C2.0','ladro',-.1),k='#ffffff')
_IMG={}
def im(f,c=None,x=0,y=0):
    if f not in _IMG: _IMG[f]=C.ImageSurface.create_from_png(f)
    if c: c.set_source_surface(_IMG[f],x,y); c.paint()
    return _IMG[f]
def png(c,n,x,y,h,spec=1):
    if n not in _IMG: _IMG[n]=C.ImageSurface.create_from_png('ritagli/'+n+'.png')
    S=_IMG[n]; k=h/S.get_height(); c.save(); c.translate(x,y-h); c.scale(k*spec,k); c.translate(-S.get_width()/2,0); c.set_source_surface(S,0,0); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
def dieci(c,t,g0,f):
    e=t-g0; sfondo('10b',lambda k:(stanza(k,'#2f4f8a','#a9764a','#1c3260',1),alone(k,960,300,900,'#ffe9b0',.35)),c)
    for n,x,h in(('ada',430,690),('tobia',700,690),('spacco',980,440)):
        q=back((e-.1-(x-430)/1500)/.4); ombra_t(c,x,960,120); png(c,n,x,960+(1-q)*300,h); txt(c,n.upper(),x,1035,46,G,f=ID,st=NOTTE,sw=12)
    scritta(c,'LA NOSTRA SQUADRA DI DETECTIVE',720,130,54,t,g0+.3,k='#ffffff',kf=NOTTE)
    c.save(); c.translate(1470,430); q=back((e-.2)/.4); c.scale(q,q); rr(c,-330,-210,660,470,30); fs(c,CREMA,12); txt(c,'SIAMO A',0,-110,64,INK,f=ID); txt(c,'10',0,110,250,'#d8452f',f=ID); txt(c,'QUANTI NE AVETE PRESI?',0,206,46,INK,f=ID); c.restore()
    q0=a('C2.8','capo',-.3)
    if t>q0: q=back((t-q0)/.35); col(c,NOTTE,cl(q)); c.paint(); alone(c,960,500,800,'#6a66b0',.5); sagoma(c,960,1080,1.25*q,t); scritta(c,'IL CAPO: L’AVETE VISTO?',960,170,84,t,q0+.1,k=G)
def sagoma(c,x,y,s,t):
    """l'ombra generica del capo: nessun dettaglio, per non svelarlo"""
    if s<.05: return
    c.save(); c.translate(x,y); c.scale(s,s); poly(c,[(-230,0),(-220,-190,-110,-230,-50,-240),(-60,-270),(-130,-330,-110,-500,0,-500),(110,-500,130,-330,60,-270),(50,-240),(110,-230,220,-190,230,0)]); fs(c,'#05040d',10,'#4a4870'); txt(c,'?',0,-320,190,G,f=ID); c.restore()
# ================================================================= CASO 11
A11=[dict(cap='code',capk='#7a3f22',fiocco='#4aa3c7',vest='abito',vk='#3f9c8f',gonna=1,v2='#ffffff',ciglia=1,naso='p',w=82,viso=(82,92),fase=.1),
     dict(cap='corti',capk='#55402e',vest='camicia',vk='#f0f0f5',v2='#ffffff',cappello='cuoco',ck='#ffffff',baffi='fini',viso=(94,92),w=112,naso='g',busto=220,fase=1.6),
     dict(cap='riga',capk='#c9b27a',vest='giacca',vk='#8a3f6e',v2='#f2c6d6',cravatta='#2b2030',viso=(78,104),w=80,naso='l',occhiali='stanghe',fase=2.5)]
X11=[330,850,1370]; DX=268
def schiena(c,P,ogg):
    g=P.get('gambe',170); T=P.get('busto',235); W_=P.get('w',88); yb=-g; ys=yb-T; w,h=P.get('viso',(84,98)); vk=P['vk']; sk=P.get('pelle','#f1c29a'); gon=P.get('gonna'); lar=W_+(34 if gon else 0); fo=-74 if gon else yb+8
    if not gon:
        for q in(-1,1): c.move_to(q*W_*.44,yb-20); c.line_to(q*W_*.44,-10); st(c,54); c.move_to(q*W_*.44,yb-20); c.line_to(q*W_*.44,-10); st(c,40,'#34507a')
    rr(c,-26,ys-40,52,70,16); fs(c,scuro(sk,.12),7)
    poly(c,[(-lar,fo),(-W_-6,yb-60,-W_-14,ys+60,-W_+4,ys+34),(-W_+18,ys+8,-46,ys+4,-30,ys),(30,ys),(46,ys+4,W_-18,ys+8,W_-4,ys+34),(W_+14,ys+60,W_+6,yb-60,lar,fo),(-lar,fo)]); forma(c,vk,9,22)
    if P['vest']=='camicia': 
        for q in(-1,1): c.move_to(q*60,ys+10); c.line_to(0,ys+T*.75); st(c,12); 
        for q in(-1,1): c.move_to(q*60,ys+10); c.line_to(0,ys+T*.75); st(c,5,'#ffffff')
    HY=ys-40-h*.72; c.save(); c.translate(0,HY)
    for q in(-1,1): ell(c,q*(w+4),8,20,25); fs(c,sk,7)
    k=P['capk']; poly(c,[(-w-4,10),(-w-14,-h-30,w+14,-h-30,w+4,10),(w,h*.7,w*.5,h*.86,0,h*.86),(-w*.5,h*.86,-w,h*.7,-w-4,10)]); fs(c,k,8)
    if P.get('cap')=='code':
        for q in(-1,1): ell(c,q*(w+30),18,30,54,q*-.25); fs(c,k,8); ell(c,q*(w+14),-26,11,11); fs(c,P['fiocco'],6)
    cappello(c,P,w,h) if P.get('cappello')=='cuoco' else None; c.restore()
    if ogg=='fiori':
        c.save(); c.translate(6,yb-90); c.rotate(.35); poly(c,[(-52,-46),(52,-46),(12,90),(-12,90)]); fs(c,'#ffffff',8)
        for x,y,k in((-38,-64,'#e2464f'),(0,-86,G),(38,-62,'#e2464f'),(-14,-42,'#ff8fb0'),(20,-40,'#ff8fb0')): ell(c,x,y,28,28); fs(c,k,7); ell(c,x,y,9,9); fs(c,'#8a3f2a',0)
        c.restore()
    if ogg=='panino':
        c.save(); c.translate(0,yb-92); poly(c,[(-100,-6),(-96,-74,96,-74,100,-6)]); forma(c,'#e0a050',8,10); c.rectangle(-104,-8,208,18); fs(c,'#6fbf5a',7); c.rectangle(-98,10,196,16); fs(c,'#e2464f',7); poly(c,[(-98,26),(98,26),(92,66,-92,66,-98,26)]); forma(c,'#e0a050',8,10); c.restore()
    if ogg=='statuetta':
        c.save(); c.translate(0,yb-60); statuetta(c); c.restore()
    for q in(-1,1): braccio(c,q*(W_-16),ys+44,q*30,yb-40,P.get('maniche',vk),sk,36,q,30)
def statuetta(c): rr(c,-44,30,88,30,6); fs(c,'#8a5a1e',8); poly(c,[(-34,32),(-46,-60,-30,-92,0,-92),(30,-92,46,-60,34,32)]); forma(c,G,8,12); ell(c,0,-122,34,36); forma(c,G,8,10); c.move_to(-34,-60); c.line_to(-66,-110); st(c,24); c.move_to(-34,-60); c.line_to(-66,-110); st(c,11,G); c.move_to(34,-60); c.line_to(66,-110); st(c,24); c.move_to(34,-60); c.line_to(66,-110); st(c,11,G)
OG=['fiori','panino','statuetta']
def bg11(c):
    stanza(c,'#c0607a','#8f6a9a','#7a3550',2,y=830)
    c.rectangle(430,186,1330,560); fs(c,'#d9a441',14); c.rectangle(452,208,1286,516); st(c,6,'#8a5a1e')
    for x in(430,1760):
        for y in(186,746): ell(c,x,y,34,34); fs(c,'#e9bd5a',9)
def specchio(c):
    c.save(); c.rectangle(470,226,1250,480); c.clip(); grad(c,470,226,1720,706,[(0,'#a9c9d8'),(1,'#d5e6ee')]); c.paint(); c.rectangle(470,560,1250,200); col(c,'#a58ab0'); c.fill(); c.move_to(470,560); c.line_to(1720,560); st(c,6,'#7a6a90')
def caso11(c,t):
    i,p0,s,f=seg(11); fi=a('C3.1','fiori',-.6); pa=a('C3.1','panino',-.6); sp=a('C3.1','specchio',-.5)
    K=[(i,960,540,1,0),(i+.4,900,560,1.16,6),(a('C3.0','ma',-.2),960,540,1,.7),(p0,985,530,1.05,10),(s,960,540,1.0,.1),(s+.25,X11[2]+120,560,1.5,.5),(sp,1095,470,1.25,.5),(fi,X11[0]+DX,500,1.9,.45),(pa,X11[1]+DX,500,1.9,.45)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('11',bg11,c); specchio(c)
    # il capo, riflesso in fondo
    u=(t-(p0+3.0))/4.4
    if 0<u<1: capo(c,lerp(440,1760,u),640,.50,t,1)
    for j,x in enumerate(X11): c.save(); c.translate(x+DX,830); c.scale(.66,.66); schiena(c,A11[j],OG[j]); c.restore()
    for q in(0,1,2): c.move_to(520+q*430,706); c.line_to(680+q*430,226); st(c,26-q*6,'#ffffff') if 0 else c.new_path()
    poly(c,[(500,706),(640,226),(700,226),(560,706)]); col(c,'#ffffff',.16); c.fill(); poly(c,[(1480,706),(1620,226),(1650,226),(1510,706)]); col(c,'#ffffff',.14); c.fill()
    c.restore(); c.rectangle(470,226,1250,480); st(c,10)
    for j,x in enumerate(X11):
        co=j==2 and t>s; P_(c,x,1010,.88,A11[j],t,mani='dietro',gx=sguardo(t,j)[0] if not co else 0,occ='g' if co else 'n',umore=[1,0,0][j] if not co else -1,b=0); targa(c,x,1022,j+1,.84,co)
    if t>s:
        if t<fi: cerchio(c,X11[2]+DX,830-.66*230,96,t,s+.5)
        elif t<pa: cerchio(c,X11[0]+DX,830-.66*262,84,t,fi+.3,VER,w=9)
        else: cerchio(c,X11[1]+DX,830-.66*262,84,t,pa+.3,VER,w=9)
    c.restore()
    tag(c,11,t,i+.3); striscia(c,'CHI HA LA STATUETTA?',t,a('C3.0','chi',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,3,t,s+.1,f)
    if a('C3.0','statuetta',-.2)<t<a('C3.0','ma',-.1): q=back((t-a('C3.0','statuetta',-.2))/.3); c.save(); c.translate(960,470); c.scale(q,q); ell(c,0,0,230,230); fs(c,CREMA,14); c.scale(1.7,1.7); c.translate(0,40); statuetta(c); c.restore()
    scritta(c,'LO SPECCHIO!',960,1020,84,t,a('C3.1','specchio',-.1),fi,G)
# ================================================================= CASO 12
IR=['#d93a3a','#ef8a2f','#f6d23c','#4fae57','#3f7fd0','#7a4fb0']
def quadro12(c,j,x,y):
    w,h=470,380; cornice(c,x,y,w,h,30,['#d9a441','#b97b3a','#e0b04a'][j]); c.save(); c.rectangle(x-w/2+4,y-h/2+4,w-8,h-8); c.clip(); c.translate(x,y)
    grad(c,0,-h/2,0,h/2,[(0,['#8fa8c4','#9ab4c9','#a7b0c9'][j]),(1,'#dfe8ec')]); c.paint()
    for dx in(-150,120): 
        for q in(-40,0,40): ell(c,dx+q,-150+abs(q)*.2,44,30); col(c,'#ffffff',.75); c.fill()
    L=IR if j!=0 else IR[::-1]
    for q,k in enumerate(L): c.new_sub_path(); c.arc([0,10,-10][j],150,216-q*19,PI,2*PI); col(c,k); c.set_line_width(20); c.stroke()
    if j==0: c.rectangle(-240,70,480,200); fs(c,'#4a94b8',7); [ (c.move_to(-220+q*90,110+(q%2)*24),c.line_to(-180+q*90,110+(q%2)*24),st(c,6,'#d5effa')) for q in range(6)]; poly(c,[(60,96),(170,96),(150,130),(80,130)]); fs(c,'#8c3d2e',7); poly(c,[(112,90),(112,10),(166,84)]); fs(c,'#ffffff',6)
    if j==1: poly(c,[(-250,90),(-120,30,40,120,250,60),(250,240),(-250,240)]); fs(c,'#7cb866',7); c.rectangle(-150,0,60,90); fs(c,'#e9d5b0',7); poly(c,[(-162,2),(-120,-40),(-78,2)]); fs(c,'#a8452e',7); [ (c.move_to(-120,-6),c.line_to(-120+math.cos(an)*76,-6+math.sin(an)*76),st(c,10)) for an in(.5,2.07,3.64,5.21)]
    if j==2: poly(c,[(-250,150),(-150,0),(-80,90),(20,-10),(120,100),(190,30),(260,150),(260,240),(-250,240)]); fs(c,'#7f8fb5',7); poly(c,[(-150,0),(-182,48),(-150,40),(-122,48)]); fs(c,'#ffffff',5); poly(c,[(20,-10),(-14,34),(20,28),(56,40)]); fs(c,'#ffffff',5); poly(c,[(-250,160),(0,110,100,190,260,140),(260,240),(-250,240)]); fs(c,'#5a9a6a',7)
    c.restore(); c.rectangle(x-w/2,y-h/2,w,h); st(c,8)
X12=[350,960,1570]
def caso12(c,t):
    i,p0,s,f=seg(12)
    K=[(i,960,540,1,0),(p0,960,520,1.05,9),(s,960,540,1,.1),(s+.25,X12[0],400,1.8,.5),(a('C3.3','rosso',-.6),X12[1],400,1.8,.5),(a('C3.3','lui',-.2),X12[0],400,1.9,.5),(a('C3.3','prossima',-.3),960,540,1,.6)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('12',lambda k:(stanza(k,'#7fa6b8','#b58a5e','#4f7485',3),[alone(k,x,300,420,'#ffffff',.35) for x in X12]),c)
    for j,x in enumerate(X12): quadro12(c,j,x,430); targa(c,x,740,j+1,1,j==0 and t>s)
    if t>s:
        A,B=a('C3.3','rosso',-.1),a('C3.3','viola',-.1); L=a('C3.3','lui',0)
        if A<t<L: freccia(c,X12[1]+205,268,X12[1]+92,352,'ROSSO','#d93a3a',t,A,lx=10,ly=-4); 
        if B<t<L: freccia(c,X12[1]+10,640,X12[1]+10,440+20,'VIOLA','#7a4fb0',t,B,lx=0,ly=46)
        if t>L: cerchio(c,X12[0],430,250,t,L,r2=170,w=10)
    c.restore()
    scritta(c,'IN QUELLO DOPPIO, IL SECONDO ARCO È AL CONTRARIO',960,1000,54,t,a('C3.3','prossima',-.1),k='#ffffff',kf=NOTTE)
    tag(c,12,t,i+.3); striscia(c,'QUALE È SBAGLIATO?',t,a('C3.2','qual',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,1,t,s+.1,f)
def freccia(c,x0,y0,x1,y1,T,k,t,t0,lx=0,ly=-16):
    q=ease((t-t0)/.3); x,y=lerp(x0,x1,q),lerp(y0,y1,q); an=math.atan2(y1-y0,x1-x0)
    for w,h in((20,INK),(10,k)): c.move_to(x0,y0); c.line_to(x,y); st(c,w,h); c.move_to(x-math.cos(an-.6)*34,y-math.sin(an-.6)*34); c.line_to(x,y); c.line_to(x-math.cos(an+.6)*34,y-math.sin(an+.6)*34); st(c,w,h)
    txt(c,T,x0+lx,y0+ly,44,'#ffffff',f=ID,st=k,sw=14)
# ================================================================= CASO 13
X13=[360,960,1560]
def biglietto(c,j,x,y,s=1,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); K=['#f2dfb0','#e9c9b5','#cfe0d0'][j]
    c.rectangle(-246,-156,510,330); col(c,'#0b0820',.3); c.fill()
    poly(c,[(-256,-166),(256,-166),(256,-30),(228,-30,228,30,256,30),(256,166),(-256,166),(-256,30),(-228,30,-228,-30,-256,-30)]); fs(c,K,9)
    c.rectangle(-216,-146,432,58); fs(c,['#8c3d2e','#33507a','#3f7a55'][j],6); txt(c,'BIGLIETTO · 2ª CLASSE',0,-104,34,'#ffffff',f=ID)
    txt(c,['FIRENZE – ROMA','TORINO – GENOVA','MILANO – VERONA'][j],0,-40,40,INK,f='Fraunces')
    txt(c,['29 FEB 1960','31 APR 1958','30 NOV 1962'][j],0,50,66,'#b3262e',f=ID); c.move_to(-200,76); c.line_to(200,76); st(c,4)
    txt(c,['N. 04718','N. 22906','N. 31547'][j],-200,122,30,INK,al='l'); ell(c,176,114,24,24); fs(c,'#6e4526',7); c.restore()
def bg13(c):
    grad(c,0,0,1920,1080,[(0,'#8a5a36'),(1,'#5f3a22')]); c.paint(); r=random.Random(3)
    for y in range(-2,9): c.move_to(-240,y*150); c.curve_to(400,y*150+14,1200,y*150-14,2200,y*150+6); st(c,6,'#4a2b18')
    for q in range(50): x,y=r.uniform(-200,2000),r.uniform(-100,1180); c.move_to(x,y); c.curve_to(x+60,y+6,x+120,y-6,x+190,y); st(c,3,'#6e4526')
    alone(c,960,460,900,'#ffd890',.35)
def calendario(c,t,g0):
    e=t-g0; sfondo('13c',lambda k:(stanza(k,'#33507a','#8a6a4a','#1d2f4d',2),alone(k,960,400,900,'#ffe9b0',.35)),c)
    c.save(); c.translate(760,520); q=back(e/.4); c.scale(q,q); c.rotate(-.02); c.rectangle(-430,-390,880,800); col(c,'#0b0820',.35); c.fill(); c.rectangle(-440,-400,880,800); fs(c,'#f7ecd2',11); c.rectangle(-440,-400,880,150); fs(c,'#33507a',9); txt(c,'FEBBRAIO 1712',0,-298,84,'#ffffff',f='Fraunces')
    for d in range(1,31):
        x=-360+((d-1)%7)*120; y=-190+((d-1)//7)*118
        if d==30:
            p=back((t-a('D1.3','trenta',-.1))/.3) if t>a('D1.3','trenta',-.1) else .02; ell(c,x,y,62*p,62*p); fs(c,ROS,8) if p>.05 else c.new_path()
            if p<=.05: continue
        txt(c,str(d),x,y+20,58,'#ffffff' if d==30 else INK,f=ID)
    c.restore()
    c.save(); c.translate(1480,420); q=back((t-a('D1.3','svezia',-.1))/.35) if t>a('D1.3','svezia',-.1) else 0
    if q>.05: c.scale(q,q); c.rectangle(-220,-140,440,280); fs(c,'#1f6ab0',11); c.rectangle(-100,-136,56,272); col(c,'#fdcb2e'); c.fill(); c.rectangle(-216,-28,432,56); col(c,'#fdcb2e'); c.fill(); txt(c,'SVEZIA',0,230,84,'#ffffff',f=ID,st=INK,sw=18)
    c.restore(); tag(c,13,t,-9)
def caso13(c,t):
    i,p0,s,f=seg(13); g0=a('D1.3',d=-.2); bi=a('D1.2',d=-.15)
    if t>g0: return calendario(c,t,g0)
    K=[(i,960,540,1,0),(p0,960,530,1.05,10),(s,960,540,1,.1),(s+.2,X13[1],480,1.9,.5),(bi,X13[0],480,1.9,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('13',bg13,c)
    for j,x in enumerate(X13): q=back((t-i-.3-j*.12)/.4); biglietto(c,j,x,470+(1-q)*-500,1.06,(-.04,.02,.05)[j]) if q>0 else 0; (targa(c,x,760,j+1,1) if t<s+.2 else None)
    if t>s: cerchio(c,X13[1 if t<bi else 0]+(0 if t<bi else -2),470+28,268,t,(a('D1.1','trentuno',-.1) if t<bi else bi+.4),ROS if t<bi else VER,r2=70,w=9)
    c.restore()
    tag(c,13,t,i+.3); striscia(c,'QUALE BIGLIETTO È FALSO?',t,a('D1.0','uno',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,2,t,s+.1,bi)
    scritta(c,'APRILE HA 30 GIORNI',960,1000,84,t,a('D1.1','aprile',-.1,2),bi,G); scritta(c,'1960: ANNO BISESTILE',960,1000,80,t,a('D1.2','millenovecentosessanta',-.1),k='#ffffff')
# ================================================================= CASO 14
A14=[dict(cap='caschetto',capk='#5a4a8a',vest='abito',gonna=1,vk='#a8343c',v2='#fff6df',collana='#ffffff',orecchini='#ffffff',ciglia=1,naso='l',occhiali='stanghe',ok='#e9a23a',w=84,viso=(80,100),fase=.2),
     dict(cap='calvo',capk='#bdb6aa',vest='cappotto',vk='#6b5a45',v2='#efe6d2',barba='piena',barbak='#bdb6aa',viso=(88,96),w=98,naso='g',cappello='basco',ck='#4a3b6b',fase=1.3),
     dict(cap='afro',capk='#3a2320',pelle='#a9693f',vest='camicia',vk='#5fa0b0',v2='#ffffff',grembiule=None,viso=(78,94),w=76,naso='a',fase=2.4)]
X14=[400,960,1520]; PG=[(47,48),(22,23),(104,105)]; R14=['D2.1','D2.2','D2.3']
def bg14(c):
    grad(c,0,0,0,830,[(0,'#3a2430'),(1,'#5a3a3a')]); c.paint(); r=random.Random(8); KB=('#c8454f','#e9b44c','#3f9c8f','#7a5bb0','#e87f4a','#dfe6f5','#4f7fd0')
    for y in(-60,150,360,570):
        c.rectangle(-240,y,2400,192); fs(c,'#2a181c',0); x=-230
        while x<2150:
            w=r.uniform(26,54); h=r.uniform(116,176); rr(c,x,y+190-h,w,h,5); fs(c,scuro(r.choice(KB),.38),5); x+=w+3
            if r.random()<.05: x+=60
        c.rectangle(-240,y+190,2400,24); fs(c,'#8a5a36',8)
    for x in(-20,680,1240,1960): c.rectangle(x-18,-140,36,940); fs(c,'#8a5a36',8)
    grad(c,0,786,0,1200,[(0,'#7a4a34'),(1,'#5a3424')]); c.rectangle(-240,790,2400,500); c.fill(); c.move_to(-240,790); c.line_to(2200,790); st(c,10); alone(c,960,360,1000,'#ffd890',.28)
def libro_in_mano(k):
    def f(c,q):
        if q=='sopra': poly(c,[(-96,-262),(0,-244),(96,-262),(96,-150),(0,-132),(-96,-150)]); fs(c,k,8); c.move_to(0,-242); c.line_to(0,-134); st(c,7); [ (ell(c,x,-198,24,22),fs(c,'#f1c29a' if k!='#3f7a55' else '#a9693f',7)) for x in(-98,98)]
    return f
def librone(c,t,t0,fo):
    """fo: 0..1 il foglio si gira: davanti 47, dietro 48"""
    c.save(); c.translate(960,560); q=back((t-t0)/.35); c.scale(q,q)
    poly(c,[(-640,-300),(640,-300),(660,330),(-660,330)]); fs(c,'#8c2f45',14)
    def pag(s,n,T=1,k=1.):   # s=-1 sinistra, +1 destra
        k=max(k,.012); c.save(); c.scale(s*k,1); poly(c,[(0,-270),(200,-310,460,-300,610,-280),(610,290),(460,270,200,262,0,300)]); c.restore(); fs(c,'#fbf4e2',9)
        if abs(k)>.3:
            c.save(); c.translate(s*305*k,0); c.scale(abs(k),1)
            for y in range(7): c.move_to(-220,-200+y*46); c.line_to(220-(60 if y%3==2 else 0),-200+y*46); st(c,7,'#d5c9ae')
            txt(c,str(n),0,236,130,'#b3262e' if n in(47,48) else '#8b8678',f=ID); c.restore()
    pag(-1,46); pag(1,49)
    if fo<.5: pag(1,47,k=math.cos(fo*PI))
    else: pag(-1,48,k=-math.cos(fo*PI))
    c.restore()
def caso14(c,t):
    i,p0,s,f=seg(14); lb=a('D2.5','prendete',-.2)
    K=[(i,960,540,1,0)]+[(a(R14[j],d=-.12),X14[j],520,1.45,0) for j in range(3)]+[(a('D2.4',d=-.1),960,540,1,0),(p0,960,550,1.05,14),(s,960,540,1,.1),(s+.2,X14[0],470,1.5,.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('14',bg14,c)
    for j,x in enumerate(X14):
        co=j==0 and t>s; P_(c,x,1010,.86,A14[j],t,mani=((-98,-198),(98,-198)),tien=libro_in_mano(['#33507a','#8c3d2e','#3f7a55'][j]),b=parla(t,R14[j]),occ='g' if co else 'n',umore=-1 if co else 0,gx=sguardo(t,j)[0] if not co else 0); targa(c,x,1024,j+1,.84,co)
        if a(R14[j],'pagina',-.1)<t<z(R14[j],.05) or t>a('D2.4',d=-.1):
            t0=a(R14[j],'pagina',-.1); fumetto(c,f'pagine {PG[j][0]} e {PG[j][1]}',x+(30 if j==0 else 0),262,x,356,t,t0 if t<a('D2.4',d=-.1) else a('D2.4',d=-.4),lb,54,520)
    c.restore()
    if t>lb:
        col(c,NOTTE,.82*ease((t-lb)/.3)); c.paint(); u=t-a('D2.5','davanti',-.35); fo=ease(u/1.1) if u>0 else 0
        g2=a('D2.5','mezzo',-.2)
        if t>g2: fo=.5+.5*math.cos((t-g2)*2.2) 
        librone(c,t,lb,cl(fo,.0,1))
        scritta(c,'47 E 48: LO STESSO FOGLIO',960,1010,80,t,a('D2.5','stesso',-.2),k=G)
    tag(c,14,t,i+.3); striscia(c,'CHI SI È INVENTATO TUTTO?',t,a('D2.4',d=-.05),t1=s); timer(c,t,p0,s); numero_giusto(c,1,t,s+.1,f)
    if t<a('D2.1') and t>a('D2.0','lettera',-.2): scritta(c,'UNA LETTERA ANTICA DENTRO UN LIBRO',980,120,56,t,a('D2.0','lettera',-.2),k='#ffffff')
# ================================================================= CASO 15
A15=[dict(cap='ciuffo',capk='#ff7fb4',vest='abito',vk='#f2c230',gonna=2,calze='#e2464f',v2='#2b2030',occhiali='stanghe',ok='#e2464f',ciglia=1,naso='g',viso=(96,88),w=112,busto=200,gambe=165,orecchini='#2f8f8a',collana='#e2464f',fase=.4),
     dict(cap='calvo',capk='#3a2a20',vest='maglia',vk='#20405a',v2='#e2464f',pelle='#c98a5e',barba='piena',barbak='#1d1a2b',viso=(100,98),w=128,busto=250,gambe=180,naso='g',orecchini=G,fase=1.5),CAPO]
X15=[420,960,1500]; R15=['D3.1','D3.2','D3.3']
def bg15(c):
    grad(c,0,-100,0,820,[(0,'#0f1636'),(1,'#33407a')]); c.paint(); rr_=random.Random(6)
    for q in range(90): ell(c,rr_.uniform(-230,2150),rr_.uniform(-130,420),*(2*[rr_.uniform(1.5,4)])); col(c,'#f7efc0',.8); c.fill()
    alone(c,90,150,220,'#f7efc0',.4); ell(c,90,150,58,58); col(c,'#f7efc0'); c.fill()
    # facciata del museo
    c.rectangle(210,40,1500,780); fs(c,'#8d86a8',12); poly(c,[(150,46),(960,-150),(1770,46)]); fs(c,'#a29bbd',12)
    for y in range(110,800,70):
        c.move_to(216,y); c.line_to(1704,y); st(c,3,'#776f96')
    for x in(270,440,1390,1560): c.rectangle(x,110,90,700); forma(c,'#b7b0cf',10,26); c.rectangle(x-14,96,118,30); fs(c,'#c9c3dc',8); c.rectangle(x-14,786,118,30); fs(c,'#c9c3dc',8)
    rr(c,660,50,600,86,12); fs(c,CREMA,9); txt(c,'MUSEO',960,118,70,INK,f=ID)
    c.rectangle(590,170,740,650); fs(c,'#5a3422',12)
    c.rectangle(615,195,340,622); forma(c,'#7a4426',10,0); c.rectangle(965,195,340,622); forma(c,'#7a4426',10,0)
    for x in(650,1000):
        for y,h in((230,230),(500,280)): rr(c,x,y,270,h,8); st(c,8,'#4a2714')
    ell(c,928,510,16,16); fs(c,G,7); ell(c,992,510,16,16); fs(c,G,7)
    for x in(560,1360): alone(c,x,300,260,'#ffd890',.55); rr(c,x-24,262,48,70,10); fs(c,'#ffe9a8',8)
    grad(c,0,820,0,1220,[(0,'#5a5f86'),(1,'#3b3f63')]); c.rectangle(-240,820,2500,500); c.fill(); c.move_to(-240,820); c.line_to(2260,820); st(c,10)
    for j,q in enumerate((60,140,240)): c.move_to(-240,820+q); c.line_to(2260,820+q); st(c,4,'#444968')
    for i in range(-12,13): c.move_to(960+i*160,824); c.line_to(960+i*300,1220); st(c,4,'#444968')
def mini(c,n,t,x,y,w,cx,cy,zz):
    """rivede una scena dentro un riquadro"""
    h=w*9/16; c.save(); rr(c,x-w/2-10,y-h/2-10,w+20,h+20,18); col(c,G); c.fill(); c.rectangle(x-w/2,y-h/2,w,h); c.clip(); c.translate(x-w/2,y-h/2); c.scale(w/W,w/W); FILM[n](c,t,(cx,cy,zz)); c.restore()
def f6(c,t,k):
    metti_cam(c,k); sfondo('6',bg6,c); u=.34+.04*math.sin(t); capo(c,1300+10*math.sin(t*2),960,.86,t,-1); siepe_e_prato(c); cerchio(c,1300,430,190,99,0,ROS,w=22)
def f8(c,t,k):
    metti_cam(c,k); sfondo('8',bg8,c); xd=X8[2]+206; c.save(); c.rectangle(xd-74,320,148,480); c.clip(); capo(c,xd+8,812,.66,t,-1,passo=0); c.restore(); cerchio(c,xd,430,150,99,0,ROS,w=16)
def f11(c,t,k):
    metti_cam(c,k); sfondo('11',bg11,c); specchio(c); capo(c,1000,640,.5,t,1); c.restore(); cerchio(c,1000,360,120,99,0,ROS,w=14)
FILM={6:f6,8:f8,11:f11}
def caso15(c,t):
    i,p0,s,f=seg(15); r1=a('D3.5','caso',-.3); bo=a('D3.6',d=-.15)
    K=[(i,960,540,1,0),(i+.4,960,480,1.22,4.2)]+[(a(R15[j],d=-.12),X15[j],500,1.5,0) for j in range(3)]+[(a('D3.4',d=-.1),960,540,1,0),(p0,960,550,1.06,10),(s,960,540,1,.1),(s+.2,X15[2],480,1.6,.5)]
    if t>=bo: K=[(bo,X15[2],470,1.7,0),(bo+.05,X15[2],450,1.95,3.5)]
    c.save(); metti_cam(c,cam(K,t)); sfondo('15',bg15,c)
    for j,x in enumerate(X15):
        co=j==2 and t>s; m=None
        if co and t>=bo: m=((-150,-180),(118,-620+10*math.sin(t*3)))
        P_(c,x,1000,.9,A15[j],t,mani=m,b=max(parla(t,R15[j]),parla(t,'D3.6') if j==2 else 0),occ='g' if co and t<bo else 'n',umore=(1 if t>bo else -1) if co else 0,gx=(sguardo(t,j)[0] if not co else 0)); targa(c,x,1016,j+1,.86,co)
    c.restore()
    if r1<t<bo:
        col(c,NOTTE,.86*ease((t-r1)/.25)); c.paint()
        for n,x,w,k,T in((6,350,560,(1300,500,1.7),'CASO 6'),(8,960,560,(1690,520,1.7),'CASO 8'),(11,1570,560,(1000,470,1.75),'CASO 11')):
            t0={6:r1+.1,8:a('D3.5','otto',-.2),11:a('D3.5','undici',-.2)}[n]
            if t>t0: q=back((t-t0)/.3); c.save(); c.translate(x,540); c.scale(q,q); c.translate(-x,-540); mini(c,n,t,x,540,w,*k); txt(c,T,x,800,70,'#ffffff',f=ID); c.restore()
    tag(c,15,t,i+.3); striscia(c,'CHI AVETE GIÀ VISTO?',t,a('D3.4','uno',-.1),t1=s); timer(c,t,p0,s); numero_giusto(c,3,t,s+.1,bo)
    fumetto(c,'Qui dentro? Mai stata.',1330,215,1080,330,t,a('D3.1',d=.1),z('D3.1',.1),54,460); fumetto(c,'Neanch’io.',1330,215,1080,330,t,a('D3.2'),z('D3.2',.1),60,440); fumetto(c,'Nemmeno io!',560,215,820,330,t,a('D3.3'),z('D3.3',.1),60,440)
# ================================================================= anteprima e finale
def anteprima(c,t):
    i=a('A1.4',d=-.1); g=a('A1.5',d=-.15)
    if t<g:
        e=t-i; q=0
        n0=a('A1.4','quindici',-.15)-i; L=[(n0*.34,9),(n0*.33,10),(99,12)]
        for d,n in L:
            if e<q+d: break
            q+=d
        _,p0,_,_=seg(n); tt=p0+.6+(e-q)
        c.save(); u=1.12-.05*min(1,(e-q)); c.translate(960,540); c.scale(u,u); c.translate(-960,-540); NUDO[n](c,tt); c.restore()
        c.rectangle(0,770,1920,310); col(c,NOTTE,.94 if t>i+n0 else 0); c.fill(); scritta(c,'15 CASI',960,945,190,t,i+n0,k=G); scritta(c,'SEMPRE PIÙ DIFFICILI',960,1035,64,t,a('A1.4','complicano',-.3),k='#ffffff')
    else:
        e=t-g; grad(c,0,0,0,1080,[(0,'#2a2850'),(1,'#0f0e20')]); c.paint(); alone(c,960,500,800,'#6a66b0',.5); m=a('A1.5','tre',-.1)
        sagoma(c,960,1080,1.5*back(e/.4)*(1+.02*math.sin(t*2)),t); scritta(c,'IL CAPO DELLA BANDA',960,170,100,t,a('A1.5','capo',-.1),k=G)
        for q in range(3):
            t0=m+q*.28
            if t>t0: p=back((t-t0)/.3); c.save(); c.translate([330,960,1590][q] if q!=1 else 1590,[470,470,790][q]); 
            else: continue
            if q==2: c.restore(); c.save(); c.translate(330,790)
            c.scale(p,p); ell(c,0,0,120,120); fs(c,NOTTE,10,G); poly(c,[(-74,0),(-40,-50,40,-50,74,0),(40,50,-40,50,-74,0)]); fs(c,'#ffffff',8); ell(c,16*math.sin(t*2),0,24,24); fs(c,INK,0); c.restore()
        scritta(c,'COMPARE 3 VOLTE',960,1040,80,t,m,a('A1.5','soluzione',-.3),'#ffffff'); scritta(c,'È LA SOLUZIONE DEL CASO 15',960,1040,72,t,a('A1.5','soluzione',-.3),k='#ffffff')
LIV=[('0–5','VI HANNO RUBATO IL PORTAFOGLIO','#e2564a','zero'),('6–10','BUONI INVESTIGATORI','#e9a23a','sei'),('11–14','IL MUSEO VI ASSUME','#37b26c','undici'),('15','DOV’ERAVATE, IERI SERA?','#7a4fb0','quindici')]
def finale(c,t):
    i=_i['fin']; u=a('D3.9',d=-.2)
    sfondo('10b',lambda k:(stanza(k,'#2f4f8a','#a9764a','#1c3260',1),alone(k,960,300,900,'#ffe9b0',.35)),c)
    if t<u:
        png(c,'tobia',240,1000,680); png(c,'blanka',1720,1000,630); txt(c,'TOBIA',240,1055,42,G,f=ID,st=NOTTE,sw=12); txt(c,'BLANKA',1720,1055,42,G,f=ID,st=NOTTE,sw=12)
        scritta(c,'QUANTI PUNTI?',960,150,110,t,i+.2,k=G)
        for q,(n,T,k,w) in enumerate(LIV):
            t0=a('D3.7',w,-.15)
            if t>t0: p=back((t-t0)/.3); c.save(); c.translate(980,300+q*165); c.scale(p,p); rr(c,-540,-66,1080,132,24); fs(c,CREMA,9); rr(c,-540,-66,230,132,24); fs(c,k,9); txt(c,n,-425,28,74,'#ffffff',f=ID); testo(c,T,-280,20,50,INK,al='l',maxw=790); c.restore()
        if t>a('D3.8',d=-.1): scritta(c,'SCRIVETE IL PUNTEGGIO · ISCRIVETEVI',960,1000,58,t,a('D3.8',d=-.05),k='#ffffff',kf='#c8322e')
    else:   # schermata finale: a sinistra il posto per il video, a destra l'iscrizione
        q=back((t-u)/.4); c.save(); c.translate(560,520); c.scale(q,q); rr(c,-440,-262,880,524,28); c.save(); c.clip_preserve(); p_=c.copy_path(); c.new_path(); im('urlo_c.png',c,-440,-262); c.restore(); c.append_path(p_) if 0 else rr(c,-440,-262,880,524,28); st(c,12,G); c.restore()
        txt(c,'UN FURTO VERO, IN 50 SECONDI',560,190,54,G,f=ID,st=NOTTE,sw=14)
        c.save(); c.translate(1420,470); c.scale(q,q); ell(c,0,0,190,190); fs(c,NOTTE,12,G); c.scale(1.15,1.15); L_=im('labbra.png'); k_=250/L_.get_width(); c.scale(k_,k_); im('labbra.png',c,-L_.get_width()/2,-L_.get_height()/2); c.restore(); txt(c,'ISCRIVETEVI',1420,770,70,'#ffffff',f=ID,st=NOTTE,sw=16); txt(c,'il prossimo ladro è già entrato',1420,844,50,G,f=ID,st=NOTTE,sw=10)
        scritta(c,'In regalo: 30 pagine di giochi da stampare, link in descrizione',960,940,50,t,u+4,k='#ffffff',kf=NOTTE)
        # il capo se ne va in punta di piedi
        v=(t-u-3)/11
NUDO={n:globals()[f'caso{n}'] for n in range(1,16)}
TAPPE=[(0,1)]+[(CA[n]['ini'],n) for n in range(2,16)]+[(_i['fin'],'fin')]
KW=['#8c2f45','#2c7d84','#33604a','#8d6e47','#46598f','#3f8f58','#5a3f86','#1b1a33','#d8b88c','#eeb53a','#c0607a','#4f7485','#5f3a22','#5a3a3a','#26345e','#2f4f8a']
def quadro(c,t):
    k=[x for q,x in TAPPE if t>=q][-1]
    if k==1 and t>=a('A1.4',d=-.1): anteprima(c,t)
    elif k=='fin': finale(c,t)
    else: NUDO[k](c,t)
    # tendina fra un caso e l'altro
    for q,x in TAPPE[1:]:
        if q-.30<t<q+.34:
            n=16 if x=='fin' else x; e=t-q; v=cl((e+.30)/.64); X0=lerp(-2700,2100,v)
            for d,kk in((-150,G),(0,KW[n-1] if n!=10 else '#d9902e')): poly(c,[(X0+300+d,-20),(X0+2700+d*-1,-20),(X0+2400+d*-1,1100),(X0+d,1100)]); col(c,kk); c.fill()
            if x!='fin': txt(c,str(n),X0+1350,740,560,G,f=ID,st=NOTTE,sw=60)
def fotogramma(i):
    S=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(S); quadro(c,i/25); S.flush(); return np.frombuffer(S.get_data(),np.uint8).reshape(H,W,4)[:,:,:3]
