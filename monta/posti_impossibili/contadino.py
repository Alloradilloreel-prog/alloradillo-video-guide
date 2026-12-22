from serie import *
F=VOCI+'/contadino/narr.flac'; F2=VOCI+'/contadino_b/s2.flac'
MUTO=VOCI+'/muto.flac'   # 4 secondi di silenzio: scena del trattore senza voce (Gemini aveva saltato la frase)
vo=Racconto([
 (F,[(.31,2.43,"Un contadino sposta un sasso…"),(2.74,4.60,"e il Belgio diventa più grande.")]),
 (MUTO,[(.1,1.25,"Ci doveva passare"),(1.25,2.75,"col trattore.")]),
 (F,[(5.49,7.89,"Peccato che fosse il confine con la Francia."),(8.21,9.55,"Con la data scritta sopra:"),(9.82,11.40,"1819.")]),
 (F,[(12.35,14.39,"Il Belgio guadagna più di due metri…"),(14.70,15.94,"e nessuno se ne accorge.")]),
 (F,[(16.81,20.02,"Finché nel bosco non passano degli appassionati di storia."),(20.32,23.01,"Guardano il sasso… e il sasso non è al suo posto.")]),
 (F,[(23.90,25.58,"Il sindaco belga ci scherza:"),(25.90,28.32,"«Ero contento, il mio paese era più grande!»"),(28.67,30.58,"La sindaca francese… un po' meno.")]),
 (F,[(31.51,33.66,"E al contadino chiedono una cosa sola:"),(34.02,34.60,"per favore…"),(34.87,36.30,"rimetta a posto la Francia.")])],v=1.08,gap=.2)
S=vo.seg; T=vo.T
X0,X1=430,690   # confine vero, confine spostato
def cielo(c,t,ks=('#f6b65a','#ffdf9e','#fff3d2')):
    grad(c,0,900,ks); col(c,'#fff8e2'); c.arc(210,560,80,0,7); c.fill()
    for x,y,s in((760,470,.9),(330,640,.6)): nuvola2(c,x+t*7,y,s)
def nuvola2(c,x,y,s):
    col(c,'#ffffff',.75)
    for a,b,r in((-80,8,44),(-26,-20,58),(40,-22,62),(92,8,44),(0,14,50)): c.new_sub_path(); c.arc(x+a*s,y+b*s,r*s,0,7)
    c.fill()
def terra(c,t,x,y0=880):
    """a sinistra il campo belga arato, a destra la Francia verde"""
    for k,a,b in(('#c98a45',-200,x),('#8dbb57',x,1300)):
        c.save(); c.rectangle(a,y0,b-a,1200); c.clip(); col(c,k); c.paint()
        for j in range(15):
            if a<0: c.move_to(-300+j*150,1960); c.line_to(140+j*36,y0); col(c,'#a96f33',.65); c.set_line_width(20); c.stroke()
            else: 
                u=j*137.5%620; yy=y0+60+(j*211)%900; c.move_to(x+40+u,yy); c.line_to(x+48+u,yy-34); c.move_to(x+52+u,yy); c.line_to(x+70+u,yy-28); st(c,7,'#6f9c40')
        c.restore()
    c.move_to(-100,y0); c.line_to(1200,y0); st(c,8)
def sasso(c,x,y,s=1.,fant=0,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); w=78
    def p(): c.move_to(-w,0); c.line_to(-w+6,-190); c.curve_to(-w+10,-262,w-10,-262,w-6,-190); c.line_to(w,0); c.close_path()
    if fant: p(); col(c,'#ffffff',.35); c.fill(); p(); c.set_dash([26,20]); st(c,10,'#ffffff'); c.set_dash([]); c.restore(); return
    c.save(); c.scale(1,.2); c.arc(0,10,104,0,7); c.restore(); col(c,INK,.25); c.fill()
    p(); col(c,'#aeb2ba'); c.fill_preserve(); c.save(); c.clip(); col(c,'#8b909b'); c.rectangle(26,-300,90,320); c.fill(); col(c,'#c9ccd3'); c.arc(-34,-206,18,0,7); c.fill(); col(c,'#7f9a55',.8); c.arc(-70,-6,34,0,7); c.fill(); c.restore(); p(); st(c,10)
    txt(c,'1819',0,-92,56,'#4a4f5c'); c.restore()
