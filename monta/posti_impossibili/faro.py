from serie import *
F=VOCI+'/faro/narr.flac'
vo=Racconto([
 (F,[(0,3.55,"Hanno costruito un faro nella nazione sbagliata…"),(4.01,5.20,"e invece del faro,"),(5.53,7.07,"hanno spostato il confine.")]),
 (F,[(8.61,9.25,"Märket:"),(9.67,11.03,"uno scoglio nel Baltico,"),(11.36,12.26,"metà svedese"),(12.55,13.66,"e metà finlandese.")]),
 (F,[(15.20,16.77,"1885:"),(17.20,19.55,"i finlandesi scelgono il punto più alto,"),(19.84,20.72,"e ci fanno il faro.")]),
 (F,[(22.27,22.99,"Bellissimo…"),(23.39,24.76,"Ma è dalla parte svedese.")]),
 (F,[(26.01,27.15,"Cent'anni dopo,"),(27.45,29.42,"i due Paesi ridisegnano la linea:"),(29.85,32.29,"una curva attorno al faro, una curva di qua…"),(32.74,34.57,"e nessuno perde un metro di terra.")]),
 (F,[(35.82,38.40,"E siccome da una parte è un'ora più tardi…"),(38.66,39.45,"a Capodanno,"),(39.64,40.52,"con un passo,"),(40.68,41.49,"brindi due volte.")]),
 (F,[(42.71,45.39,"Tu, a mezzanotte… da che parte cominci?")])],v=1.13,gap=.2)
S=vo.seg; T=vo.T
STELLE=[((n*347.3)%1080,(n*211.7)%820,2+n%4) for n in range(70)]
def notte(c,t,ks=('#0c1533','#1d2d63','#3b4f8f')):
    grad(c,0,930,ks)
    for x,y,r in STELLE: col(c,'#ffffff',.35+.5*abs(math.sin(t*1.3+x))); c.arc(x,y,r,0,7); c.fill()
def mare(c,t,y0=900): grad(c,y0,1920,('#1b4f7a','#123a63','#0b2547')); onde(c,t,y0+6,1920,'#9fd0ff',.25)
# lo scoglio: contorno in coordinate locali, visto dall'alto un po' inclinato
CONT=[(-420,10),(-390,-90),(-300,-150),(-180,-178),(-60,-196),(70,-186),(190,-196),(310,-150),(400,-80),(430,20),(390,110),(290,160),(170,196),(40,186),(-90,204),(-220,180),(-330,140),(-405,80)]
def liscia(c,P):
    n=len(P); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); c.move_to(*m(P[-1],P[0]))
    for i in range(n):
        a=P[i]; b=m(P[i],P[(i+1)%n]); q=c.get_current_point(); c.curve_to(q[0]+(a[0]-q[0])*2/3,q[1]+(a[1]-q[1])*2/3,b[0]+(a[0]-b[0])*2/3,b[1]+(a[1]-b[1])*2/3,*b)
    c.close_path()
def curva(g1,g2):
    """g1 = curva attorno al faro (verso la Svezia), g2 = compensazione; aree uguali: 292*.17 = 232*.214"""
    return [(-292*g1*math.exp(-((j/80-.33)/.17)**6)+232*g2*math.exp(-((j/80-.755)/.214)**6),lerp(-215,215,j/80)) for j in range(81)]
def linea(p): return curva(p,p)
FX,FY=-165,-60   # base del faro: parte sinistra (svedese)
def faro(c,x,y,s,t,su=1.,luce=1,ang=None):
    c.save(); c.translate(x,y); c.scale(s,s); H=330
    if luce:
        a=math.sin(t*1.1)*.5 if ang is None else ang
        for q in(0,math.pi):
            c.save(); c.translate(0,-H-38); c.rotate(a*.35+q); g=C.LinearGradient(0,0,900,0); g.add_color_stop_rgba(0,1,.93,.55,.75); g.add_color_stop_rgba(1,1,.93,.55,0); c.move_to(0,0); c.line_to(900,-150); c.line_to(900,150); c.close_path(); c.set_source(g); c.fill(); c.restore()
    c.save(); c.rectangle(-400,-H*su-(120 if su>=1 else 0),800,H*su+260); c.clip()
    c.save(); c.scale(1,.32); c.arc(0,0,92,0,7); c.restore(); col(c,'#6d7484'); c.fill_preserve(); st(c,8)
    c.move_to(-66,0); c.line_to(-42,-H); c.line_to(42,-H); c.line_to(66,0); c.curve_to(40,20,-40,20,-66,0); c.close_path(); col(c,'#fffaf0'); c.fill_preserve(); c.save(); c.clip()
    for k in(0,2,4): col(c,'#e2453f'); c.rectangle(-90,-H+k*H/5,180,H/5); c.fill()
    col(c,INK,.10); c.rectangle(16,-H,80,H+30); c.fill(); c.restore()
    c.move_to(-66,0); c.line_to(-42,-H); c.line_to(42,-H); c.line_to(66,0); c.curve_to(40,20,-40,20,-66,0); c.close_path(); st(c,9)
    rr(c,-15,-52,30,50,14); col(c,'#38415c'); c.fill_preserve(); st(c,6)
    if su>=1:
        rr(c,-60,-H-12,120,20,8); col(c,'#38415c'); c.fill_preserve(); st(c,7); rr(c,-34,-H-70,68,60,8); col(c,'#ffe27a' if luce else '#8b93a6'); c.fill_preserve(); st(c,8)
        c.move_to(-48,-H-68); c.line_to(0,-H-116); c.line_to(48,-H-68); c.close_path(); col(c,'#e2453f'); c.fill_preserve(); st(c,8)
    c.restore(); c.restore()
