from base import *
# «Alla lettera»: animazione muta. Atti: rospo, verde, diavoli, farfalle, nuvole, testa persa -> ritorno al piatto (ciclo)
INK='#1b1a26'; SK='#f1c29a'; DUR=22.0
A=[0,4.0,7.4,11.0,14.4,18.0]
TIT=['HA INGOIATO|IL ROSPO','È AL VERDE','HA UN DIAVOLO|PER CAPELLO','HA LE FARFALLE|NELLO STOMACO','HA LA TESTA|FRA LE NUVOLE','HA PERSO LA TESTA']
BGS=['#f6c453','#bfe3b4','#f08a6b','#f7b7c9','#8fd0f0','#c9b6ea']
def st(c,w=8,k=INK): col(c,k); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def mixc(a,b,t): a,b=rgb(a),rgb(b); return tuple(lerp(a[i],b[i],cl(t)) for i in range(3))
def testa(c,pelle,t,bocca=0,occhi='n',cap=True,guance=0,gx=0,gy=0,verde=0):
    # collo escluso; origine = centro testa
    for s in(-1,1): c.arc(s*112,8,24,0,7); col(c,pelle); c.fill_preserve(); st(c,7)
    c.save(); c.scale(1+.07*guance,1.1); c.arc(0,0,115,0,7); c.restore(); col(c,pelle); c.fill_preserve(); st(c,9)
    bl=((t+1.2)%2.7)<.09 and occhi=='n'
    for s in(-1,1):
        if occhi=='x': c.move_to(s*44-16,-36); c.line_to(s*44+16,-4); c.move_to(s*44+16,-36); c.line_to(s*44-16,-4); st(c,8); continue
        if occhi=='f' or bl: c.arc(s*44,-10,20,math.pi*1.1,math.pi*1.9); st(c,8); continue
        r=30 if occhi=='g' else 25; c.arc(s*44,-20,r,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,6); c.arc(s*44+gx*11,-20+gy*11,9 if occhi=='g' else 11,0,7); col(c,INK); c.fill()
    sp=-10 if occhi in 'g' else 0; rab=(bocca==-1)
    for s in(-1,1): c.move_to(s*20,-66+sp+(20 if rab else 0)); c.line_to(s*70,-72+sp-(8 if rab else 0)); st(c,11)
    c.move_to(0,-4); c.curve_to(20,20,14,32,-10,30); st(c,7)
    if bocca>0: c.save(); c.translate(0,68); c.scale(1.25,1); c.arc(0,0,6+36*bocca,0,7); c.restore(); col(c,'#7a1f2b'); c.fill_preserve(); st(c,7)
    elif rab: 
        rr(c,-44,52,88,32,10); col(c,'#ffffff'); c.fill_preserve(); st(c,7)
        for x in(-22,0,22): c.move_to(x,53); c.line_to(x,83)
        st(c,5)
    elif bocca==-2: c.arc(0,42,42,.25,math.pi-.25); st(c,9)
    else: c.move_to(-26,68); c.line_to(26,66); st(c,9)
    if cap:
        for i,(x,h) in enumerate(((-64,-104),(-32,-120),(0,-126),(32,-120),(64,-104))): c.move_to(x,h+6); c.curve_to(x-4,h-20,x+10,h-34,x+4,h-52); st(c,9)
def corpo(c,pelle,vest,br=(0,0),tras=0):
    # origine = base collo (0,0); piedi a +640
    for s in(-1,1): c.move_to(s*50,330); c.line_to(s*54,574); st(c,62); c.move_to(s*50,330); c.line_to(s*54,574); st(c,46,'#34507a'); c.save(); c.translate(s*66,618); c.scale(1.5,1.0); c.arc(0,0,38,math.pi,0); c.close_path(); c.restore(); col(c,INK); c.fill()
    rr(c,-34,-60,68,90,20); col(c,pelle); c.fill_preserve(); st(c,8)
    c.move_to(-118,350); c.curve_to(-140,120,-130,20,-40,10); c.line_to(40,10); c.curve_to(130,20,140,120,118,350); c.close_path(); col(c,vest); c.fill_preserve(); st(c,9)
    for s,a in((-1,br[0]),(1,br[1])):
        x0,y0=s*112,70; x1,y1=x0+s*(60+40*a),y0+130-150*a; x2,y2=x1+s*(0+20*a)-s*20*(1-a),y1+110-210*a
        c.move_to(x0,y0); c.curve_to(x1,y1-30,x1,y1,x2,y2); st(c,54); c.move_to(x0,y0); c.curve_to(x1,y1-30,x1,y1,x2,y2); st(c,38,vest); c.arc(x2,y2,27,0,7); col(c,pelle); c.fill_preserve(); st(c,7)