def trattore(c,x,y,s,t,guida=1,fast=0):
    c.save(); c.translate(x,y+math.sin(t*26)*3); c.scale(s,s)
    for n in range(4): u=(t*1.7+n/4)%1; c.new_sub_path(); c.arc(118-u*60,-330-u*170,14+u*36,0,7); col(c,'#6d6a72',.55*(1-u)); c.fill()
    rr(c,104,-330,26,110,8); col(c,'#38415c'); c.fill_preserve(); st(c,8)
    if guida:
        c.save(); c.translate(-92,-330); c.scale(.42,.42); rr(c,-90,60,180,220,50); col(c,'#3b6db3'); c.fill_preserve(); st(c,14); testa(c,SK,t,bocca=-1 if fast else 0,occhi='n',gx=1); paglia(c); c.restore()
    c.move_to(-190,-250); c.line_to(-190,-470); c.line_to(10,-470); c.line_to(30,-250); st(c,20); c.move_to(-190,-250); c.line_to(-190,-470); c.line_to(10,-470); c.line_to(30,-250); st(c,9,'#d23c34'); rr(c,-222,-498,268,38,14); col(c,'#d23c34'); c.fill_preserve(); st(c,9)
    rr(c,-200,-240,270,150,24); col(c,'#d23c34'); c.fill_preserve(); st(c,10); rr(c,40,-225,200,130,20); col(c,'#e4574b'); c.fill_preserve(); st(c,10)
    for k in range(3): c.move_to(180+k*18,-200); c.line_to(180+k*18,-130); st(c,7)
    c.arc(236,-190,17,0,7); col(c,'#ffe27a'); c.fill_preserve(); st(c,7)
    for cx,r in((-110,118),(178,72)):
        c.arc(cx,-r+8,r,0,7); col(c,'#2b2f3c'); c.fill_preserve(); st(c,9); c.arc(cx,-r+8,r*.55,0,7); col(c,'#f7c948'); c.fill_preserve(); st(c,8)
        for k in range(8): a=k*math.pi/4+(0 if fast else t*3); c.move_to(cx+math.cos(a)*r*.78,-r+8+math.sin(a)*r*.78); c.line_to(cx+math.cos(a)*r*.95,-r+8+math.sin(a)*r*.95); st(c,10,'#5a6072')
        c.arc(cx,-r+8,r*.14,0,7); col(c,INK); c.fill()
    c.restore()
def paglia(c):
    c.save(); c.translate(0,-86); c.save(); c.scale(1,.24); c.arc(0,0,196,0,7); c.restore(); col(c,'#e7bf62'); c.fill_preserve(); st(c,10); c.move_to(-96,-8); c.curve_to(-96,-120,96,-120,96,-8); c.close_path(); col(c,'#f2d27c'); c.fill_preserve(); st(c,10); c.move_to(-94,-22); c.line_to(94,-22); st(c,20,'#c8453a'); c.restore()
def contad(c,x,piedi,s,t,br,**k):
    persona(c,x,piedi,s,t,'#3b6db3',br,**k)
    sulla_testa(c,x,piedi,s,paglia,k.get('spec',1),t)
def spinge(c,x,piedi,s,t,lato,sx,sy,**k):
    """contadino inclinato che spinge verso (sx,sy); lato=1 spinge a destra"""
    c.save(); c.translate(x,piedi); c.rotate(.16*lato); c.scale(s,s); c.translate(0,-640)
    for q in(-1,1): c.move_to(q*46,330); c.line_to(q*62-lato*(26 if q==-lato else -6),574); st(c,62); c.move_to(q*46,330); c.line_to(q*62-lato*(26 if q==-lato else -6),574); st(c,46,'#34507a'); c.save(); c.translate(q*66-lato*(20 if q==-lato else -10),618); c.scale(1.5,1.); c.arc(0,0,38,math.pi,0); c.close_path(); c.restore(); col(c,INK); c.fill()
    rr(c,-34,-60,68,90,20); col(c,SK); c.fill_preserve(); st(c,8)
    c.move_to(-118,350); c.curve_to(-140,120,-130,20,-40,10); c.line_to(40,10); c.curve_to(130,20,140,120,118,350); c.close_path(); col(c,'#3b6db3'); c.fill_preserve(); st(c,9)
    c.translate(0,-150); testa(c,SK,t,**k); paglia(c); c.restore()
    for dy,dx in((-14,-40*lato),(16,20*lato)):
        a=(x+dx*s+lato*88*s,piedi-535*s+dy); b=(sx,sy+dy*2.0)
        for lw,kk in((54,INK),(38,'#3b6db3')): c.move_to(*a); c.curve_to(a[0]+lato*20,a[1]+90*s,b[0]-lato*50,b[1]+20,*b); st(c,lw*s,kk)
        c.arc(b[0],b[1],27*s,0,7); col(c,SK); c.fill_preserve(); st(c,7*s)
