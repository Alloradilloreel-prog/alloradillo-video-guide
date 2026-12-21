from base import *
f='../voci/baarle/narr.flac'; V=1.1
T=["In questa casa dormi in Belgio… e fai colazione nei Paesi Bassi.","Siamo a Baarle: un paese solo, due nazioni, e il confine che passa dentro le case.","Nei Paesi Bassi ci sono 22 pezzetti di Belgio. E dentro quei pezzetti… altri 7 pezzetti di Paesi Bassi.","Ma allora, una casa a chi appartiene?","Decide la porta d'ingresso. Dove sta la porta, lì è la casa.","E se la nazione non ti conviene? Sposti la porta! C'è chi l'ha fatto davvero.","Ma in una casa, il confine passa proprio in mezzo alla porta. E allora ha due indirizzi: numero 2 in Belgio, numero 19 nei Paesi Bassi.","Tu, da che parte entreresti?"]
K=[(.32,4.50),(5.12,10.41),(11.32,17.67),(18.32,20.46),(21.14,24.90),(25.55,29.71),(30.34,38.81),(39.43,41.10)]
vo=Voce([(f,a,b,t,.22,V) for (a,b),t in zip(K,T)],coda=.5); S=vo.seg; G=vo.gruppi()
BE,NL,INK='#f2b632','#e8632c','#1d2333'
def flag(c,x,y,w,h,be,wav=0):
    cs=['#1a1a1a','#f5c935','#d8303a'] if be else ['#c8313e','#ffffff','#274b9f']
    for i,k in enumerate(cs):
        col(c,k)
        if be: c.rectangle(x+i*w/3,y,w/3+1,h)
        else: c.rectangle(x,y+i*h/3,w,h/3+1)
        c.fill()
    c.rectangle(x,y,w,h); col(c,INK); c.set_line_width(4); c.stroke()
def pole(c,x,y,h,be,up=1.):
    col(c,'#6b7285'); c.rectangle(x-5,y-h,10,h); c.fill(); flag(c,x+5,y-lerp(120,h,up),130,86,be)
def croci(c,x,y0,y1,p=1.):
    n=int((y1-y0)/62); 
    for i in range(n):
        if i/n>p: break
        y=y0+31+i*62
        for d in(-1,1):
            c.move_to(x-13,y-13*d); c.line_to(x+13,y+13*d)
        c.set_line_cap(C.LINE_CAP_ROUND); col(c,INK); c.set_line_width(17); c.stroke_preserve(); col(c,'#ffffff'); c.set_line_width(9); c.stroke()
