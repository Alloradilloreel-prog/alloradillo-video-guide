from com import *
L=6.3; DUR=3*L+2.6
Q=[(['ENTRA DURO…','ESCE MOLLE'],'LO SPAGHETTO!','#f08a6b'),(["PIÙ CE N'È…",'MENO CI VEDI'],'IL BUIO!','#8fd0f0'),(['LUI GLIELO INFILA…','E LEI DICE SÌ'],"L'ANELLO!",'#f7b7c9')]
def rossore(c,t): 
    for s in(-1,1): c.arc(s*76,32,24,0,7); col(c,'#ef5f6a',.7); c.fill()
def pentola(c,e):
    x,y=540,1210
    for n in range(9): 
        q=ease((e-.2)/1.3); hx=x-120+n*30; top=y-430+330*q
        if q<1: c.move_to(hx,top); c.line_to(hx+(n-4)*8,top+330); st(c,15); c.move_to(hx,top); c.line_to(hx+(n-4)*8,top+330); st(c,8,'#f6d778')
    if e>1.35:
        for n in range(8):
            a=(n-3.5)*.5; q=out((e-1.35)/.5); c.move_to(x+a*70,y-40); c.curve_to(x+a*130,y-40-150*q,x+a*190,y-40-150*q,x+a*205,y+(90+20*math.sin(t_*5+n))*q-20); st(c,17); c.move_to(x+a*70,y-40); c.curve_to(x+a*130,y-40-150*q,x+a*190,y-40-150*q,x+a*205,y+(90+20*math.sin(t_*5+n))*q-20); st(c,10,'#f6d778')
    rr(c,x-215,y-60,430,250,40); col(c,'#8f9bb0'); c.fill_preserve(); st(c,10); rr(c,x-240,y-85,480,48,20); col(c,'#b9c3d4'); c.fill_preserve(); st(c,9)
    for s in(-1,1): rr(c,x+s*255-36,y,72,40,16); col(c,'#5b667c'); c.fill_preserve(); st(c,8)
    for n in range(4): u=(t_*.7+n/4)%1; c.arc(x-120+n*80+20*math.sin(t_*3+n),y-130-u*190,18+u*26,0,7); col(c,'#ffffff',.6*(1-u)); c.fill()
def anello(c,e):
    q=back((e-.1)/.4); c.save(); c.translate(540,1160); c.scale(max(.01,q),max(.01,q)); c.rotate(.08*math.sin(t_*3))
    c.arc(0,60,135,0,7); st(c,58); c.arc(0,60,135,0,7); st(c,40,'#f2c230'); c.move_to(-78,-120); c.line_to(-44,-170); c.line_to(44,-170); c.line_to(78,-120); c.line_to(0,-34); c.close_path(); col(c,'#9fe3f7'); c.fill_preserve(); st(c,9); c.move_to(-78,-120); c.line_to(78,-120); c.move_to(-22,-120); c.line_to(0,-36); c.line_to(22,-120); st(c,5)
    for n in range(6): a=n*math.pi/3+t_*.8; c.move_to(math.cos(a)*215,-60+math.sin(a)*215); c.line_to(math.cos(a)*255,-60+math.sin(a)*255); st(c,10,'#ffffff')
    c.restore()
t_=0
def draw(c,t,W,H):
    global t_; t_=t
    i=min(3,int(t/L)); e=t-i*L
    if i==3:
        sfondo(c,W,H,'#f6c453',t); c.save(); c.translate(540,980); corpo(c,SK,'#e8573f',(.0,.0)); c.translate(0,-150); testa(c,SK,t,bocca=-2,occhi='f'); 
        c.save(); c.translate(0,-215+8*math.sin(t*4)); c.scale(1,.3); c.arc(0,0,95,0,7); c.restore(); st(c,24); c.save(); c.translate(0,-215+8*math.sin(t*4)); c.scale(1,.3); c.arc(0,0,95,0,7); c.restore(); st(c,13,'#fff1a8'); c.restore()
        titolo(c,['E TU COSA','PENSAVI?'],330,130,back((e+.05)/.25),['#ffffff','#ffe27a']); firma(c,W,60,130); return
    ls,r,k=Q[i]; sfondo(c,W,H,k,t); riv=e>4.1; f=e-4.1
    if riv and i==1: # buio
        col(c,'#07070c',ease(f/.25)); c.paint()
        for s in(-1,1): 
            if (t%1.6)>.1: c.arc(540+s*62,900,34,0,7); col(c,'#ffffff'); c.fill(); c.arc(540+s*62+10*math.sin(t*3),900,13,0,7); col(c,INK); c.fill()
    else:
        yy=930 if not riv else 850; c.save(); c.translate(540,yy+(0 if riv else 0)); z=1.25 if not riv else .72; c.scale(z,z)
        if not riv: c.translate(0,40*math.sin(min(1,e/.3)*math.pi)*-1); corpo(c,SK,'#e8573f',(.0,.0))
        else: corpo(c,SK,'#e8573f',(.0,.0) if i==0 else (.5,.5))
        c.translate(0,-150); testa(c,SK,t,bocca=(.55 if e>2.0 and not riv else -2 if riv else 0),occhi='g' if e>1.6 and not riv else 'f' if riv else 'n',gx=.8*math.sin(t*4) if e>2 else 0,gy=-.9 if e<2 else 0); 
        if e>1.8 and not riv: rossore(c,t)
        c.restore()
        if riv: (pentola if i==0 else anello)(c,f)
    titolo(c,ls[:1] if e<1.0 else ls,325,104,back((e+.03)/.22) if e<1 else 1,['#ffffff','#ffe27a'])
    if 2.0<e<4.1:
        q=(e-2.0)/2.1; c.new_sub_path(); c.arc(150,1000,62,0,7); col(c,INK,.85); c.fill(); c.new_sub_path(); c.arc(150,1000,50,-math.pi/2,-math.pi/2+2*math.pi*(1-q)); st(c,12,'#ffe27a'); txt(c,str(3-int(q*3)),150,1025,72)
    if riv: titolo(c,[r],1530,116,back(f/.22),['#ffe27a'])
    firma(c,W,60,130)
eff=[]
for j in range(3): b=j*L; eff+=[(b,'whoosh'),(b+.05,'pop'),(b+1,'thud'),(b+2.0,'tick'),(b+2.7,'tick'),(b+3.4,'tick'),(b+4.1,'ding')]
eff+=[(3*L,'whoosh'),(3*L+.1,'boing')]
fai('doppio',draw,DUR,eff,'Jane Street.mp3',12,[.4,1.4,3.2,5.6,8.2,11.8,15,18.2,20])