def scoglio(c,t,p=0.,tinta=1.,conf=1.,cx=540,cy=1060,s=1.12,f=1,su=1.,luce=1,sch=1.,fari=None):
    c.save(); c.translate(cx,cy); c.scale(s,s)
    c.save(); c.translate(0,44); c.scale(1.06,1.09); liscia(c,CONT); col(c,'#cfeaff',.30+.10*math.sin(t*2)); c.fill(); c.restore()
    c.save(); c.translate(0,40); liscia(c,CONT); col(c,'#4c5160'); c.fill_preserve(); st(c,10); c.restore()
    liscia(c,CONT); col(c,'#9aa0ab'); c.fill()
    if tinta>0:
        L=linea(p); c.save(); liscia(c,CONT); c.clip()
        for lato,k in((-1,'#f3cf4d'),(1,'#dfe9fb')):
            c.move_to(lato*700,-300); c.line_to(L[0][0],-300); [c.line_to(*z) for z in L]; c.line_to(L[-1][0],300); c.line_to(lato*700,300); c.close_path(); col(c,k,.92*tinta); c.fill()
        c.restore()
    for a,b,r in((-300,60,26),(-240,120,17),(280,-70,24),(330,50,18),(120,130,22),(210,-130,15),(-60,140,16),(90,-120,18)):
        c.save(); c.translate(a,b); c.scale(1.5,.8); c.arc(0,0,r,math.pi,0); c.restore(); st(c,6,'#5b6170')
    liscia(c,CONT); st(c,10)
    if conf>0: tratti(c,linea(p),conf if conf<1 else 1.,15,'#ff5a4f')
    if f: faro(c,FX,FY,.98,t,su,luce)
    c.restore()
def etich(c,t,p1=1.,p2=1.,y=360):
    for x,k,n,p in((235,'se','SVEZIA',p1),(845,'fi','FINLANDIA',p2)):
        if p>0: c.save(); c.translate(x,y); c.scale(p,p); bandiera(c,-95,-70,190,126,k,t); txt(c,n,0,118,56,'#ffffff',st=INK,sw=17); c.restore()
def bicchiere(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); c.move_to(0,0); c.line_to(0,46); c.move_to(-20,48); c.line_to(20,48); st(c,9,'#ffffff'); c.move_to(-17,-74); c.line_to(17,-74); c.line_to(12,-8); c.curve_to(6,4,-6,4,-12,-8); c.close_path(); col(c,'#ffe27a'); c.fill_preserve(); st(c,6); c.restore()
def fuochi(c,x,y,u,k,R=230):
    if 0<u<1:
        for r0,m in((1,16),(.6,10)):
            for n in range(m): a=n*2*math.pi/m+(r0<1)*.2; r=R*r0*out(u); c.move_to(x+math.cos(a)*r*.62,y+math.sin(a)*r*.62+60*u*u); c.line_to(x+math.cos(a)*r,y+math.sin(a)*r+70*u*u); col(c,k if r0==1 else '#ffffff',1-u**2); c.set_line_width(13*(1-u)+3); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def orologio(c,x,y,h,p,k):
    if p<=0: return
    c.save(); c.translate(x,y); c.scale(p,p); rr(c,-170,-72,340,144,26); col(c,'#10182f'); c.fill_preserve(); st(c,12); rr(c,-170,-72,340,144,26); c.set_line_width(5); col(c,k); c.stroke(); txt(c,h,0,36,100,k); c.restore()
def casco(c,x,piedi,t):
    def f(c): c.translate(0,-88); c.arc(0,0,112,math.pi,0); c.close_path(); col(c,'#f7c948'); c.fill_preserve(); st(c,10); rr(c,-140,-14,280,26,12); col(c,'#f7c948'); c.fill_preserve(); st(c,9)
    sulla_testa(c,x,piedi,.42,f,t=t)