def mucca(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    for q in(-150,-90,90,150): c.move_to(q,0); c.line_to(q,150); st(c,46); c.move_to(q,0); c.line_to(q,150); st(c,28,'#ffffff')
    c.move_to(210,-90); c.curve_to(270,-60,250,30,262+12*math.sin(t*4),80); st(c,12)
    rr(c,-210,-150,430,200,90); col(c,'#ffffff'); c.fill_preserve(); c.save(); c.clip()
    for a,b,r in((-60,-110,70),(120,-30,80),(30,40,40)): c.arc(a,b,r,0,7); col(c,INK); c.fill()
    c.restore(); rr(c,-210,-150,430,200,90); st(c,11)
    c.translate(-250,-150); 
    for q in(-1,1): c.save(); c.translate(q*92,-40); c.rotate(q*.5); c.scale(1.6,.8); c.arc(0,0,30,0,7); c.restore(); col(c,'#ffffff' if q<0 else INK); c.fill_preserve(); st(c,8); c.move_to(q*42,-88); c.curve_to(q*70,-110,q*70,-130,q*56,-146); st(c,18,'#e7d9b4')
    rr(c,-80,-100,160,190,64); col(c,'#ffffff'); c.fill_preserve(); st(c,11)
    for q in(-1,1): c.arc(q*36,-34,17,0,7); col(c,INK); c.fill(); c.arc(q*36+5,-40,6,0,7); col(c,'#ffffff'); c.fill()
    m=math.sin(t*7)*16; rr(c,-86+m*.4,24,172,84,40); col(c,'#f3b0a6'); c.fill_preserve(); st(c,10); c.arc(-30+m*.4,54,9,0,7); c.new_sub_path(); c.arc(30+m*.4,54,9,0,7); col(c,INK); c.fill(); c.move_to(-34+m,86); c.line_to(34+m,86); st(c,7); c.restore()
def bosco(c,t):
    grad(c,0,1920,('#2f5b4d','#4f8a5e','#7fae66'))
    for x,w,k in((60,70,'#5b4030'),(250,46,'#6e4f3a'),(860,54,'#6e4f3a'),(1010,80,'#5b4030'),(560,34,'#7d5d46')): col(c,k); c.rectangle(x-w/2,-50,w,1010); c.fill_preserve(); st(c,8)
    for n in range(22):
        x=(n*173)%1180-50; y=(n*97)%330-20; c.arc(x+5*math.sin(t+n),y,110+(n*37)%50,0,7); col(c,('#3f7a4c','#57935a','#c98f3e','#4a8651')[n%4]); c.fill()
    col(c,'#a9793f'); c.rectangle(-50,950,1200,1000); c.fill(); c.move_to(-50,950); c.line_to(1200,950); st(c,8)
    for n in range(26): x=(n*211)%1080; y=1000+(n*149)%840; c.save(); c.translate(x,y); c.rotate(n); c.scale(1.7,.8); c.arc(0,0,13,0,7); c.restore(); col(c,('#d9a348','#c4652f','#e0b85a')[n%3]); c.fill()
def fascia(c,x,piedi,s,ks):
    c.save(); c.translate(x,piedi-640*s); c.scale(s,s)
    c.save(); c.move_to(-118,350); c.curve_to(-140,120,-130,20,-40,10); c.line_to(40,10); c.curve_to(130,20,140,120,118,350); c.close_path(); c.clip()
    L=math.hypot(230,330); nx,ny=330/L,-230/L; c.set_line_cap(C.LINE_CAP_BUTT)
    for off,w,k in((0,118,INK),(-34,34,ks[2]),(0,35,ks[1]),(34,34,ks[0])): c.move_to(-125+nx*off,-10+ny*off); c.line_to(125+nx*off,349+ny*off); col(c,k); c.set_line_width(w); c.stroke()
    c.restore(); c.restore()
def campo(c,t,x): cielo(c,t); terra(c,t,x); tratti(c,[(x,892),(x,1960)],1,18)
def draw(c,t):
    i=max(j for j in range(7) if t>=S[j][0]-(.10 if j else 1)); e=t-S[i][0]+(.10 if i else 0); d=(S[i+1][0] if i<6 else vo.dur)-S[i][0]
    if i==0:
        q=ease((t-T(0,0,.55))/(T(0,1,.55)-T(0,0,.55))); x=lerp(X0,X1,q); mv=0<q<1; campo(c,t,x)
        asta(c,110,1090,430,'be',t,1,lerp(190,270,q),lerp(126,180,q)); asta(c,lerp(800,880,q),1090,430,'fr',t,1,lerp(250,150,q),lerp(166,100,q))
        sasso(c,x+(4*math.sin(t*40) if mv else 0),1330,1.12,r=.06*math.sin(t*16) if mv else 0)
        if q<1: spinge(c,x-232,1330,.62,t,1,x-74,1160,bocca=-1,occhi='n',gx=1)
        else: contad(c,x-215,1330,.62,t,(.3,.3),bocca=-2,occhi='n',gx=1)
        if mv:
            for n in range(5): u=(t*2.4+n/5)%1; c.arc(x-60-u*110,1325-u*40,10+u*26,0,7); col(c,'#fff1d4',.8*(1-u)); c.fill()
        txt(c,'SPOSTA UN SASSO…',540,300,90,st=INK,sw=26); txt(c,'E IL BELGIO CRESCE',540,404,88,'#ffe08a',st=INK,sw=26)
    if i==1:
        entra(c,e); campo(c,t,690); u=e; sasso(c,690,1330,1.12,r=.05*math.sin(t*30) if .55<(e+.15)%1.25<.85 else 0)
        f=((e+.15)%1.25)/1.25; x=lerp(170,330,ease(f/.42)) if f<.42 else lerp(330,170,ease((f-.42)/.5)); trattore(c,x,1345,1.12,t,1,f>.42)
        if .42<f<.8: c.save(); c.translate(600,870); z=1.25*back((f-.42)/.12); c.scale(z,z); txt(c,'DONG!',0,0,120,'#ff5a4f',st='#ffffff',sw=26); c.restore()
    if i==2:
        entra(c,e,q=-.25); campo(c,t,540); sasso(c,540,1370,2.75); 
        for x,k,n in((150,'be','BELGIO'),(930,'fr','FRANCIA')): p=back((e-.25)/.3) if e>.25 else 0; c.save(); c.translate(x,640); c.scale(max(.01,p),max(.01,p)); bandiera(c,-105,-70,210,140,k,t); txt(c,n,0,128,50,'#ffffff',st=INK,sw=16); c.restore()
        if t>T(2,1): u=(t-T(2,1)); z=1+.05*math.sin(u*9); c.save(); c.translate(540,1080); c.scale(z,z); c.save(); c.scale(1,.5); c.arc(0,20,205,0,7*cl(u/.5) if u<.5 else 7); c.restore(); st(c,16,'#ff5a4f'); c.restore()
    if i==3:
        entra(c,e); q=ease((e-.1)/1.2); x=lerp(330,690,q); campo(c,t,x)
        if t<T(3,1)+9: tratti(c,[(330,892),(330,1300)],1,9,'#ffffff')
        asta(c,110,1020,360,'be',t,1,200,132); asta(c,900,1020,360,'fr',t,1,130,88)
        y=1130; c.move_to(330,y); c.line_to(x,y); st(c,34); c.move_to(330,y); c.line_to(x,y); st(c,20,'#f7c948')
        for n in range(int((x-330)/30)): c.move_to(330+n*30,y-10); c.line_to(330+n*30,y+(8 if n%3 else 14)); st(c,5)
        if q>.5 and t<T(3,1)+.02: p=back((q-.5)/.3); c.save(); c.translate(510,1070); c.scale(p,p); txt(c,'+2 metri',0,0,86,'#ffe08a',st=INK,sw=24); c.restore()
        m=t-T(3,1); mucca(c,lerp(1500,800,ease((m+.25)/.4)),1250,.85,t)
        if m>.55: p=back((m-.55)/.2); c.save(); c.translate(470,850); c.scale(p,p); txt(c,'mah.',0,0,96,'#ffffff',st=INK,sw=24); c.restore()
    if i==4:
        entra(c,e); bosco(c,t); on=t>=T(4,1); tratti(c,[(360,960),(360,1960)],1,14,'#ffffff')
        if on: p=cl((t-T(4,1,.45))/.3); 
        if t>T(4,1,.45): sasso(c,360,1330,1.0,fant=1)
        sasso(c,690,1330,1.0)
        if t>T(4,1,.5):
            u=ease((t-T(4,1,.5))/.4); 
            for lw,k in((26,INK),(13,'#ff5a4f')): c.move_to(620,1180); c.line_to(lerp(620,460,u),1180); st(c,lw,k); c.move_to(lerp(620,460,u)+34,1146); c.line_to(lerp(620,460,u),1180); c.line_to(lerp(620,460,u)+34,1214); st(c,lw,k)
        w=ease(e/1.3); lam=t>T(4,1,.5)
        for n,(xx,sp,vv,kk) in enumerate(((880,.50,'#2f8f6b','#d0563f'),(1000,.44,'#8a5bd1','#3b6db3'),(150,.47,'#d98a2e','#2f8f6b'))):
            x=lerp(xx+(520 if xx>500 else -420),xx,w); hop=abs(math.sin(t*9+n))*14*(1-w); pd=1290-hop+(n==1)*-30
            persona(c,x,pd,sp,t,vv,(.6,.1) if lam and xx>500 else (.1,.6) if lam else (.1,.1),occhi='g' if lam else 'n',bocca=.5 if lam else 0,gx=-1 if xx>500 else 1)
            def capp(c,kk=kk): c.translate(0,-78); c.arc(0,0,114,math.pi,0); c.close_path(); col(c,kk); c.fill_preserve(); st(c,10); c.arc(0,-112,20,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
            sulla_testa(c,x,pd,sp,capp,t=t)
        if lam: p=back((t-T(4,1,.5))/.25); c.save(); c.translate(540,470); c.scale(p,p); txt(c,'EHI!',0,0,190,'#ffe08a',st=INK,sw=42); c.restore()
    if i==5:
        entra(c,e); fr=t>=T(5,2); q=ease((t-T(5,2)+.12)/.25)
        for lato in(0,1):
            c.save(); xs=lerp(1080,540,q); c.rectangle(0 if not lato else xs,-100,xs if not lato else 1080,2100); c.clip()
            cx=lerp(540,270,q) if not lato else 540+xs/2+ (0 if q>=1 else 0)
            col(c,'#f5c935' if not lato else '#4a6fc4'); c.paint(); c.save(); c.translate(cx,900); c.rotate(t*.05*(1 if lato else -1))
            for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
            col(c,'#ffffff',.16); c.fill(); c.restore()
            s_=lerp(1.02,.86,q)
            if not lato:
                r=abs(math.sin(t*11))*.6 if t<T(5,2) else 0
                persona(c,cx,1520-abs(math.sin(t*11))*14*(t<T(5,2)),s_,t,'#39405a',(.35,.35),bocca=.35+r if t<T(5,2) else -2,occhi='f' if t<T(5,2) else 'n',gx=1); fascia(c,cx,1520,s_,('#1a1a1a','#f7cf3c','#e0333f'))
                bandiera(c,cx-120,390,240,160,'be',t)
            else:
                # capelli dietro, poi la figura
                def cap(c): c.move_to(-150,150); c.curve_to(-190,-170,190,-170,150,150); c.line_to(96,150); c.line_to(96,0); c.line_to(-96,0); c.line_to(-96,150); c.close_path(); col(c,'#8a4b2a'); c.fill_preserve(); st(c,10)
                sulla_testa(c,cx,1520,s_,cap,t=t); persona(c,cx,1520,s_,t,'#b8405e',(-.1,-.1),cap=False,bocca=0,occhi='n',gx=-1,gy=.1); 
                def fr_(c): c.move_to(-118,-40); c.curve_to(-120,-160,120,-160,118,-40); c.curve_to(60,-96,-40,-100,-118,-40); c.close_path(); col(c,'#8a4b2a'); c.fill_preserve(); st(c,9)
                sulla_testa(c,cx,1520,s_,fr_,t=t); fascia(c,cx,1520,s_,('#2546a0','#ffffff','#e23a45')); bandiera(c,cx-75,430,150,100,'fr',t)
            c.restore()
        if q>.05: c.move_to(lerp(1080,540,q),-50); c.line_to(lerp(1080,540,q),2000); st(c,14)
        if T(5,1)<t<T(5,2)-.1: p=back((t-T(5,1))/.25); c.save(); c.translate(590,345); c.scale(p,p); txt(c,'+2 metri!',0,0,104,'#ffffff',st=INK,sw=30); c.restore()
    if i==6:
        entra(c,e); q=ease((t-T(6,1))/(S[6][1]-T(6,1)+.1)); x=lerp(X1,X0,q); mv=0<q<1; campo(c,t,x)
        asta(c,110,1090,430,'be',t,1,lerp(270,190,q),lerp(180,126,q)); asta(c,lerp(880,800,q),1090,430,'fr',t,1,lerp(150,250,q),lerp(100,166,q))
        sasso(c,x+(4*math.sin(t*40) if mv else 0),1330,1.12,r=-.06*math.sin(t*16) if mv else 0)
        if mv or (q==0 and t>T(6,0,.85)): spinge(c,x+232,1330,.62,t,-1,x+74,1160,bocca=-1,occhi='n',gx=-1)
        else: contad(c,x+215,1330,.62,t,(.1,.1),bocca=-2 if q>=1 else 0,occhi='n',gx=-1)
        if mv:
            for n in range(5): u=(t*2.4+n/5)%1; c.arc(x+60+u*110,1325-u*40,10+u*26,0,7); col(c,'#fff1d4',.8*(1-u)); c.fill()
        if t>T(6,1): p=back((t-T(6,1))/.25); c.save(); c.translate(540,390); c.rotate(-.03); c.scale(p,p); txt(c,'PER FAVORE.',0,0,116,'#ffffff',st=INK,sw=32); c.restore()
eff=[(0,'pop'),(T(0,0,.55),'whoosh'),(T(0,1,.6),'ding'),(S[1][0],'whoosh')]+[(S[1][0]-.25+.52+n*1.25,'thud') for n in range(2)]+[(S[1][0]-.25+.54+n*1.25,'dong') for n in range(2)]+[(S[2][0],'whoosh'),(T(2,1),'pop'),(T(2,2),'thud'),(S[3][0],'whoosh'),(S[3][0]+.7,'pop'),(T(3,1),'boing'),(S[4][0],'whoosh'),(T(4,1,.5),'ding'),(S[5][0],'whoosh'),(T(5,1),'pop'),(T(5,2)-.1,'whoosh'),(T(5,2)+.9,'tick'),(S[6][0],'whoosh'),(T(6,1),'pop'),(S[6][1],'thud')]
_v=base.sfx
def dong():
    t=np.arange(int(.9*SR))/SR; return (.30*(np.sin(2*np.pi*233*t)+.6*np.sin(2*np.pi*587*t)+.35*np.sin(2*np.pi*932*t))*np.exp(-t*5.5)).astype(np.float32)
base.sfx=lambda k: dong() if k=='dong' else _v(k)
KS={'sasso','belgio','confine','francia','1819','due','nessuno','trattore','storia','favore','contento','posto'}
if __name__=='__main__':
    monta('contadino',draw,vo,eff,'Running Errands',5,[0.02,T(0,1,.2),T(0,1,.9),S[1][0]+.45,S[1][0]+.7,S[2][0]+.8,T(2,2,.5),T(3,0,.8),T(3,1,.8),T(4,0,.6),T(4,1,.9),T(5,1,.5),T(5,2,.6),T(6,0,.5),T(6,2,.4),S[6][1]+.2],KS)