def rospo(c,x,y,s,t,salto=0):
    c.save(); c.translate(x,y); c.scale(s,s*(1+.05*math.sin(t*6))); k='#5fa04a'
    for q in(-1,1): c.save(); c.translate(q*56,22); c.scale(1.2,.8); c.arc(0,0,34,0,7); c.restore(); col(c,'#4f8a3d'); c.fill_preserve(); st(c,7)
    c.save(); c.scale(1.25,.9); c.arc(0,0,62,0,7); c.restore(); col(c,k); c.fill_preserve(); st(c,8)
    for q in(-1,1): c.arc(q*38,-52,25,0,7); col(c,k); c.fill_preserve(); st(c,7); c.arc(q*38,-54,15,0,7); col(c,'#ffffff'); c.fill(); c.arc(q*38,-52,8,0,7); col(c,INK); c.fill()
    c.arc(0,-26,46,.35,math.pi-.35); st(c,7)
    for a,b in((-52,6),(50,12),(20,30)): c.arc(a,b,7,0,7); col(c,'#4f8a3d'); c.fill()
    c.restore()
def diavolo(c,x,y,s,t,p):
    c.save(); c.translate(x,y+math.sin(t*10+p)*7); c.scale(s,s); c.rotate(math.sin(t*8+p)*.18)
    c.move_to(20,30); c.curve_to(60,40,50,0,70,-4); st(c,7,'#c9252d'); c.move_to(70,-18); c.line_to(86,-2); c.line_to(66,8); c.close_path(); col(c,'#c9252d'); c.fill()
    c.save(); c.scale(1,1.15); c.arc(0,18,26,0,7); c.restore(); col(c,'#e23b3b'); c.fill_preserve(); st(c,5)
    c.arc(0,-26,32,0,7); col(c,'#e23b3b'); c.fill_preserve(); st(c,5)
    for q in(-1,1): c.move_to(q*12,-54); c.line_to(q*30,-78); c.line_to(q*28,-44); c.close_path(); col(c,'#f7d36b'); c.fill_preserve(); st(c,4); c.arc(q*12,-30,7,0,7); col(c,'#ffffff'); c.fill(); c.arc(q*12,-30,4,0,7); col(c,INK); c.fill(); c.move_to(q*4,-42); c.line_to(q*20,-46); st(c,4)
    c.arc(0,-18,12,.1,math.pi-.1); st(c,4)
    c.move_to(-34,44); c.line_to(-34,-36); c.move_to(-46,-34); c.line_to(-46,-20); c.line_to(-22,-20); c.line_to(-22,-34); st(c,5); c.restore()
def farf(c,x,y,s,t,k,p):
    f=abs(math.sin(t*13+p)); c.save(); c.translate(x,y); c.rotate(math.sin(t*2+p)*.4); c.scale(s,s)
    for q in(-1,1):
        c.save(); c.scale(q*(.25+.75*f),1); c.move_to(0,0); c.curve_to(10,-46,62,-46,48,-4); c.curve_to(56,30,20,40,0,6); c.close_path(); col(c,k); c.fill_preserve(); c.restore(); st(c,4)
    c.move_to(0,-16); c.line_to(0,18); st(c,7); c.restore()
def nuvola(c,x,y,s,a=1.):
    for q,k,m in((8,INK,1),(0,'#ffffff',0)):
        for dx,dy,r in((-90,10,52),(-40,-26,66),(30,-34,74),(96,4,56),(0,22,64)): c.new_sub_path(); c.arc(x+dx*s,y+dy*s,(r)*s+q,0,7)
        col(c,k,a); c.set_fill_rule(C.FILL_RULE_WINDING); c.fill()