def tetto(c,x,y,w,h,k='#a8432f'):
    c.move_to(x-45,y); c.line_to(x+w/2,y-h); c.line_to(x+w+45,y); c.close_path(); col(c,k); c.fill_preserve(); col(c,INK); c.set_line_width(9); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def spaccato(c,t):
    x,y,w,h=130,330,820,600
    tetto(c,x,y,w,230)
    for x0,k,k2 in((x,'#fbe3a4','#f7d480'),(x+w/2,'#f9c3a6','#f3aa87')):
        col(c,k); c.rectangle(x0,y,w/2,h/2); c.fill(); col(c,k2); c.rectangle(x0,y+h/2,w/2,h/2); c.fill()
    # letto (Belgio, sopra)
    col(c,'#7a4a2b'); c.rectangle(165,430,22,185); c.fill(); c.rectangle(480,520,18,95); c.fill(); c.rectangle(170,570,325,26); c.fill()
    col(c,'#ffffff'); rr(c,187,520,305,52,14); c.fill(); rr(c,192,488,96,46,18); c.fill()
    b=math.sin(t*2.6)*5
    col(c,'#e9b58c'); c.arc(262,488,33,0,7); c.fill(); col(c,'#4b2f20'); c.arc(262,482,35,math.pi*.95,math.pi*2.0); c.fill()
    col(c,INK); c.set_line_width(4); c.arc(272,490,7,.2,2.9); c.stroke()
    c.move_to(292,572); c.curve_to(300,500-b,350,486-b,400,500-b); c.curve_to(450,505,490,520,492,572); c.close_path(); col(c,'#3f6fb5'); c.fill()
    for i in range(3):
        q=(t*.6+i/3)%1; txt(c,'z',318+q*70,455-q*95,30+q*30,'#3f6fb5',a=math.sin(q*math.pi))
    # finestra e luna
    col(c,'#24365f'); rr(c,350,365,110,95,8); c.fill(); col(c,'#ffe9a8'); c.arc(415,405,20,0,7); c.fill(); col(c,'#24365f'); c.arc(424,399,17,0,7); c.fill()
    # bagno/libri sopra a destra
    col(c,'#7a4a2b'); c.rectangle(610,420,270,12); c.fill(); c.rectangle(610,520,270,12); c.fill()
    for i,(k,hh) in enumerate(zip(['#c8313e','#274b9f','#2f8f6b','#f5c935','#7b4ea3','#e8632c']*2,[70,62,74,58,68,60,64,72,56,70,62,66])):
        col(c,k); yy=420 if i<6 else 520; c.rectangle(625+(i%6)*40,yy-hh,30,hh); c.fill()
    # salotto sotto sinistra
    col(c,'#2f8f6b'); rr(c,180,800,250,80,24); c.fill(); rr(c,195,740,220,80,24); c.fill(); col(c,'#256f54'); rr(c,165,790,45,100,16); c.fill(); rr(c,400,790,45,100,16); c.fill()
    # cucina sotto destra
    col(c,'#7a4a2b'); c.rectangle(610,800,270,20); c.fill(); c.rectangle(630,820,16,110); c.fill(); c.rectangle(845,820,16,110); c.fill()
    col(c,'#ffffff'); rr(c,660,755,62,46,10); c.fill(); c.set_line_width(8); c.arc(726,776,13,-1.5,1.5); c.stroke()
    col(c,'#d79a4e'); c.arc(800,798,34,math.pi,0); c.fill(); c.set_line_width(5); col(c,'#8a5723'); c.arc(800,798,20,math.pi,0); c.stroke()
    for i in range(2):
        c.move_to(680+i*22,745); 
        for j in range(12): c.line_to(680+i*22+math.sin(j*.8+t*5)*6,745-j*6)
        col(c,'#ffffff',.85); c.set_line_width(6); c.stroke()
    col(c,'#ffe08a'); c.arc(745,665,34,0,math.pi); c.fill(); col(c,INK); c.set_line_width(4); c.move_to(745,632); c.line_to(745,665); c.stroke()
    col(c,INK); c.set_line_width(9); c.rectangle(x,y,w,h); c.stroke(); c.move_to(x,y+h/2); c.line_to(x+w,y+h/2); c.stroke()
def facciata(c,t,dx,be,mix=1.,nums=False,porta=1.,q=False):
    x,y,w,h=170,360,740,570; tetto(c,x,y,w,230)
    a,b=rgb('#fbe3a4'),rgb('#f9c3a6'); k=tuple(lerp(b[i],a[i],mix) for i in range(3)); col(c,k); c.rectangle(x,y,w,h); c.fill_preserve(); col(c,INK); c.set_line_width(9); c.stroke()
    for wx in(250,665):
        for wy in(420,):
            col(c,'#8fc6e8'); c.rectangle(wx,wy,165,130); c.fill_preserve(); col(c,'#ffffff'); c.set_line_width(14); c.stroke_preserve(); c.move_to(wx+82,wy); c.line_to(wx+82,wy+130); c.set_line_width(8); c.stroke()
    if porta>0:
        c.save(); c.translate(dx,930); c.scale(1,porta)
        col(c,'#ffffff'); c.rectangle(-82,-292,164,292); c.fill(); col(c,'#2f6f5c'); c.rectangle(-66,-276,132,276); c.fill(); col(c,'#255a4a'); rr(c,-46,-250,92,95,8); c.fill(); rr(c,-46,-135,92,95,8); c.fill(); col(c,'#f5c935'); c.arc(44,-140,8,0,7); c.fill(); c.restore()
    if q: 
        s=1+.05*math.sin(t*7); txt(c,'?',540,850,330*s,'#ffffff',st=INK,sw=26)
R=np.random.default_rng(11); BL=[]
while len(BL)<22:
    r=(150,112)[len(BL)] if len(BL)<2 else R.uniform(26,50); x,y=R.uniform(150,930),R.uniform(340,900)
    if len(BL)==0:x,y=360,590
    if len(BL)==1:x,y=800,450
    if all(math.hypot(x-a,y-b)>r+s+16 for a,b,s,_ in BL) and 60+r<x<1020-r and 300+r<y<965-r: BL.append((x,y,r,R.uniform(0,6)))
