"""Scene disegnate da noi, con i colori del quadro. Ogni funzione: (t, ...) -> fotogramma BGR 1080p."""
from motore import *
NAVY=(24,34,56);BLU=(46,68,106);AZZ=(110,140,176);ROSSO=(206,66,38);ARA=(232,138,48);OCRA=(222,172,78);CARTA=(240,226,196);VERDE=(66,122,100);NERO=(20,19,26);NEVE=(214,222,232);PELLE=(206,176,120)
# grana di pennello presa dal pavimento del quadro
_p=M['P'][0][OY+3300:OY+3840,OX+300:OX+1260].astype(np.float32).mean(2);_p=_p-cv2.GaussianBlur(_p,(0,0),18);TEX=cv2.resize(_p,(W,H))/125.;TEX=np.clip(1+TEX*.5,.8,1.2)[...,None].astype(np.float32)
def pitt(fr,vig=True):
    f=fr.astype(np.float32)*TEX
    if vig:f*=VIG3
    return np.clip(f,0,255).astype(np.uint8)
def piatto(rgb):return np.full((H,W,3),rgb[::-1],np.uint8)
def sfum(a,b,y0=0,y1=H):
    k=np.clip((np.arange(H)-y0)/(y1-y0),0,1)[:,None,None];return np.repeat((np.array(a[::-1])*(1-k)+np.array(b[::-1])*k),W,1).astype(np.uint8)
def tela(fr,fn,op=1.):
    T=Tela();fn(T.c);T.su(fr,op);return fr
def po(c,P,rgb,a=1.,chiudi=True):
    c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]]
    if chiudi:c.close_path();col(c,rgb,a);c.fill()
def li(c,P,rgb,sp,a=1.):
    c.new_path();c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.set_line_width(sp);col(c,rgb,a);c.stroke()
def ret(c,x,y,w,h,rgb,a=1.,r=0):
    c.new_path()
    if r:
        for (cx,cy,q) in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(cx,cy,r,math.radians(q),math.radians(q+90))
        c.close_path()
    else:c.rectangle(x,y,w,h)
    col(c,rgb,a);c.fill()
def ce(c,x,y,r,rgb,a=1.,ry=None):
    c.save();c.translate(x,y);c.scale(r,ry or r);c.new_path();c.arc(0,0,1,0,7);c.restore();col(c,rgb,a);c.fill()