def draw(c,t,W,H):
    wide=W>H; i=max(j for j in range(6) if t>=A[j]); e=t-A[i]; end=A[i+1] if i<5 else DUR; d=end-A[i]
    bg=mixc(BGS[i-1] if i else BGS[5],BGS[i],1 if i==0 else e/.25); col(c,bg); c.paint()
    ox,oy=(540,0) if not wide else (620,-560)
    # raggi di fondo
    c.save(); c.translate(ox,900+oy); c.rotate(t*.05)
    for k in range(12): c.move_to(0,0); c.arc(0,0,2400,k*math.pi/6,k*math.pi/6+math.pi/12); c.close_path()
    col(c,'#ffffff',.13); c.fill(); c.restore()
    c.save()
    if wide: c.translate(560,600); c.scale(.70,.70); c.translate(-540,-1000)
    CX=540; YC=880 # base collo
    HY=YC-150
    # terra
    col(c,mixc('#d99a35','#7a5fae',0) if i==0 else INK,.18 if i else 1); c.rectangle(-3000,1500,7000,1500); c.fill()
    pelle=SK; vest='#e8573f'
    if i==1: 
        q=ease((e-.9)/1.3); 
    verde=0
    # ---- atti
    if i==0:
        # tavolo e piatto; rospo salta in bocca
        j=cl((e-1.35)/.45); g=cl((e-1.8)/.7); o=ease((e-.75)/.3)*(1-ease((e-1.8)/.12))
        c.save(); c.translate(CX,YC); corpo(c,pelle,vest,(.0,.0)); c.restore()
        c.save(); c.translate(CX,HY+ (4*math.sin(t*3))); testa(c,pelle,t,bocca=o*1.15,occhi='g' if e>.3 and e<2.7 else 'n',guance=1 if 1.75<e<2.05 else 0,gx=.0,gy=.9 if e<1.35 else 0); c.restore()
        if g>0 and g<1: 
            yy=lerp(YC-40,YC+240,g); r=62; c.save(); c.translate(CX,yy); c.scale(1.15,.9); c.arc(0,0,r,0,7); c.restore(); col(c,pelle if yy<YC+15 else vest); c.fill_preserve(); st(c,8)
        if e>2.5:
            q=abs(math.sin(e*7))*back((e-2.5)/.3); c.save(); c.translate(CX,YC+230); c.scale(1+.13*q,1+.1*q); c.arc(0,0,104,0,7); c.restore(); col(c,vest); c.fill_preserve(); st(c,9); rospo(c,CX,YC+238,.62,t); 
        col(c,'#8a5426'); rr(c,40,1330,1000,60,20); c.fill_preserve(); st(c,9); c.rectangle(130,1390,50,420); c.rectangle(900,1390,50,420); col(c,'#8a5426'); c.fill()
        c.save(); c.translate(CX,1322); c.scale(1,.2); c.arc(0,0,230,0,7); c.restore(); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
        if j<1:
            x=CX; sq=1.55 if e<1.2 else 1.55*(1-.12*math.sin(cl((e-1.2)/.15)*math.pi)); y=1262-(1262-(HY+68))*ease(j)-120*math.sin(j*math.pi); rospo(c,x,y,sq*lerp(1,.42,j),t)
    else:
        by=CX; 
        if i==1:
            q=cl((e-1.0)/1.2)
            for f_ in(0,1):
                c.save()
                if f_: c.rectangle(-3000,lerp(1560,HY-260,q),7000,4000); c.clip()
                P=mixc(SK,'#58b957',f_); Vv=mixc(vest,'#3c9a45',f_)
                c.translate(CX,YC); corpo(c,P,Vv,(.0,.72)); c.translate(0,HY-YC); testa(c,P,t,bocca=.35 if e>.8 else 0,occhi='g' if e>.55 else 'n',gx=.9,gy=.1); c.restore()
            # portafoglio aperto e falena
            c.save(); c.translate(CX+246,YC-60); k=ease(e/.4); 
            for s in(-1,1): c.save(); c.rotate(s*.35*k); rr(c,(-96 if s<0 else 0),-60,96,120,12); col(c,'#7a4a2b'); c.fill_preserve(); st(c,7); c.restore()
            c.restore()
            if e>.4: u=e-.4; farf(c,CX+246+math.sin(u*4)*50,YC-120-u*150,.75,t,'#b9b2a6',0)
        if i==2:
            sh=math.sin(t*38)*4; q=mixc(SK,'#ef6a4c',e/1.0)
            c.save(); c.translate(CX+sh,YC); corpo(c,q,vest,(.25,.25)); c.translate(0,HY-YC); testa(c,q,t,bocca=-1,occhi='n',gx=0,gy=-1); c.restore()
            for n,(x,y) in enumerate(((-64,-160),(-32,-178),(4,-186),(36,-178),(68,-160))):
                p=back((e-.35-n*.28)/.3)
                if e>.35+n*.28: X=CX+x*3.1; Y=HY+y-60-(30 if n in(1,3) else 60 if n==2 else -40); c.move_to(CX+x,HY+y+2); c.curve_to(CX+x*1.5,HY+y-40,X,Y+90,X,Y+44); st(c,9); diavolo(c,X,Y,1.25*p,t,n*1.3)
            for s in(-1,1):
                for n in range(3): u=(t*1.6+n/3)%1; c.arc(CX+s*(150+u*90),HY-10-u*90,14+u*22,0,7); col(c,'#ffffff',.75*(1-u)); c.fill()
        if i==3:
            c.save(); c.translate(CX,YC+4*math.sin(t*3)); corpo(c,SK,vest,(.05,.05)); c.save(); c.translate(0,205); c.arc(0,0,118*back((e-.15)/.4) if e>.15 else 1,0,7); col(c,'#fff3dc'); c.fill_preserve(); st(c,9); c.new_path(); c.arc(0,0,112*max(.01,cl((e-.15)/.4)),0,7); c.clip()
            if e>.4:
                for n,k in enumerate(('#f28c3a','#3fa7d6','#e0567a','#8a5bd1','#f2c230')): farf(c,math.sin(t*2.1+n*1.3)*70,math.cos(t*2.7+n*1.9)*66,.72,t,k,n)
            c.restore(); c.translate(0,HY-YC); c.rotate(math.sin(t*3)*.06); testa(c,SK,t,bocca=-2,occhi='f',gx=0)
            for s in(-1,1): c.arc(s*74,30,20,0,7); col(c,'#ef7f86',.75); c.fill()
            c.restore()
            if e>1.5:
                for n,k in enumerate(('#f28c3a','#3fa7d6','#e0567a')):
                    u=e-1.5-n*.2
                    if u>0: farf(c,CX+math.sin(u*4+n)*60+(n-1)*u*150,HY+60-u*230,.95,t,k,n)
        if i in(4,5):
            c.save(); c.translate(CX,YC); corpo(c,SK,vest,(.02,.02) if i==4 else ((.55+.25*math.sin(t*9)) if e>.9 else .1,(.55-.25*math.sin(t*9)) if e>.9 else .1)); c.restore()
            up=520
            if i==4:
                q=ease((e-.45)/1.2); y=HY-up*q*.62+(12*math.sin(t*2.4) if q==1 else 0)
                if q>0:  # molla
                    n=14; c.move_to(CX,YC-55)
                    for k in range(n+1): c.line_to(CX+(34 if k%2 else -34)*(0 if k in(0,n) else 1),lerp(YC-55,y+118,k/n))
                    st(c,16); c.move_to(CX,YC-55)
                    for k in range(n+1): c.line_to(CX+(34 if k%2 else -34)*(0 if k in(0,n) else 1),lerp(YC-55,y+118,k/n))
                    st(c,8,'#d7dbe6')
                nuvola(c,190+e*22,y-40,.95); nuvola(c,900-e*20,y+30,1.05)
                c.save(); c.translate(CX,y); c.rotate(math.sin(t*2)*.07); testa(c,SK,t,bocca=-2 if q>.8 else .3,occhi='f' if q>.8 else 'g'); c.restore(); nuvola(c,CX-120+e*10,y+150,.55 if q>.3 else .01); nuvola(c,CX+150-e*8,y+128,.48 if q>.3 else .01)
            else:
                f=cl(e/.45); y0=HY-up*.62
                if e<.45: x,y,rot=CX+60*f,lerp(y0,1200,f*f),f*2
                else:
                    u=e-.45; x=CX+60+u*150; y=1385-abs(math.sin(u*4.2))*250*math.exp(-u*1.1); rot=2+u*3.4
                if e>2.55:   # torna sul collo al contrario del tempo -> chiusura del ciclo
                    q=ease((e-2.55)/.6); u=2.1; x1,y1=CX+60+u*150,1385-abs(math.sin(u*4.2))*250*math.exp(-u*1.1); x=lerp(x1,CX,q); y=lerp(y1,HY,q)-260*math.sin(q*math.pi); rot=lerp((2+u*3.4)%(2*math.pi),2*math.pi,q)
                c.save(); c.translate(x,y); c.rotate(rot); testa(c,SK,t,bocca=.7 if e<2.9 else 0,occhi='x' if .45<e<.9 else 'g' if e<3.1 else 'n'); c.restore()
                if e>.9 and e<2.5: txt(c,'?',CX,HY+30+10*math.sin(t*8),190,'#ffffff',st=INK,sw=26)
    c.restore()
    # scritte
    tx=540 if not wide else 1430
    if i==0 and e<2.3 or i==5 and e>3.35:
        p=1
        txt(c,'SE I MODI DI DIRE',tx,285 if not wide else 330,88 if not wide else 72,st=INK,sw=24); txt(c,'FOSSERO VERI',tx,393 if not wide else 418,110 if not wide else 90,'#ffe27a',st=INK,sw=28)
    else:
        q=[2.35,1.5,.9,.9,1.6,.9][i]
        if e>q-.0:
            p=back((e-q)/.22); s=78 if not wide else 66; L=TIT[i].split('|'); c.save(); c.translate(tx,((255 if i==2 else 310) if not wide else 420) if i!=4 or wide else 1400); c.scale(p,p); 
            for k,l in enumerate(L): txt(c,l,0,(k-(len(L)-1)/2)*s*1.12,s,'#ffffff',st=INK,sw=24)
            c.restore()
        elif not wide and i!=4: txt(c,'?',540,310,150,'#ffffff',st=INK,sw=26)
        elif wide: txt(c,'?',tx,440,150,'#ffffff',st=INK,sw=26)
    firma(c,W,60 if not wide else 1690,130 if not wide else 40)