IN=[(-62,-50,30),(30,-68,26),(66,14,28),(-20,30,34),(-88,42,22),(40,86,24)]
def blob(c,x,y,r,s,p=1.):
    for i in range(0,41):
        a=i/40*2*math.pi; q=r*p*(1+.13*math.sin(3*a+s)+.09*math.sin(5*a+2*s)); (c.move_to if i==0 else c.line_to)(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path()
def mappa(c,t,t0,t1):
    col(c,'#f6a777'); rr(c,20,90,1040,910,60); c.fill()
    d=t1-t0; n=0
    for i,(x,y,r,s) in enumerate(BL):
        p=back((t-t0-.35-i*.075)/.3)
        if t>t0+.35+i*.075: n=i+1; blob(c,x,y,r,s,p); col(c,BE); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke()
    m=0; tt=t0+d*.60
    inn=[(BL[0][0]+a,BL[0][1]+b,r) for a,b,r in IN]+[(BL[1][0],BL[1][1],34)]
    for i,(x,y,r) in enumerate(inn):
        if t>tt+i*.13: m=i+1; blob(c,x,y,r,i,back((t-tt-i*.13)/.3)); col(c,'#f6a777'); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke()
    txt(c,'schema, non in scala',1030,985,26,INK,f='Inter',al='r',b=False)
    big=m or n
    if big:
        cc=NL if m else BE; x=300 if W_==1080 else 300
        txt(c,str(big),190,250,190,'#ffffff',st=INK,sw=26); txt(c,'pezzetti di '+('Paesi Bassi' if m else 'Belgio'),330 if big>9 else 290,232,52,'#ffffff',al='l',st=INK,sw=14)
W_=1080
def etich(c,y,p=1.):
    for x,k,s,be in((285,BE,'BELGIO',1),(795,NL,'PAESI BASSI',0)):
        c.save(); c.translate(x,y); c.scale(p,p); font(c,'Inter ExtraBold',44); w=wid(c,s)+150; col(c,'#ffffff'); rr(c,-w/2,-42,w,84,42); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke(); flag(c,-w/2+28,-22,66,44,be); txt(c,s,-w/2+112,16,44,INK,al='l'); c.restore()
def scena(c,t):
    i=max(k for k,s in enumerate(S) if t>=s[0]); a,b,_=S[i]; e=t-a; d=(S[i+1][0] if i<7 else vo.dur)-a
    if i==1:
        z=lerp(1,.40,ease(e/1.5))*(1+.07*e/d); c.translate(540,600); c.scale(z,z); c.translate(-540-60*ease((e-1.2)/3),-600); prato(c)
        col(c,'#6fa850'); c.rectangle(540-3000,930,1760,2500); c.fill(); col(c,'#86b85c'); c.rectangle(-700,930,1240,2500); c.fill(); c.rectangle(1660,930,2000,2500); c.fill()
        for dx,k in((-1120,0),(1120,1),(2240,0)):
            c.save(); c.translate(dx,0); facciata(c,t,330 if k else 760,1,.5); croci(c,540,120,1130); c.restore()
        spaccato(c,t); croci(c,540,120,1130)
        return
    if i==0:
        z=1.0 if i==0 else 1+.16*ease(e/d); fx=lerp(540,540,1)
        if i==0: # spinta sulla camera, poi sulla cucina
            m=d*.47; A=ease((e-.55)/.5); B=ease((e-m)/.45); O=ease((e-d+.45)/.45); z=lerp(1+.05*e,1.42,A*(1-O)); fx=lerp(540,lerp(400,690,B),A*(1-O)); fy=lerp(600,lerp(560,740,B),A*(1-O))
        else: fy=620
        c.translate(540,560); c.scale(z,z); c.translate(-fx,-fy)
        prato(c); spaccato(c,t); croci(c,540,120,1130,1)
        if i==0 and e<.55: etich(c,1010,1-ease((e-.4)/.15)+.001)
        return
    if i==2: mappa(c,t,a,b); return
    prato(c)
    if i==3: facciata(c,t,540,1,.5+.5*math.sin(e*9),porta=0,q=True); croci(c,540,120,360); croci(c,540,930,1130)
    if i==4:
        p=back((e-.25)/.4); facciata(c,t,360,1,.5+.5*ease((e-.5)/.4),porta=max(0,p)); croci(c,540,120,1130)
        pole(c,60,930,520,1,ease((e-.6)/.9)); 
    if i==5:
        q=ease((e-d*.38)/.75); x=lerp(360,720,q); facciata(c,t,x,1,1-ease((q-.45)/.15)); croci(c,540,120,1130)
        if q>.02 and q<.98:
            for j in range(4): col(c,'#ffffff',.7); c.set_line_width(8); c.move_to(x-110,700+j*55); c.line_to(x-110-70*math.sin(q*math.pi),700+j*55); c.stroke()
        if q<.5: pole(c,60,930,520,1,1-ease(q/.5))
        else: pole(c,916,930,520,0,ease((q-.5)/.5) if q<1 else 1)
    if i>=6:
        p=ease(e/.8) if i==6 else 1; m=ease((e-d*.40)/.5) if i==6 else 1
        c.translate(540,560); z=lerp(1,1.32,p) if i==6 else lerp(1.32,1.18,ease(e/.6)); c.scale(z,z); c.translate(-540,-lerp(560,700,p))
        prato(c); facciata(c,t,540,1,.5); croci(c,540,120,1130)
        for sx,n,be,tq in((-1,'2',1,.62),(1,'19',0,.80)):
            pp=back((e-d*tq)/.35) if i==6 else 1
            if pp>0:
                c.save(); c.translate(540+sx*195,700); c.scale(pp,pp); col(c,'#ffffff'); rr(c,-88,-85,176,170,16); c.fill_preserve(); col(c,INK); c.set_line_width(7); c.stroke(); flag(c,-40,-70,80,46,be); txt(c,n,0,64,82,INK); c.restore()
        if i==7:
            for sx in(-1,1):
                o=12*math.sin(t*9); c.save(); c.translate(540+sx*(270+o),860); c.scale(-sx,1); c.move_to(70,0); c.line_to(10,-45); c.line_to(10,-20); c.line_to(-60,-20); c.line_to(-60,20); c.line_to(10,20); c.line_to(10,45); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); col(c,INK); c.set_line_width(7); c.stroke(); c.restore()