def draw(c,t):
    i=max(j for j in range(7) if t>=S[j][0]-(.10 if j else 1)); e=t-S[i][0]+(.10 if i else 0); d=(S[i+1][0] if i<6 else vo.dur)-S[i][0]
    if i==0:
        q=ease((t-T(0,2,.1))/.65); notte(c,t); mare(c,t); scoglio(c,t,p=q); etich(c,t,y=560) if 0 else None
        for x,k in((70,'se'),(820,'fi')): bandiera(c,x,560,170,114,k,t); txt(c,'SVEZIA' if k=='se' else 'FINLANDIA',x+85 if k=='se' else x+80,728,40,'#ffffff',st=INK,sw=13)
        txt(c,'UN FARO HA SPOSTATO',540,300,80,st=INK,sw=24); txt(c,'IL CONFINE',540,412,126,'#ffe08a',st=INK,sw=30)
        if t<T(0,1): 
            u=back((t-T(0,0,.62))/.25) if t>T(0,0,.62) else 0
            if u>0: c.save(); c.translate(540+FX*1.12+175,770); c.scale(u,u); txt(c,'?!',0,40,170,'#ff5a4f',st=INK,sw=34); c.restore()
    if i==1:
        entra(c,e,q=-.35); notte(c,t); mare(c,t); p=[back((t-T(1,j))/.3) if t>T(1,j) else 0 for j in(2,3)]; scoglio(c,t,f=0,luce=0,tinta=ease((t-T(1,2))/.4),conf=cl((t-T(1,2)+.2)/.4)); etich(c,t,p[0],p[1],y=430)
        if t<T(1,2): txt(c,'MÄRKET',540,400,150,'#ffe08a',st=INK,sw=34); txt(c,'mar Baltico',540,500,62,'#ffffff',st=INK,sw=18)
    if i==2:
        entra(c,e); grad(c,0,930,('#86b8d8','#c7e0ea','#f4e6c8')); mare(c,t); k=t-T(2,1); su=ease((t-T(2,2)+.25)/.8)
        scoglio(c,t,tinta=0,conf=0,f=1 if su>0 else 0,su=su,luce=0)
        x0,y0=540+FX*1.12,1060+FY*1.12
        if k>0 and su<=0:
            b=abs(math.sin(k*6))*26; c.move_to(x0,y0-30-b); c.line_to(x0-46,y0-110-b); c.line_to(x0-20,y0-110-b); c.line_to(x0-20,y0-230-b); c.line_to(x0+20,y0-230-b); c.line_to(x0+20,y0-110-b); c.line_to(x0+46,y0-110-b); c.close_path(); col(c,'#ff5a4f'); c.fill_preserve(); st(c,10); txt(c,'il punto più alto',x0+30,y0-270-b,58,'#ffffff',st=INK,sw=17)
        persona(c,790,1090,.42,t,'#1f4e9c',(.5+.4*math.sin(t*9),.1) if su>0 else (.05,.05),gx=-1,bocca=-2 if su>.6 else 0)
        casco(c,790,1090,t)
        if 0<su<1:
            for n in range(5): u=(t*3+n/5)%1; c.arc(x0+(-1)**n*(70+50*u),y0-30*u,16*(1-u)+3,0,7); col(c,'#ffffff',.8*(1-u)); c.fill()
        p=back(e/.3); c.save(); c.translate(540,450); c.scale(p,p); txt(c,'1885',0,0,210,'#ffffff',st=INK,sw=44); c.restore()
    if i==3:
        entra(c,e); notte(c,t); mare(c,t); m=t-T(3,1,.45); scoglio(c,t,tinta=ease((t-T(3,1))/.3),conf=cl((t-T(3,1)+.05)/.3) if t>T(3,1)-.05 else 0)
        if m<0: persona(c,840,1120,.42,t,'#1f4e9c',(.6,.6),bocca=-2,occhi='f')
        else: persona(c,840+(4*math.sin(t*40) if m<.4 else 0),1120,.42,t,'#1f4e9c',(.05,.05),bocca=.5,occhi='g',gx=-1)
        casco(c,840,1120-(60*max(0,math.sin(cl(m/.3)*math.pi)) if m>0 else 0),t)
        if m>0:
            p=back(m/.28); c.save(); c.translate(540+FX*1.12,1060+FY*1.12-572); c.scale(p,p); bandiera(c,-130,-90,260,172,'se',t); c.restore()
            p=back((m-.18)/.25) if m>.18 else 0
            if p>0: c.save(); c.translate(790,520); c.rotate(-.06); c.scale(p,p); txt(c,'OPS.',0,0,170,'#ff5a4f',st='#ffffff',sw=26); c.restore()
    if i==4:
        entra(c,e); notte(c,t,('#152046','#2b3f7c','#5a6fae')); mare(c,t)
        p=ease((t-T(4,2))/1.0) if t>T(4,2) else 0
        # ogni curva a suo tempo: prima attorno al faro, poi la compensazione
        g1=ease((t-T(4,2))/.75); g2=ease((t-T(4,2,.55))/.75); global linea; vecchia=linea
        def linea(_):
            return curva(g1,g2)
        scoglio(c,t,p=1,s=1.16); linea=vecchia
        if t<T(4,1): p=back(e/.3); c.save(); c.translate(540,450); c.scale(p,p); txt(c,'1985',0,0,210,'#ffffff',st=INK,sw=44); c.restore()
        else: etich(c,t,1,1,y=318)
        if t>T(4,3):
            p=back((t-T(4,3))/.3); 
            for x in(160,880): c.save(); c.translate(x,560); c.scale(p,p); rr(c,-130,-46,260,92,22); col(c,'#2f9e6e'); c.fill_preserve(); st(c,9); txt(c,'= uguale',0,18,48,'#ffffff'); c.restore()
    if i in(5,6):
        entra(c,e) if i==5 else None; t0=S[5][0]; D=S[5][1]-S[5][0]; notte(c,t,('#0c1533','#2a2360','#5a3f86')); mare(c,t); 
        A=T(5,1); B=T(5,2,.2); Cc=T(5,3)   # mezzanotte finlandese, il passo, mezzanotte svedese
        for n in range(9):
            for base_,x0,kk in((A,800,('#ffe27a','#8fd0ff')),(Cc,250,('#fdcb2e','#ff8a7a'))):
                u=(t-base_-n*.33)/.85; 
                if base_==A and t>B+.1 and i==5 and n>2: continue
                fuochi(c,x0+[0,-90,80,-40,110][n%5],600+[0,90,-60,120,30][n%5],u,kk[n%2])
        scoglio(c,t,p=1,f=1,luce=0,cy=1090)
        FI,SE=(815,1078),(560,1262)   # dalla parte finlandese, dalla parte svedese (verificato sulla linea)
        q=ease((t-B)/.35)
        if i==6: f=((t-S[6][0])*1.4)%2; q=1-ease(f/.35) if f<1 else ease((f-1)/.35); h=cl((f%1)/.35)
        else: h=cl((t-B)/.35)
        x,yp=lerp(FI[0],SE[0],q),lerp(FI[1],SE[1],q)-110*math.sin(math.pi*h)
        cin=(A<t<B) or t>Cc
        persona(c,x,yp,.46,t,'#c2418f',(.05,.75+.2*math.sin(t*8) if cin else .15),bocca=-2 if cin else 0,occhi='f' if cin and i==5 else 'n',gx=0 if cin else -1)
        bicchiere(c,x+(98 if cin else 84),yp-(300+20*math.sin(t*8) if cin else 200),.8,.12)
        mz=t>=A
        hs='22:59' if t<A else '23:00' if t<B else '23:59' if t<Cc else '00:00'; hf='23:59' if t<A else '00:00' if t<B else '00:59' if t<Cc else '01:00'
        orologio(c,200,400,hs,back(e/.3) if i==5 else 1,'#fdcb2e'); orologio(c,870,400,hf,(back((e-.12)/.3) if e>.12 else 0) if i==5 else 1,'#9fc4ff')
        for x_,n in((200,'SVEZIA'),(870,'FINLANDIA')): txt(c,n,x_,526,46,'#ffffff',st=INK,sw=15)