def curva(c,P,rgb,sp,a=1.):
    c.new_path();c.move_to(*P[0])
    for i in range(1,len(P)-1):
        m=((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2);c.curve_to(P[i][0],P[i][1],P[i][0],P[i][1],*m)
    c.line_to(*P[-1]);c.set_line_width(sp);col(c,rgb,a);c.stroke()
def fascia(c,y,am,sp,rgb,t,fase,x0=-60,x1=W+60,a=1.,lam=520):
    curva(c,[(x,y+am*math.sin(x/lam*2+fase+t*.25)+am*.5*math.sin(x/lam*4.3+fase*2)) for x in range(x0,x1+1,60)],rgb,sp,a)
def persona(c,x,y,s=1.,rgb=NERO,passo=None,giu=0.,br=(.25,-.25),cap=None,lato=1,luce=None,gon=False):
    """omino di profilo/spalle: y = piedi; passo = fase della camminata; giu = testa bassa; br = angoli delle braccia (0 = giù)"""
    c.save();c.translate(x,y);c.scale(s*lato,s)
    def corpo(rgb):
        k=0 if passo is None else math.sin(passo)*.5
        for q in (k,-k):li(c,[(0,-150),(math.sin(q)*70,-78+abs(q)*8),(math.sin(q)*95-abs(q)*22,0)],rgb,34);li(c,[(math.sin(q)*95-abs(q)*22,-2),(math.sin(q)*95-abs(q)*22+24,-2)],rgb,22)
        po(c,[(-44,-140),(-50,-300),(-26,-334),(26,-334),(50,-300),(46,-140)],rgb)
        if gon:po(c,[(-40,-200),(-78,-40),(78,-40),(40,-200)],rgb)
        for q,sx in zip(br,(-40,40)):
            e=(sx+math.sin(q)*70,-312+math.cos(q)*70);m=(e[0]+math.sin(q*1.25)*66,e[1]+math.cos(q*1.25)*66);li(c,[(sx,-312),e,m],rgb,27)
        li(c,[(0,-330),(giu*22,-356)],rgb,30);ce(c,giu*36,-384+abs(giu)*16,37,rgb,1,43)
        hx,hy=giu*36,-384+abs(giu)*16
        if cap=='cilindro':ret(c,hx-34,hy-104,68,76,rgb);ret(c,hx-56,hy-36,112,13,rgb)
        if cap=='berretto':ce(c,hx,hy-24,42,rgb,1,24);ret(c,hx,hy-24,58,11,rgb)
        if cap=='cappuccio':ce(c,hx,hy-4,46,rgb,1,52)
        if cap=='bombetta':ce(c,hx,hy-34,37,rgb,1,34);ret(c,hx-52,hy-36,104,12,rgb)
        if cap=='capelli':ce(c,hx-8,hy-8,46,rgb,1,50);ce(c,hx-30,hy+16,26,rgb,1,44)
    if luce:
        c.save();c.translate(-5,-4);corpo(luce);c.restore()
    corpo(rgb);c.restore()
def neve(c,t,n=130,seme=4,a=.8,v=130):
    rg=np.random.default_rng(seme)
    for q in rg.random((n,4)):ce(c,(q[0]*W+40*math.sin(t+q[3]*7)+t*30)%W,(q[1]*(H+40)+t*v*(.5+q[2]))%(H+40)-20,2+q[2]*4,(240,244,250),a)
MINI=cv2.resize(M['P'][2][OY//4:(OY+QH)//4,OX//4:(OX+QW)//4],(800,993),interpolation=cv2.INTER_AREA)
def attacca(fr,im,cx,cy,w,ang=0.,op=1.,sx=1.,bordo=None,ombra=True):
    """incolla un'immagine ruotata, sx = larghezza (per girarla)"""
    h0,w0=im.shape[:2];s=w/w0;a=math.radians(ang);ca,sa=math.cos(a),math.sin(a);X=s*max(.004,abs(sx))
    A=np.float32([[ca*X,-sa*s,0],[sa*X,ca*s,0]]);A[:,2]=(cx-(A[0,0]*w0/2+A[0,1]*h0/2),cy-(A[1,0]*w0/2+A[1,1]*h0/2))
    if bordo is not None:
        im=im.copy();b=max(2,int(bordo[1]/s));cv2.rectangle(im,(0,0),(w0-1,h0-1),bordo[0][::-1],b)
    m=cv2.warpAffine(np.full((h0,w0),255,np.uint8),A,(W,H),flags=cv2.INTER_AREA);r=np.where(m.any(1))[0];q=np.where(m.any(0))[0]
    if len(r)==0 or len(q)==0:return fr
    if ombra:
        o=cv2.GaussianBlur(cv2.resize(cv2.warpAffine(m,np.float32([[1,0,14],[0,1,20]]),(W,H)),(W//4,H//4)),(0,0),5);o=cv2.resize(o,(W,H));fr[:]=(fr*(1-o[...,None]/255.*.5*op)).astype(np.uint8)
    y0,y1,x0,x1=r[0],r[-1]+1,q[0],q[-1]+1;p=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR);k=m[y0:y1,x0:x1,None]/255.*op
    fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-k)+p[y0:y1,x0:x1]*k).astype(np.uint8);return fr
# ---------- cielo
def vulcano(t,D):
    fr=sfum((40,26,44),(226,104,44),0,700)
    def f(c):
        for i,(y,r) in enumerate(((90,ROSSO),(170,ARA),(260,(180,50,34)),(350,ROSSO),(430,OCRA),(500,ARA))):fascia(c,y,26,46-i*3,r,t*2,i*1.3,a=.55)
        g=ss(t/2.2)
        rg=np.random.default_rng(2)
        for i in range(60):
            u=(i/60);h=u*g;x=960+(rg.random()-.5)*(120+620*h**1.6)+30*math.sin(t+i);y=560-560*h;ce(c,x,y,34+96*h,(58-int(20*u),44,50),.9)
        for i in range(26):
            v=(t*.9+i/26)%1;q=(rg.random()-.5)*1.5;ce(c,960+q*420*v,560-420*v+520*v*v,7*(1-v)+2,(255,190,80),1-v)
        ret(c,0,800,W,280,(34,44,70))
        for i in range(9):fascia(c,815+i*32,6,7,(ARA if i%2 else BLU),t*4,i*2,a=.5)
        po(c,[(470,806),(700,700),(860,560),(905,548),(1015,548),(1060,560),(1230,702),(1460,806)],(26,20,28))
        po(c,[(905,548),(1015,548),(1000,566),(980,640),(962,570),(940,612),(925,566)],(255,150,50))
    return pitt(tela(fr,f))
def madreperla(t,D):
    fr=sfum((10,16,38),(70,72,104),0,820).astype(np.float32)
    yy2=yy+34*np.sin(xx/310+t*.35)+17*np.sin(xx/127-t*.5)+.10*(xx-960)
    for y0,h,f0 in ((250,88,0.),(400,60,1.9),(520,42,3.7)):
        d=(yy2-y0)/h;e=np.exp(-d*d*1.4)*(.65+.35*np.sin(xx/240+f0*2+t*.4));q=d*2.3+xx/520+f0+t*.3
        fr+=e[...,None]*np.stack([125+52*np.cos(q+2.2),118+50*np.cos(q+4.2),128+56*np.cos(q)],-1)*.85*ss(t/1.5)
    fr=np.clip(fr,0,255).astype(np.uint8)
    def f(c):
        po(c,[(0,820),(240,740),(520,800),(820,716),(1180,790),(1500,730),(1920,800),(1920,1080),(0,1080)],(14,18,34))
        rg=np.random.default_rng(5)
        for i in range(46):ce(c,300+rg.random()*1400,850+rg.random()*70,3.4,(255,206,120),.9)
    return pitt(tela(fr,f))
# ---------- macchie
def quadri_neve(t,D):
    fr=sfum((120,138,166),(196,206,222),0,640)
    def f(c):
        for x,h in ((120,330),(300,420),(1560,400),(1740,320),(1860,440)):po(c,[(x-90,690),(x,690-h),(x+90,690)],(44,66,76));po(c,[(x-40,690-h*.55),(x,690-h),(x+40,690-h*.55)],NEVE)
        ret(c,0,680,W,400,(226,232,240))
        ret(c,520,330,26,400,(74,54,44));ret(c,1380,330,26,400,(74,54,44));po(c,[(450,350),(960,215),(1480,350),(1480,378),(960,246),(450,378)],(92,66,50));po(c,[(440,350),(960,192),(1490,350),(960,222)],(244,247,252))
        for i,(x,w,h,P) in enumerate(((660,210,270,(ROSSO,OCRA,BLU)),(950,260,330,(VERDE,BLU,CARTA)),(1230,190,250,(ARA,NAVY,ROSSO)))):
            ret(c,x-w/2,760-h,w,h,(60,44,36));ret(c,x-w/2+10,770-h,w-20,h-20,P[0])
            c.save();c.rectangle(x-w/2+10,770-h,w-20,h-20);c.clip()
            for j in range(5):fascia(c,800-h+j*h/5,14,24,P[1+j%2],0,i+j,int(x-w/2)-60,int(x+w/2)+60,.9,130)
            c.restore();po(c,[(x-w/2-20,770),(x-w/2+20,738),(x,752),(x+w/2-10,734),(x+w/2+24,770)],(240,244,250))
        for q in range(6):fascia(c,810+q*48,8,5,(196,206,222),0,q*2,a=.7)
        neve(c,t,150)
    return pitt(tela(fr,f))
def gabbiano(c,x,y,s,t,rgb=(236,238,240)):
    b=math.sin(t*9)*34
    for d in (-1,1):curva(c,[(x,y),(x+d*46*s,y-(22+b)*s),(x+d*96*s,y-(34+b*1.2)*s),(x+d*150*s,y-(6+b*1.5)*s)],rgb,15*s)
    ce(c,x+4*s,y+4*s,30*s,rgb,1,17*s);po(c,[(x+30*s,y-3*s),(x+54*s,y+5*s),(x+30*s,y+10*s)],ARA)
def scienziato(t,D,tO,tC):
    """cammina a testa bassa: prima l'Opera, poi il castello (tempi locali)"""
    fr=sfum((132,152,178),(222,206,176),0,760);sc=ss((t-tC+.5)/1.0)*1500
    def f(c):
        for y in (120,210,300):fascia(c,y,16,26,(236,226,206),t,y,a=.35)
        c.save();c.translate(-sc,0)
        ret(c,-60,730,3600,360,(150,156,160));ret(c,-60,730,3600,10,(196,200,202))
        po(c,[(180,730),(700,470),(1120,470),(1120,392),(1360,392),(1360,520),(1560,730)],(242,244,246));po(c,[(700,470),(1120,470),(1120,560),(620,560)],(86,118,140));po(c,[(180,730),(700,470),(620,600),(420,730)],(224,228,232))
        po(c,[(1900,730),(1900,560),(2010,560),(2010,380),(2060,320),(2110,380),(2110,560),(2420,560),(2420,420),(2480,345),(2540,420),(2540,560),(2700,560),(2700,730)],(136,96,78));po(c,[(1996,384),(2060,300),(2124,384)],VERDE);po(c,[(2404,424),(2480,330),(2556,424)],VERDE)
        for x in range(1950,2660,90):ret(c,x,610,30,52,(70,52,48))
        for i,x in enumerate((230,360,1480,1750,2900)):persona(c,x,800,.62,(74,84,104),None,0,(.2,-1.9) if i%2 else (1.9,-.2),'berretto' if i%2 else 'capelli',1 if i%2 else -1)
        rg=np.random.default_rng(7)
        for x in (980,2330):
            for i in range(9):ce(c,x+(rg.random()-.5)*110,936+(rg.random()-.5)*26,5+rg.random()*15,(248,248,244),1,4+rg.random()*8)
        c.restore()
    tela(fr,f)
    fermo=(tO+.3<t<tC-.6) or t>tC+.5
    x=760+min(1,t/max(.1,tO+.2))*110 if t<tO+.3 else 870
    def g(c):
        persona(c,x,960,1.25,(34,46,74),None if fermo else t*7,1.5,(1.05,.75) if fermo else (.5,.3),'capelli',1,(120,136,160))
        if fermo:
            for q in (1,):li(c,[(x+118,770),(x+150,900)],(230,230,226),7);ret(c,x+134,892,34,42,(236,240,244),.85,6)
    tela(fr,g);return pitt(fr)
def anelli(c,x,y,R,tipo,u,rgb=(220,236,255)):
    P={'cera':(.34,.40,.62,.70,.93),'uccello':(.20,.29,.46,.53,.78,.85)}[tipo]
    ce(c,x,y,R*1.06,(12,16,30));ce(c,x,y,R*.07,rgb)
    for i,p in enumerate(P):
        q=ss(u*1.8-i*.13)
        if q>0:c.new_path();c.arc(x,y,R*p,-1.57,-1.57+6.284*q);c.set_line_width(9 if i in(0,2) else 5);col(c,rgb,.95 if i in(0,2) else .6);c.stroke()
def raggio(t,D,tR):
    fr=piatto((16,20,38))
    def f(c):
        for i in range(12):ret(c,0,i*96,W,2,(40,54,88),.6)
        ret(c,60,440,330,200,(84,98,124),1,18);ret(c,380,500,60,80,(120,136,164),1,8);ret(c,100,480,150,20,(200,70,50));posx=960
        for i in range(9):
            q=i*.9;ce(c,posx+22*math.cos(q*2.1),540+16*math.sin(q*3.3),17,(238,232,212))
        u=ss((t-.5)/.5)
        if u>0:
            for w,a in ((46,.18),(24,.35),(9,1)):li(c,[(440,540),(440+480*u,540)],(130,210,255),w,a)
        v=ss((t-1.)/.6)
        if v>0:
            for k in (-3,-2,-1,1,2,3):li(c,[(985,540),(985+440*v,540+k*92*v)],(130,210,255),5,.55)
            ret(c,1430,190,36,700,(84,98,124),1,8);anelli(c,1668,540,205,'cera',(t-1.3)/1.4)
    return pitt(tela(fr,f))
def confronto(t,D,tR,tU):
    """tR: arriva il risultato; tU: la cera"""
    fr=piatto((16,20,38))
    def f(c):
        for i,(x,k) in enumerate(((330,'cera'),(960,'uccello'),(1590,'cera'))):
            u=1 if i==0 else (t-tR+.6)/1.2 if i==1 else (t-tU)/1.2
            if i<2 or t>tU:anelli(c,x,470,235,k,u)
            else:ce(c,x,470,250,(24,30,52))
        if t>tR+.7:
            q=ss((t-tR-.7)/.3);li(c,[(800,310),(800+320*q,310+320*q)],ROSSO,22);q=ss((t-tR-1)/.3)
            if q>0:li(c,[(1120,310),(1120-320*q,310+320*q)],ROSSO,22)
        if t>tU+.9:
            for x in (330,1590):c.new_path();c.arc(x,470,268,0,6.3);c.set_line_width(14);col(c,ORO,ss((t-tU-.9)/.4));c.stroke()
    fr=pitt(tela(fr,f))
    for x,s in ((330,'la macchia'),(960,'un uccello')):posa(fr,testo(s,72,wg=700,al='c'),x,810,1,True)
    posa(fr,testo('la cera' if t>tU else '?',72,wg=700,al='c',col=ORO),1590,810,1,True);return fr
# ---------- candela
def fiamma(c,x,y,s,t,k=1.):
    a=math.sin(t*11)*5+math.sin(t*17)*3;a=a*k+(1-k)*60
    if k<.08:return
    for r,rgb,al in ((190,(255,170,60),.10),(120,(255,180,70),.14),(66,(255,200,90),.2)):ce(c,x,y-46*s,r*s*k,rgb,al)
    for q,rgb in ((1,(255,150,40)),(.62,(255,226,130)),(.3,(255,252,230))):
        c.new_path();c.move_to(x-22*s*q,y-8);c.curve_to(x-30*s*q,y-46*s*q,x+a*q-6,y-70*s*q*k,x+a*q,y-112*s*q*k);c.curve_to(x+a*q+6,y-70*s*q*k,x+30*s*q,y-46*s*q,x+22*s*q,y-8);c.close_path();col(c,rgb);c.fill()
def candela(t,D,tS):
    """studio di sera; tS: soffio, la cera schizza sul quadro"""
    fr=(np.stack([26+0*xx,20+0*xx,24+0*xx],-1)+np.exp(-(((xx-620)/640)**2+((yy-560)/470)**2))[...,None]*np.array([22,70,122])*(1+.05*math.sin(t*13))*(1 if t<tS+.5 else max(.35,1-(t-tS-.5)*.8))).clip(0,255).astype(np.uint8)
    attacca(fr,MINI,1420,520,640,3)
    lum=np.exp(-(((xx-620)/900)**2+((yy-560)/640)**2))[...,None];q=1 if t<tS+.5 else max(.45,1-(t-tS-.5)*.7);fr=(fr*(.32+.8*lum*q)).clip(0,255).astype(np.uint8)
    def f(c):
        ret(c,0,900,1000,180,(54,36,30));ret(c,0,896,1000,8,(120,80,50))
        ret(c,500,870,240,26,(150,110,56),1,10);ret(c,570,560,100,312,(238,226,196),1,10);po(c,[(570,580),(560,690),(580,700),(590,585)],(250,240,214));po(c,[(660,580),(676,650),(660,664)],(250,240,214))
        li(c,[(620,562),(620,540)],(40,30,30),7);fiamma(c,620,546,1.35,t,1 if t<tS else max(0,1-(t-tS)*2.2))
        if tS<t<tS+.7:
            for i in range(4):li(c,[(120,470+i*36),(120+380*min(1,(t-tS)*3),470+i*36+8*math.sin(t*9+i))],(210,220,236),7,.5*(1-(t-tS)/.7))
        rg=np.random.default_rng(3)
        for i in range(26):
            u=(t-tS-.1)/.55;X,Y=(1500+rg.random()*150,600+rg.random()*190) if i%6 else (1335+rg.random()*20,660+rg.random()*50)
            if u>0:
                v=min(1,u);x=640+(X-640)*v;y=550+(Y-550)*v-190*math.sin(v*3.14)*(1-.3*i/26);ce(c,x,y,4+rg.random()*5,(250,246,236),1,(5+rg.random()*(9 if u>1 else 3)))
    return pitt(tela(fr,f))
# ---------- furto
def furto(t,K):
    """K: tempi locali di arriva, cade, sale, rompe, scivola, fine"""
    fr=sfum((16,24,50),(58,76,116),0,800)
    def f(c):
        for y in (120,250,370):fascia(c,y,20,24,(66,84,126),t,y,a=.45)
        ret(c,330,200,1000,640,(112,72,62));ret(c,330,200,1000,34,(152,110,92));ret(c,300,176,1060,30,(170,130,108))
        for i,x in enumerate((420,640,860,1080)):
            for y in (300,570):
                if (i,y)==(2,300):continue
                ret(c,x,y,130,170,(38,40,60));ret(c,x+60,y,8,170,(152,110,92));ret(c,x,y+80,130,8,(152,110,92))
        ret(c,860,300,130,170,(255,206,120) if t>K['rompe'] else (52,56,80))
        if t<K['rompe']:ret(c,920,300,8,170,(152,110,92));ret(c,860,380,130,8,(152,110,92))
        else:
            for P in ([(860,300),(890,300),(860,340)],[(990,300),(990,352),(966,300)],[(860,470),(860,430),(884,470)],[(990,470),(956,470),(990,436)]):po(c,P,(60,70,100))
        ret(c,0,840,W,240,(206,216,232));ret(c,0,836,W,9,(236,240,248))
        for q in range(5):fascia(c,880+q*42,7,5,(170,184,208),0,q*2,a=.7)
    tela(fr,f)
    B,A=(1180,900),(925,470)       # piede e cima della scala
    pt=lambda u:(B[0]+(A[0]-B[0])*u,B[1]+(A[1]-B[1])*u)
    def scala(c,b,a,rgb=(196,150,84)):
        dx,dy=a[0]-b[0],a[1]-b[1];L=math.hypot(dx,dy);nx,ny=-dy/L*26,dx/L*26
        for s in (-1,1):li(c,[(b[0]+s*nx,b[1]+s*ny),(a[0]+s*nx,a[1]+s*ny)],rgb,10)
        for i in range(1,12):x,y=b[0]+dx*i/12,b[1]+dy*i/12;li(c,[(x-nx,y-ny),(x+nx,y+ny)],rgb,8)
    R1=(36,40,60);R2=(28,30,46);LU=(120,136,170)
    def g(c):
        if t<K['arriva']:
            u=t/K['arriva'];x=1920-740*u+0;y=960
            persona(c,x+330,y,.8,R2,t*13,.4,(1.3,1.3),'cappuccio',-1,LU);persona(c,x+20,y,.8,R1,t*13+1,.4,(1.3,1.3),'cappuccio',-1,LU);scala(c,(x+400,y-190),(x-70,y-200))
        else:
            scala(c,B,A)
            if K.get('via'):neve(c,t,80,6,.8);return
            persona(c,1330,960,.8,R2,None,0,(1.6,1.9) if t<K['cade'] or t>K['cade']+1.6 else (2.6,2.5),'cappuccio',-1,LU)
            tc=K['cade']
            if t<tc:p=pt(.62*ss((t-K['arriva'])/max(.2,tc-K['arriva'])));persona(c,p[0]+22,p[1]+40,.72,R1,t*9,0,(2.7,2.4),'cappuccio',-1,LU)
            elif t<tc+.55:
                u=(t-tc)/.55;p=pt(.62);c.save();c.translate(p[0]-10-230*u,p[1]-60+(900-p[1])*u*u);c.rotate(-1.45*u);persona(c,0,140,.72,R1,t*14,0,(2.2,-2.4),'cappuccio',-1,LU);c.restore()
            elif t<K['sale']:
                c.save();c.translate(770,930);c.rotate(-1.45);persona(c,0,150,.72,R1,None,0,(2.2,-1.2),'cappuccio',-1,LU);c.restore()
                for i in range(12):q=min(1,(t-tc-.55)/.5);ce(c,770+(i-6)*34*q,925-90*math.sin(q*3.1)*(1+(i%3)*.4),9*(1.2-q),(240,244,250),1-q*.7)
            elif t<K['rompe']+.3:p=pt(min(.93,.93*ss((t-K['sale'])/max(.3,K['rompe']-K['sale']))));persona(c,p[0]+22,p[1]+40,.72,R1,t*9,0,(2.7,2.4),'cappuccio',-1,LU)
        if K['rompe']<t<K['rompe']+.8:
            rg=np.random.default_rng(1);u=t-K['rompe']
            for i in range(22):ce(c,925+(rg.random()-.5)*380*u*2,390+(rg.random()-.6)*170*u+520*u*u,4+rg.random()*6,(220,232,250))
        neve(c,t,80,6,.8)
    tela(fr,g)
    if t>K['scivola']:
        u=(t-K['scivola'])/1.3;v=ss(u) if u<1 else 1;p=pt(1.02-1.0*v);attacca(fr,MINI,p[0],p[1]-60,170,-30*min(1,v*3)*(1 if v<.95 else .4))
    return pitt(fr)
def orologio(fr,u,op,x=1560,y=620,R=190):
    def f(c):
        ce(c,x+10,y+14,R+22,(0,0,0),.4);ret(c,x-24,y-R-64,48,50,OCRA,1,8);ce(c,x,y,R+20,OCRA);ce(c,x,y,R,(250,243,228))
        c.new_path();c.move_to(x,y);c.arc(x,y,R*.93,-1.571,-1.571+6.283*50/60*u);c.close_path();col(c,ROSSO,.85);c.fill()
        for i in range(12):a=i*.5236;li(c,[(x+R*.84*math.cos(a),y+R*.84*math.sin(a)),(x+R*.95*math.cos(a),y+R*.95*math.sin(a))],NERO,6)
        a=-1.571+6.283*50/60*u;li(c,[(x,y),(x+R*.82*math.cos(a),y+R*.82*math.sin(a))],NERO,9);ce(c,x,y,13,NERO)
    tela(fr,f,op);return fr
def cartolina(t,D,tT):
    """parete vuota, la cartolina plana giù"""
    fr=np.clip(np.array([64,48,38])*(.5+np.exp(-(((xx-960)/800)**2+((yy-400)/500)**2))[...,None]*1.0),0,255).astype(np.uint8)
    def f(c):
        ret(c,560,30,800,560,(88,96,120),.55);c.new_path();c.rectangle(560,30,800,560);c.set_line_width(4);col(c,(150,156,170),.5);c.set_dash([16,14]);c.stroke();c.set_dash([])
        li(c,[(930,30),(925,86),(938,120)],(200,200,206),4);li(c,[(985,30),(992,74)],(200,200,206),4)
    tela(fr,f);pitt(fr)
    im=np.full((620,1000,3),(214,234,244),np.uint8);im=(im*TEX[:620,:1000]).clip(0,255).astype(np.uint8);cv2.rectangle(im,(18,18),(981,601),(60,90,170),3)
    from PIL import Image as I2
    a=I2.fromarray(im[:,:,::-1]);d=ImageDraw.Draw(a);n=int(len('Grazie per la\nscarsa sorveglianza')*min(1,max(0,(t-tT)/1.4)));s='Grazie per la\nscarsa sorveglianza'[:n]
    d.multiline_text((90,190),s,font=font(CI,118),fill=(38,52,110),spacing=22);im=np.asarray(a)[:,:,::-1].copy()
    u=ss(t/.9);return attacca(fr,im,960+260*(1-u),-340+(640+340)*u,900,-22*(1-u)-4)
# ---------- poliziotto
def tessera(t,D,tG):
    """biglietto da visita che si gira: finto compratore -> poliziotto (tG)"""
    fr=sfum((38,44,66),(18,22,38));tela(fr,lambda c:[fascia(c,120+i*150,30,40,BLU,t,i,a=.25) for i in range(7)])
    q=(t-tG)/.5;sx=1 if q<=0 else math.cos(min(1,q)*math.pi);lato=0 if sx>0 else 1
    im=np.full((560,960,3),((222,238,246),(74,44,30))[lato],np.uint8)[...,::1];im=(im*TEX[:560,:960]).clip(0,255).astype(np.uint8)
    a=Image.fromarray(im[:,:,::-1]);d=ImageDraw.Draw(a)
    if lato==0:
        d.rectangle((60,70,900,78),fill=ROSSO);d.text((60,120),'Christopher Roberts',font=font(FR,82,700),fill=(30,34,52));d.text((60,240),'compra quadri per un museo',font=font(CS,58),fill=(70,74,96));d.text((60,312),'della California',font=font(CS,58),fill=(70,74,96))
    else:
        d.text((60,70),'Nome falso.',font=font(CI,64),fill=(230,200,140));d.text((60,170),'Charles Hill',font=font(FR,112,800),fill=ORO);d.text((60,330),'poliziotto, Scotland Yard',font=font(CS,64),fill=(244,238,226))
    im=np.asarray(a)[:,:,::-1].copy();attacca(fr,im,960,500,1080,-3,1,abs(sx));return pitt(fr,False)
def casa(t,D):
    fr=sfum((86,120,160),(232,196,140),0,640)
    def f(c):
        for y,r in ((110,ARA),(200,CARTA),(300,ARA)):fascia(c,y,22,30,r,t,y,a=.4)
        po(c,[(0,640),(300,560),(760,610),(1200,540),(1920,620),(1920,700),(0,700)],(50,72,92));ret(c,0,660,W,200,(58,88,124))
        for i in range(7):fascia(c,680+i*24,5,6,(OCRA if i%2 else AZZ),t*4,i*2,a=.5)
        po(c,[(0,860),(500,800),(1920,830),(1920,1080),(0,1080)],(74,92,66));ret(c,820,500,620,350,(238,232,216))
        for i in range(12):ret(c,820,520+i*28,620,3,(200,192,176))
        po(c,[(770,510),(1130,330),(1490,510)],(150,58,42));ret(c,900,580,120,130,(56,74,96));ret(c,1240,580,120,130,(56,74,96));ret(c,1080,610,110,240,(92,60,46))
        for x in (900,1240):ret(c,x+56,580,8,130,CARTA);ret(c,x,640,120,8,CARTA)
        persona(c,600,930,.8,(34,40,62),None,0,(.2,-.2),'bombetta',1);persona(c,700,940,.8,(40,34,44),None,0,(.2,-1.2),'berretto',1)
    return pitt(tela(fr,f))
def _retro():
    """retro del cartone: schizzo abbandonato (nostra interpretazione libera)"""
    im=np.full((993,800,3),(98,142,176),np.uint8);im=(im*cv2.resize(TEX,(800,993))[...,None]).clip(0,255).astype(np.uint8);b=np.zeros((993,800,4),np.uint8);c=cairo.Context(cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,800,993));c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i,(y,r) in enumerate(((70,ROSSO),(120,OCRA),(178,ROSSO),(236,(120,130,120)))):fascia(c,y,16,26,r,0,i,40,640 if i%2 else 760,.62,300)
    for q in ([(0,470),(420,760),(800,960)],[(0,530),(380,810),(640,993)]):curva(c,q,(70,56,60),13,.75)
    curva(c,[(30,300),(300,330),(420,300),(620,350),(790,330)],(60,80,120),15,.6)
    x=300;curva(c,[(x-20,560),(x-52,500),(x-46,430),(x,396),(x+48,430),(x+52,500),(x+18,566),(x-20,560)],(60,48,54),10,.8);curva(c,[(x-20,566),(x-96,640),(x-120,820),(x-96,990)],(60,48,54),12,.7);curva(c,[(x+20,566),(x+90,640),(x+104,820),(x+84,990)],(60,48,54),12,.7)
    k=b[...,3:]/255.;im=(im*(1-k)+b[...,:3]*1.0).clip(0,255).astype(np.uint8);cv2.rectangle(im,(0,0),(799,992),(60,92,120),8);return im
RETRO=_retro()
def cantina(t,tL,tG,front=True):
    """tL: via il lenzuolo; tG: si gira"""
    g=np.exp(-(((xx-960)/620)**2+((yy-470)/560)**2))[...,None];fr=np.clip(np.array([22,20,22])+g*np.array([40,74,104])*(1+.02*math.sin(t*20)),0,255).astype(np.uint8)
    def f(c):
        for y in range(0,900,90):
            for x in range(-(y//90%2)*90,W,180):c.new_path();c.rectangle(x+3,y+3,174,84);c.set_line_width(3);col(c,(20,16,18),.55);c.stroke()
        ret(c,0,900,W,180,(48,36,32));li(c,[(960,0),(960,60)],(20,18,20),6);ce(c,960,76,24,(255,226,150));ce(c,960,76,70,(255,226,150),.18)
    pitt(tela(fr,f))
    q=(t-tG)/.7;sx=1 if q<0 else abs(math.cos(min(1,q)*math.pi));im=RETRO if q<.5 else MINI;attacca(fr,im,960,560,640,0,1,sx)
    u=ss((t-tL)/.9)
    if u<1:
        def h(c):
            y0=140+980*u;P=[(560,y0+30),(620,y0-6),(800,y0+8),(980,y0-10),(1160,y0+6),(1310,y0-6),(1368,y0+34)];Q=[(1400,1010+500*u),(1290,985+500*u),(1120,1012+500*u),(960,988+500*u),(780,1012+500*u),(620,986+500*u),(520,1012+500*u)]
            po(c,P+Q,(48,84,150))
            for i in range(8):curva(c,[(590+i*102,y0+12),(580+i*106+16*math.sin(i*2),y0+420),(556+i*114,1000+500*u)],(30,58,112) if i%2 else (92,130,190),15,.7)
        tela(fr,h)
    return fr
def tribunale(t,D,tL,tN):
    """quattro condannati, tre escono (tL), il nome falso (tN)"""
    fr=sfum((70,76,96),(38,42,60))
    def f(c):
        ret(c,0,850,W,230,(56,48,50))
        for i in range(4):
            x=330+i*420;u=ss((t-tL-i*.25)/.8) if i<3 else 0;lib=i<3 and t>tL+i*.25+.4
            ret(c,x-150,240,300,610,(24,26,40));persona(c,x+ (0 if not lib else 0),846,1.18,(66,60,72) if not lib else (60,104,84),None,0,(.2,-.2),(None,'berretto','capelli',None)[i],1,(130,136,156) if not lib else (150,200,170))
            c.save();c.rectangle(x-160,230,320,630);c.clip()
            for k in range(7):ret(c,x-140+k*44,240-640*u,14,610,(150,156,172))
            ret(c,x-150,300-640*u,300,14,(150,156,172));ret(c,x-150,740-640*u,300,14,(150,156,172));c.restore();c.new_path();c.rectangle(x-150,240,300,610);c.set_line_width(12);col(c,(110,104,110));c.stroke()
    return pitt(tela(fr,f))
# ---------- frase
def giornale(t,D,tE,righe=('Un uomo serio, con un','cervello normale?','Impossibile, ormai.')):
    fr=piatto((52,44,46));im=np.full((900,1240,3),(206,226,236),np.uint8);im=(im*TEX[:900,:1240]).clip(0,255).astype(np.uint8);a=Image.fromarray(im[:,:,::-1]);d=ImageDraw.Draw(a)
    d.text((60,36),'Kristiania (oggi Oslo), 1895',font=font(CS,56),fill=(60,54,56));d.line((60,116,1180,116),fill=(60,54,56),width=5)
    f=font(FR,86,800);u=ss((t-tE)/1.3)
    for i,s in enumerate(righe):
        y=160+i*124;L=f.getlength(s);k=min(1,max(0,u*len(righe)-i))
        if k>0:d.rectangle((52,y+14,52+(L+16)*k,y+108),fill=(250,214,90))
        d.text((60,y),s,font=f,fill=(28,26,34))
    rg=np.random.default_rng(8)
    for cx in range(3):
        for r in range(9):d.rectangle((60+cx*390,560+r*34,60+cx*390+300+rg.integers(0,50),572+r*34),fill=(164,152,140))
    im=np.asarray(a)[:,:,::-1].copy();attacca(fr,im,960,560,1330*(1+.05*t/D),-2.5);return pitt(fr,False)
def dibattito(t,D,tM=None):
    """sala degli studenti; tM: si accende la persona in fondo (Munch)"""
    g=np.exp(-(((xx-520)/620)**2+((yy-380)/440)**2))[...,None];fr=np.clip(np.array([30,28,40])+g*np.array([50,96,140]),0,255).astype(np.uint8)
    def f(c):
        ret(c,0,0,W,40,(40,30,34));po(c,[(250,1080),(290,640),(760,640),(800,1080)],(96,60,44));ret(c,270,620,510,30,(134,86,58))
        for i,(P,q) in enumerate((((ROSSO,OCRA,BLU),1010),((VERDE,BLU,OCRA),1250),((BLU,ROSSO,ARA),1490))):
            ret(c,q,150,190,230,(120,86,50));ret(c,q+12,162,166,206,P[0]);c.save();c.rectangle(q+12,162,166,206);c.clip();[fascia(c,190+j*44,12,20,P[1+j%2],0,i+j,q-60,q+260,.9,110) for j in range(5)];c.restore()
        w=.25*math.sin(t*5);persona(c,520,850,1.25,(34,32,48),None,.2,(2.1+w,.5),'capelli',1,(214,170,110))
        rg=np.random.default_rng(4)
        for r in range(3):
            for i in range(9):
                x=860+i*128+r*44+rg.random()*20;y=690+r*120
                if (r,i)==(0,7) and tM is not None:
                    k=ss((t-tM)/.5);ce(c,x,y,46,tuple(int(a+(b-a)*k) for a,b in zip((44,42,60),ORO)));ce(c,x,y+100,72,tuple(int(a+(b-a)*k) for a,b in zip((36,34,50),(170,120,40))),1,66);continue
                ce(c,x,y+4*math.sin(t*2+i+r),46,(44+r*-8,42-r*8,60-r*10));ce(c,x,y+100,76,(36-r*6,34-r*6,50-r*8),1,66)
    fr=tela(fr,f)
    if tM is not None:
        k=ss((t-tM)/.5);m=np.exp(-(((xx-1766)/210)**2+((yy-690)/230)**2))[...,None];fr=(fr*(1-.55*k*(1-m))).astype(np.uint8)
    return pitt(fr)
# matita: maschera dei tratti di grafite, serve a rinforzarla a schermo (dichiarato nel video)
def _matita():
    x0,y0,x1,y1=640,560,1480,860;a=cv2.imread('urlo.jpg')[y0:y1,x0:x1].astype(np.float32);r=a[...,2]*.5+a[...,1]*.5;d=cv2.GaussianBlur(r,(0,0),12)-cv2.GaussianBlur(r,(0,0),1.1)
    m=np.clip((d-3.5)/9,0,1);X=np.arange(x0,x1);c=np.interp(X,[690,760,900,1000,1100,1200,1300,1395],[712,716,712,709,704,701,692,684]);k=np.clip((34-np.abs(np.arange(y0,y1)[:,None]-c[None]))/8,0,1)*((X>705)&(X<1400));return (m*k).astype(np.float32),x0,y0
MAT,MX,MY=_matita()
def matita(fr,cam,u,x=1.):
    """scurisce i tratti veri; x = fin dove (0..1), da sinistra"""
    if u<=0:return fr
    cx,cy,w=lim(cam);s=W/w;m=MAT if x>=1 else MAT*np.clip((x*760+65-np.arange(MAT.shape[1])[None])/20,0,1).astype(np.float32)
    k=cv2.warpAffine(m,np.float32([[s,0,W/2+s*(MX-cx)],[0,s,H/2+s*(MY-cy)]]),(W,H),flags=cv2.INTER_LINEAR)[...,None]*u*.86
    return (fr*(1-k)+np.array([44,22,24])*k).astype(np.uint8)
FRASE=matita(vista('P',(1055,715,860)).copy(),(1055,715,860),1.)[330:830]
SOSP=(('critico, 1895','cilindro',(.3,1.7)),('studente, 1895','capelli',(.3,2.3)),('visitatore','berretto',(.3,1.2)))
def bacheca(t,T,tt,scelta=None):
    """tt: quando compare ciascuno dei tre sospettati (assoluto); scelta: quanti barrati"""
    fr=piatto((116,78,52));fr=(fr*(1+.6*(TEX-1))).clip(0,255).astype(np.uint8);attacca(fr,FRASE,960,235,1240,0,bordo=((250,243,228),12))
    for i,(n,cap,br) in enumerate(SOSP):
        u=ss((T-tt[i])/.4)
        if u<=0:continue
        x=370+i*590;im=np.full((560,460,3),(214,232,242),np.uint8);im[24:440,24:436]=((86,64,46),(74,92,60),(54,58,120))[i];b=np.zeros((560,460,4),np.uint8);sf=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,460,560);c=cairo.Context(sf);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);c.rectangle(24,24,412,416);c.clip()
        persona(c,215,640,1.12,(22,22,32),None,0,br,cap,1,(190,170,130))
        if i==2:li(c,[(330,300),(372,236)],ORO,10)
        k=b[...,3:]/255.;im=(im*(1-k)+b[...,:3]).clip(0,255).astype(np.uint8);a=Image.fromarray(im[:,:,::-1]);d=ImageDraw.Draw(a);f=font(FR,52,700);d.text(((460-f.getlength(n))/2,458),n,font=f,fill=(28,26,34));im=np.asarray(a)[:,:,::-1].copy()
        attacca(fr,im,x,720+40*(1-u),420,(-3,2,-2)[i],u)
        tela(fr,lambda c:(li(c,[(960,398),(960+(x-960)*u,398+86*u)],(200,40,34),6),ce(c,x,484,13,(220,50,40))))
    return fr
def linea(t,D,V,ur):
    """linea del tempo: V=[(anno,etichetta)], ur = tempi locali"""
    fr=sfum((34,42,68),(18,22,38));tela(fr,lambda c:[fascia(c,100+i*150,30,44,BLU,t,i,a=.22) for i in range(7)]);a0=V[0][0];_i={a:i for i,(a,_) in enumerate(V)};X=lambda a:230+_i[a]/(len(V)-1)*1460
    u=0
    for i in range(len(V)):
        if t>ur[i]:u=(X(V[i-1][0])+(X(V[i][0])-X(V[i-1][0]))*ss((t-ur[i])/.9)) if i else X(a0)
    tela(fr,lambda c:(li(c,[(230,560),(1690,560)],(90,104,140),8),u and li(c,[(230,560),(max(231,u),560)],ORO,12),[ce(c,X(a),560,20,ORO) for (a,_),q in zip(V,ur) if t>q+(.7 if a>a0 else 0)]))
    for i,((a,e),q) in enumerate(zip(V,ur)):
        o=ss((t-q-(.6 if i else 0))/.35);s=-1 if i%2 else 1;posa(fr,testo(str(a),120,wg=800,col=ORO,al='c'),X(a),560-s*140,o,True);posa(fr,testo(e,56,f=CS,al='c',lar=420),X(a),560+s*110,o,True)
    return fr
def famiglia(t,D,tt,n4=None):
    fr=piatto((56,36,40));fr=(fr*TEX*VIG3).clip(0,255).astype(np.uint8);N=(('il nonno','cilindro'),('il padre','bombetta'),('Laura, la sorella','capelli'),('Edvard',None))
    tela(fr,lambda c:[(ce(c,300+i*440,430,176,(150,110,56),.55,226),ce(c,300+i*440,430,154,(74,50,50),1,204)) for i in range(4)])
    for i,(n,cap) in enumerate(N):
        o=ss((t-tt[i])/.5)
        if o<=0:continue
        x=300+i*440
        def f(c):
            ce(c,x,430,176,(150,110,56),1,226);ce(c,x,430,154,(208,190,156) if i<3 else (226,120,60),1,204);c.save();c.save();c.translate(x,430);c.scale(154,204);c.arc(0,0,1,0,7);c.restore();c.clip();persona(c,x,900,1.15,(30,28,38),None,0,(.2,-.2),cap,1,None,i==2);c.restore()
        tela(fr,f,o);posa(fr,testo(n,54,wg=650,al='c',lar=420),x,740,o,True)
    return fr