class M:  # traccia senza voce
    dur=DUR; buf=np.zeros(int(DUR*SR),np.float32)
    def audio(s,o): return s.buf
def boing(): 
    t=np.arange(int(.7*SR))/SR; return (.22*np.sin(2*np.pi*(240*t+22*np.sin(2*np.pi*9*t)))*np.exp(-t*4)).astype(np.float32)
def gulp():
    t=np.arange(int(.28*SR))/SR; return (.42*np.sin(2*np.pi*(330*t-520*t*t))*np.exp(-t*9)).astype(np.float32)
def cra():
    t=np.arange(int(.38*SR))/SR; return (.24*np.sign(np.sin(2*np.pi*95*t))*(.5+.5*np.sin(2*np.pi*34*t))*np.exp(-((t-.17)/.12)**2)).astype(np.float32)
_s=sfx
def sfx2(k): return {'boing':boing,'gulp':gulp,'cra':cra}[k]() if k in('boing','gulp','cra') else _s(k)
import base; base.sfx=sfx2
eff=[(.1,'cra'),(1.33,'whoosh'),(1.82,'gulp'),(2.35,'pop'),(2.7,'cra'),(3.3,'cra'),(A[1],'whoosh'),(A[1]+.4,'pop'),(A[1]+1.0,'whoosh'),(A[1]+1.5,'ding'),(A[2],'whoosh')]+[(A[2]+.35+n*.28,'pop') for n in range(5)]+[(A[2]+.9,'thud'),(A[3],'whoosh'),(A[3]+.3,'pop'),(A[3]+.9,'ding'),(A[4],'whoosh'),(A[4]+.45,'boing'),(A[4]+1.6,'ding'),(A[5]+.45,'thud'),(A[5]+1.2,'tick'),(A[5]+1.95,'thud'),(A[5]+2.55,'whoosh'),(A[5]+3.15,'pop')]
BR=('/home/claude/reel-alloradillo/brani_yt/Little Samba.mp3',30)
if __name__=='__main__':
    if sys.argv[1]=='s':
        stills(draw,[.0,1.55,2.05,3.2,5.0,6.9],1080,1920,'l1.jpg',.3); stills(draw,[9.8,12.3,13.8,16.8,18.9,19.8,20.9,21.8],1080,1920,'l2.jpg',.225); stills(draw,[3.2,16.8],1920,1080,'l3.jpg',.4)
    else:
        mix(M(),eff,*BR,'lettera.wav',.33); render(draw,DUR,1080,1920,'lettera_v.mp4','lettera.wav'); render(draw,DUR,1920,1080,'lettera_o.mp4','lettera.wav')