eff=[(0,'pop'),(T(0,0,.62),'pop'),(T(0,2,.1),'whoosh'),(T(0,2,.8),'ding'),(S[1][0],'whoosh'),(T(1,2),'pop'),(T(1,3),'pop'),(S[2][0],'whoosh'),(T(2,1),'pop')]+[(T(2,2)-.2+n*.17,'thud') for n in range(4)]+[(S[3][0],'ding'),(T(3,1),'whoosh'),(T(3,1,.45),'thud'),(S[4][0],'whoosh'),(T(4,2),'whoosh'),(T(4,2,.55),'whoosh'),(T(4,3),'ding'),(S[5][0],'whoosh'),(T(5,1),'ding'),(T(5,2,.2),'boing'),(T(5,3),'ding')]
KS={'faro','confine','svedese','finlandese','märket','1885','finlandesi','linea','curva','due','unora',"un'ora",'capodanno','mezzanotte','sbagliata','terra'}
if __name__=='__main__':
    D=S[5][1]-S[5][0]; monta('faro',draw,vo,eff,'Mas Cafe',4,[0.02,2.8,T(0,2,.9),S[1][0]+.5,T(1,3,.8),S[2][0]+.5,T(2,1,.5),T(2,2,.3),T(2,2,1),S[3][0]+.4,T(3,1,.95),S[4][0]+.5,T(4,2,.4),T(4,2,1),T(4,3,.7),S[5][0]+D*.3,S[5][0]+D*.52,S[5][0]+D*.95],KS)