def prato(c):
    col(c,'#7cc4ea'); c.rectangle(-2500,-1500,6000,2432); c.fill()
    for x,y,s in((140,60,1),(860,-60,1.3),(420,-260,1.1),(1300,80,1.2),(1650,-40,.9),(-300,0,1)):
        col(c,'#ffffff',.8); 
        for a,b,r in((0,0,46),(52,-18,58),(112,0,44),(56,14,46)): c.arc(x+a*s,y+b*s,r*s,0,7); c.fill()
    col(c,'#86b85c'); c.rectangle(-2500,930,3040,2500); c.fill(); col(c,'#6fa850'); c.rectangle(540,930,3000,2500); c.fill()
HOOK=[("DORMI IN BELGIO",0),("COLAZIONE NEI PAESI BASSI",.45)]
def draw(c,t,W,H):
    wide=W>H; col(c,'#7cc4ea' if not (S[2][0]<=t<S[3][0]) else '#24314f'); c.paint()
    c.save()
    if wide: c.translate(0,70); c.scale(.88,.88)
    else: c.translate(0,330)
    if S[2][0]<=t<S[3][0]: pass
    c.save(); 
    scena(c,t); c.restore(); c.restore()
    if t<S[1][0]:
        for j,(h,q) in enumerate(HOOK):
            if t>=S[1][0]*q-(.05 if q else 1): txt(c,h,(540 if not wide else 1490),(225 if not wide else 330)+j*78,(66 if not wide else 48),'#ffffff' if j==0 else '#ffe08a',st=INK,sw=18)
    else: firma(c,W,60,200) if not wide else firma(c,W,1680,40)
    if wide: captions(c,G,t,1490,600,74,700,'#ffe08a',KEY)
    else: captions(c,G,t,520,1490,76,900,'#ffe08a',KEY)
KEY={'belgio','bassi','paesi','porta','22','7','2','19','confine'}
eff=[(0,'thud'),(S[1][0],'whoosh'),(S[2][0],'whoosh')]+[(S[2][0]+.35+i*.075,'pop') for i in range(0,22,2)]+[(S[2][0]+(S[2][1]-S[2][0])*.6+i*.13,'pop') for i in range(7)]+[(S[3][0],'whoosh'),(S[4][0]+.4,'thud'),(S[5][0]+(S[6][0]-S[5][0])*.38,'whoosh'),(S[5][0]+(S[6][0]-S[5][0])*.38+.7,'thud'),(S[6][0]+(S[7][0]-S[6][0])*.62,'ding'),(S[6][0]+(S[7][0]-S[6][0])*.8,'ding')]
BR=('/home/claude/reel-alloradillo/brani_yt/Little Samba.mp3',8)
if __name__=='__main__':
    print(vo.dur,[round(s[0],1) for s in S])
    if sys.argv[1]=='s':
        stills(draw,[.6,3,6,10,11.8,14.5],1080,1920,'b1.jpg',.3); stills(draw,[18.4,21,23.3,25,32,36],1080,1920,'b2.jpg',.3)
    else:
        mix(vo,eff,*BR,'baarle.wav'); render(draw,vo.dur,1080,1920,'baarle_v.mp4','baarle.wav'); render(draw,vo.dur,1920,1080,'baarle_o.mp4','baarle.wav')
