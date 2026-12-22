from serie import *
F=VOCI+'/fagiani/narr.flac'
vo=Racconto([
 (F,[(0,2.44,"A gennaio quest'isola è in Francia…"),(3.19,4.01,"A febbraio"),(4.30,5.05,"è in Spagna.")]),
 (F,[(6.07,7.66,"Eppure nessuno la sposta.")]),
 (F,[(8.71,9.97,"È l'Isola dei Fagiani:"),(10.31,12.80,"duecento metri di alberi in mezzo a un fiume,"),(13.19,14.39,"proprio sul confine.")]),
 (F,[(15.33,17.17,"Francia e Spagna fanno a turno:"),(17.59,18.45,"sei mesi l'una…"),(18.87,19.85,"sei mesi l'altra.")]),
 (F,[(20.87,23.71,"E chi la governa per la Francia, che non ha più un re,"),(24.01,25.79,"ha il titolo di… viceré.")]),
 (F,[(26.72,29.10,"Viceré di un'isola dove non abita nessuno."),(29.60,30.34,"E i fagiani?"),(30.80,31.52,"Nemmeno uno.")]),
 (F,[(32.57,33.72,"Se fosse tua a metà…"),(34.11,36.53,"la vorresti d'estate o d'inverno?")])])
S=vo.seg; T=vo.T
def cielo(c,t,ks=('#ffb27a','#ffd6a0','#fff0cf')):
    grad(c,0,900,ks); col(c,'#fff6dd'); c.arc(820,470,90,0,7); c.fill()
def sponde(c,t):
    col(c,'#b98aa8'); c.move_to(-60,900); c.curve_to(100,640,260,700,420,860); c.line_to(420,930); c.line_to(-60,930); c.close_path(); c.fill()
    col(c,'#9b7fb0'); c.move_to(1140,900); c.curve_to(980,600,800,700,640,870); c.line_to(640,930); c.line_to(1140,930); c.close_path(); c.fill()
    for x,k,r in((70,'#fff3df','#d0563f'),(190,'#f7dcc0','#c44a38'),(900,'#ffffff','#a33c34'),(1010,'#fbeed8','#8f322d')):
        col(c,k); c.rectangle(x-42,826,84,74); c.fill_preserve(); st(c,5); c.move_to(x-56,828); c.line_to(x,786); c.line_to(x+56,828); c.close_path(); col(c,r); c.fill_preserve(); st(c,5); col(c,'#5c6b8a'); c.rectangle(x-12,852,24,26); c.fill()
def acqua(c,t,y=895): grad(c,y,1920,('#3f9fb0','#1e6f8c','#164f6e')); onde(c,t,y+10,1920)
def albero(c,x,y,s,t,k='#3f8f5a',neve=0):
    o=math.sin(t*1.6+x)*4; c.move_to(x,y); c.line_to(x+o*.4,y-110*s); st(c,30*s,INK); c.move_to(x,y); c.line_to(x+o*.4,y-110*s); st(c,17*s,'#7d5233')
    for lw,q in((9,INK),(0,k)):
        for a,b,r in((-44,-128,50),(44,-128,50),(0,-182,60),(0,-128,56)): c.new_sub_path(); c.arc(x+a*s+o,y+b*s,r*s+lw,0,7)
        col(c,q); c.fill()
    col(c,'#ffffff',.18); c.arc(x-18*s+o,y-196*s,24*s,0,7); c.fill()
    if neve:
        for a,b,r in((-46,-160,30),(0,-222,40),(46,-160,30)): c.save(); c.translate(x+a*s+o,y+b*s); c.scale(1,.55); c.arc(0,0,r*s*1.25,0,7); c.restore(); col(c,'#ffffff'); c.fill()
AL=[(-300,-14,.95),(-205,-52,1.15),(-95,-62,1.0),(120,-62,1.2),(222,-48,1.0),(312,-12,.9),(-250,34,.8),(262,38,.85)]
def isola(c,t,x=540,y=1040,s=1.,neve=0,soloprato=0,alb=AL,k='#3f8f5a'):
    c.save(); c.translate(x,y); c.scale(s,s)
    for rx,ry,dy,q in((440,122,26,'#ffffff'),(425,112,20,'#c99b62'),(410,100,0,'#8fbf62' if not neve else '#eef4f7')):
        c.save(); c.translate(0,dy); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore(); col(c,q,.45 if q=='#ffffff' else 1); c.fill_preserve(); st(c,8) if q!='#ffffff' else c.new_path()
    if not soloprato:
        for a,b,z in alb: albero(c,a,b,z,t,k if (a*7)%3 else '#4fa267',neve)
    c.restore()
def cal(c,x,y,mese,p,k,s=1.):
    """foglio di calendario che si gira (p da 0 a 1)"""
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-215,-100,430,210,24); col(c,'#ffffff'); c.fill_preserve(); st(c,10)
    c.save(); c.scale(1,max(.03,p)); rr(c,-215,-100,430,210,24); col(c,'#ffffff'); c.fill_preserve(); st(c,10); rr(c,-215,-100,430,66,20); col(c,k); c.fill_preserve(); st(c,8); txt(c,mese,0,62,74,INK); c.restore()
    for q in(-130,130): c.move_to(q,-124); c.line_to(q,-82); st(c,18); c.move_to(q,-124); c.line_to(q,-82); st(c,8,'#c9ced8')
    c.restore()
MESI='GFMAMGLASOND'
def anno(c,t,e,d):
    grad(c,0,1920,('#27304f','#3a4a78','#27304f')); cx,cy,R=540,850,440; pr=cl(e/(d*.93)); m=(1+pr*12)%12   # parte da febbraio
    cur=int(m)
    for i in range(12):
        a=-math.pi/2+i*math.pi/6; es=1<=i<=6; vis=back((e-i*.035)/.3); r=R*vis*(1.07 if i==cur else 1)
        c.move_to(cx,cy); c.arc(cx,cy,max(1,r),a,a+math.pi/6); c.close_path(); col(c,('#f8c630' if es else '#4a78d8') if i!=cur else ('#ffdc62' if es else '#7ba2f2')); c.fill_preserve(); st(c,7)
        if vis>.6: b=a+math.pi/12; txt(c,MESI[i],cx+math.cos(b)*r*.85,cy+math.sin(b)*r*.85+22,62,INK if es else '#ffffff')
    c.arc(cx,cy,R*.66,0,7); col(c,'#2f89a3'); c.fill_preserve(); st(c,9)
    c.save(); c.arc(cx,cy,R*.65,0,7); c.clip(); isola(c,t,cx,cy+120,.60,soloprato=0,alb=[z for z in AL if abs(z[0])>150]); asta(c,cx-40,cy+110,270,'es' if 1<=cur<=6 else 'fr',t,1,150,100); c.restore()
    a=-math.pi/2+m*math.pi/6; c.arc(cx+math.cos(a)*(R+34),cy+math.sin(a)*(R+34),24,0,7); col(c,'#ff5a4f'); c.fill_preserve(); st(c,8)
    if t>=T(3,1): p=back((t-T(3,1))/.25); cartello(c,820,1385-1050,'SPAGNA','6 mesi',p*.8,'#f8c630',w=330)
    if t>=T(3,2): p=back((t-T(3,2))/.25); cartello(c,260,335,'FRANCIA','6 mesi',p*.8,'#7ba2f2',w=330)
def fagiano(c,x,y,s,t):
    c.save(); c.translate(x,y+abs(math.sin(t*7))*-10); c.scale(s,s)
    for a in(-.22,-.10,.02): c.save(); c.rotate(a); c.move_to(60,-14); c.curve_to(180,-40,300,-30,380,-6); c.curve_to(300,6,180,24,60,20); c.close_path(); col(c,'#b5743a'); c.fill_preserve(); st(c,7); c.restore()
    for q in(-20,24): c.move_to(q,60); c.line_to(q-4,112); c.line_to(q-26,114); st(c,9,'#d99a3a')
    c.save(); c.scale(1.35,.9); c.arc(0,10,76,0,7); c.restore(); col(c,'#c4652f'); c.fill_preserve(); st(c,9)
    for a,b in((-30,0),(0,26),(34,2),(4,-22),(56,26)): c.arc(a,b,8,0,7); col(c,'#6b2f1b'); c.fill()
    c.move_to(-70,0); c.curve_to(-120,-40,-126,-90,-116,-120); c.line_to(-66,-120); c.curve_to(-60,-80,-50,-50,-20,-34); c.close_path(); col(c,'#1f7a5c'); c.fill_preserve(); st(c,8)
    c.move_to(-122,-84); c.line_to(-62,-84); st(c,14,'#ffffff')
    c.arc(-96,-134,40,0,7); col(c,'#1f7a5c'); c.fill_preserve(); st(c,8); c.arc(-104,-132,20,0,7); col(c,'#e23a45'); c.fill(); c.arc(-104,-136,9,0,7); col(c,'#ffffff'); c.fill(); c.arc(-106,-136,5,0,7); col(c,INK); c.fill()
    c.move_to(-134,-140); c.line_to(-168,-126); c.line_to(-132,-118); c.close_path(); col(c,'#f2c25a'); c.fill_preserve(); st(c,6); c.restore()
def divisa(c):
    pass
def vicere(c,x,piedi,s,t,cor,br=(0,0),**k):
    persona(c,x,piedi,s,t,'#23355f',br,**k)
    c.save(); c.translate(x,piedi-640*s); c.scale(s,s)
    c.move_to(-96,40); c.line_to(84,330); st(c,46); c.move_to(-96,40); c.line_to(84,330); st(c,32,'#e23a45')
    for q in(-1,1): rr(c,q*112-44,30,88,30,12); col(c,'#f7c948'); c.fill_preserve(); st(c,6)
    for y in(110,180,250): c.arc(-30,y,10,0,7); col(c,'#f7c948'); c.fill_preserve(); st(c,4)
    c.restore()
    if cor<1e9:
        def f(c): c.translate(0,-104-cor); c.rotate(.05*math.sin(t*3)); corona(c,1.02)
        sulla_testa(c,x,piedi,s,f,t=t)
def draw(c,t):
    i=max(j for j in range(7) if t>=S[j][0]-(.12 if j else 1)); e=t-S[i][0]+(.12 if i else 0); d=(S[i+1][0] if i<6 else vo.dur)-S[i][0]
    if i==0:
        entra(c,e+.4 if e<0 else 1); feb=t>=T(0,1); p=back((t-T(0,1))/.35) if feb else 1; q=(t-T(0,1))
        cielo(c,t); sponde(c,t); acqua(c,t); isola(c,t)
        if not feb: fl,su='fr',1
        elif q<.35: fl,su='fr',1-ease(q/.35)
        else: fl,su='es',ease((q-.35)/.55)
        asta(c,520,1010,430,fl,t,su,250,165)
        txt(c,"QUEST'ISOLA",540,300,96,st=INK,sw=26); txt(c,'CAMBIA NAZIONE',540,402,96,'#ffe08a',st=INK,sw=26)
        cal(c,540,1285,'FEBBRAIO' if feb else 'GENNAIO',p,'#e2453f' if feb else '#3f6fd0')
    if i==1:
        entra(c,e); cielo(c,t); sponde(c,t); acqua(c,t); x=math.sin(t*34)*3 if e>.25 else 0; isola(c,t,430+x,1040,.92); asta(c,412+x,1012,400,'es',t,1,220,146)
        bx=905+10*math.sin(t*9); c.move_to(800+x,1052); c.line_to(bx-40,1075); st(c,15); c.move_to(800+x,1052); c.line_to(bx-40,1075); st(c,7,'#e9d7a8')
        c.save(); c.translate(bx,1090); c.rotate(-.13+.03*math.sin(t*14)); c.move_to(-90,-10); c.line_to(120,-10); c.line_to(84,60); c.line_to(-62,60); c.close_path(); col(c,'#e2453f'); c.fill_preserve(); st(c,9)
        rr(c,-46,-86,92,78,12); col(c,'#ffffff'); c.fill_preserve(); st(c,8); col(c,'#8fd0f0'); c.rectangle(-26,-68,50,34); c.fill_preserve(); st(c,5); c.restore()
        for n in range(4): u=(t*1.9+n/4)%1; c.arc(bx-20-u*60,1010-u*150,12+u*34,0,7); col(c,'#ffffff',.8*(1-u)); c.fill()
        for n in range(5): u=(t*2.6+n/5)%1; c.arc(bx-110-u*90,1150+math.sin(n*2)*26,20*(1-u)+4,0,7); col(c,'#ffffff',.9*(1-u)); c.fill()
        if e>.5: p=back((e-.5)/.25); c.save(); c.translate(430,560); c.scale(p,p); txt(c,'NIENTE.',0,0,110,'#ffffff',st=INK,sw=28); c.restore()
    if i==2:
        entra(c,e); grad(c,0,1920,('#cfe3a0','#b8d58a')); 
        for sx,k in((-1,'#f3d58c'),(1,'#a9c8ee')):
            pts=[(540+sx*lerp(300,350,.5+.5*math.sin(y*.004+(1 if sx>0 else .3))),y) for y in range(-60,2000,40)]
            c.move_to(-60 if sx<0 else 1140,-60); [c.line_to(*z) for z in pts]; c.line_to(-60 if sx<0 else 1140,2000); c.close_path(); col(c,k); c.fill()
        L=[(540-lerp(300,350,.5+.5*math.sin(y*.004+.3)),y) for y in range(-60,2000,40)]; R=[(540+lerp(300,350,.5+.5*math.sin(y*.004+1)),y) for y in range(-60,2000,40)]
        c.move_to(*L[0]); [c.line_to(*z) for z in L+R[::-1]]; c.close_path(); col(c,'#3f9fb0'); c.fill_preserve(); st(c,10); c.save(); c.move_to(*L[0]); [c.line_to(*z) for z in L+R[::-1]]; c.close_path(); c.clip(); onde(c,t,-20,1920); c.restore()
        # isola dall'alto
        g=back(e/.35); c.save(); c.translate(540,850); c.scale(g,g); c.save(); c.scale(150,430); c.arc(0,0,1,0,7); c.restore(); col(c,'#8fbf62'); c.fill_preserve(); st(c,11)
        for n in range(26): a=n*2.4; r=math.sqrt((n+.5)/26)*.80; x,y=math.cos(a)*r*125,math.sin(a)*r*390; c.arc(x,y,34+6*math.sin(n),0,7); col(c,'#3f8f5a' if n%3 else '#4fa267'); c.fill_preserve(); st(c,6)
        c.restore()
        u=ease((t-T(2,1))/.6)
        if T(2,1)<t<T(2,2):
            x=775; y0,y1=850-425*u,850+425*u; c.move_to(x,y0); c.line_to(x,y1); st(c,20); c.move_to(x,y0); c.line_to(x,y1); st(c,9,'#ffffff')
            for y,q in((y0,1),(y1,-1)): c.move_to(x-26,y+30*q); c.line_to(x,y); c.line_to(x+26,y+30*q); st(c,20); c.move_to(x-26,y+30*q); c.line_to(x,y); c.line_to(x+26,y+30*q); st(c,9,'#ffffff')
            if u>.7: c.save(); c.translate(735,1345); txt(c,'200 m',0,30,92,'#ffe08a',st=INK,sw=26); c.restore()
        if t>T(2,2): p=ease((t-T(2,2))/.7); tratti(c,[(772+22*math.sin(y*.006+1),y) for y in range(-20,1400,20)][:max(2,int(71*p))],1,20)
        for x,k,n in((104,'es','SPAGNA'),(976,'fr','FRANCIA')): bandiera(c,x-70,520,140,94,k,t); c.save(); c.translate(x,690); c.rotate(-math.pi/2 if x<500 else math.pi/2); c.restore(); txt(c,n,x,676,38,INK)
    if i==3: entra(c,e); anno(c,t,e,d)
    if i==4:
        entra(c,e); sfondo_re(c,t); on=t>=T(4,1,.55); q=(t-T(4,1,.55)); cor=0 if q>.28 else lerp(620,0,(cl(q/.28))**2)
        bandiera(c,95,560,250,166,'fr',t)
        vicere(c,560,1590,1.12,t,cor if on else 1e9,(.05,.05) if not on else (.5,.5),occhi='g' if not on else 'n',bocca=-2 if on and q>.35 else 0,gx=.0,gy=-1 if t>T(4,1) and not on else 0)
        if T(4,0,.55)<t<T(4,1,.3):
            p=back((t-T(4,0,.55))/.25); c.save(); c.translate(850,560); c.scale(p*1.05,p*1.05); corona(c,1.); c.restore()
            u=ease((t-T(4,0,.8))/.25)
            if u>0: 
                for lw,k in((44,INK),(28,'#ff5a4f')): c.move_to(730,630); c.line_to(lerp(730,970,u),lerp(630,390,u)); st(c,lw,k)
        if q>.28: 
            for n in range(12): a=n*math.pi/6; r=300+90*out((q-.28)/.5); u=cl((q-.28)/.6); c.move_to(560+math.cos(a)*r,560+math.sin(a)*r); c.line_to(560+math.cos(a)*(r+60*(1-u)),560+math.sin(a)*(r+60*(1-u))); st(c,12,'#ffe08a') if u<1 else c.new_path()
            p=back((q-.3)/.25); c.save(); c.translate(610,345); c.scale(max(.02,p),max(.02,p)); txt(c,'VICERÉ',0,0,136,'#ffe08a',st=INK,sw=36); c.restore()
    if i==5:
        entra(c,e); cielo(c,t,('#8fb4dc','#c9dcef','#f3ead8')); col(c,'#f3ead8'); c.rectangle(-100,890,1300,90); c.fill(); acqua(c,t,960); isola(c,t,540,1160,1.12,alb=[(-330,-10,1.0),(-262,-46,1.2),(300,-34,1.15),(365,0,.95)])
        sg=t>=T(5,1); lx=300 if sg else 540; 
        x=lerp(540,330,ease((t-T(5,1)+.15)/.3)); vicere(c,x,1215,.62,t,0,(.05,.05),occhi='n' if sg else 'n',gx=1 if sg else math.sin(t*2.6),gy=0,bocca=0 if t<T(5,2)+.1 else -1)
        if e>.75: p=back((e-.75)/.25); cartello(c,300,430,'ABITANTI','0',p,w=400,h=210)
        if sg:
            u=t-T(5,2)
            if u<0: p=back((t-T(5,1))/.25); fagiano(c,690,1090,.92*p,t)
            else:
                poof(c,720,1040,u/.5,170); p=back((u-.1)/.25); cartello(c,790,430,'FAGIANI','0',p if u>.1 else 0,w=400,h=210)
    if i==6:
        entra(c,e); 
        for s in(0,1):
            c.save(); c.rectangle(0 if s==0 else 540,-100,540,2100); c.clip()
            if s==0: grad(c,0,900,('#3fb4ec','#a8e0f6')); col(c,'#ffd94a'); c.arc(180,560,88+4*math.sin(t*4),0,7); c.fill()
            else: grad(c,0,900,('#6f86a6','#b9c8d8'))
            grad(c,895,1920,('#33b5c4','#1a7f9e') if s==0 else ('#5f8ba3','#33566f')); onde(c,t,905,1920)
            isola(c,t,540,1060,1.1,neve=s,k='#3f9a55' if s==0 else '#4d7a68')
            if s:
                for n in range(46): x=540+(n*97.3+math.sin(t+n)*26)%540; y=(n*173.7+t*170*(.7+n%4*.15))%1500; c.arc(x,y,5+n%4*2,0,7); col(c,'#ffffff',.9); c.fill()
            c.restore()
        asta(c,540,1030,500,'es' if int(t*1.6)%2 else 'fr',t,1,0.1,.1) if 0 else None
        tratti(c,[(540,430),(540,1330)],1,16)
        for x,k,n in((270,'#ffe08a','ESTATE'),(810,'#d9efff','INVERNO')):
            p=back((t-T(6,1,.3 if x<500 else .65))/.25) if t>T(6,1,.3 if x<500 else .65) else 0
            if p>0: c.save(); c.translate(x,370); c.scale(p,p); txt(c,n,0,0,88,k,st=INK,sw=26); c.restore()
def sfondo_re(c,t):
    col(c,'#7c3f8c'); c.paint(); c.save(); c.translate(560,900); c.rotate(t*.06)
    for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
    col(c,'#ffffff',.10); c.fill(); c.restore()
eff=[(0,'pop'),(T(0,1),'whoosh'),(T(0,1)+.55,'ding'),(S[1][0],'whoosh'),(S[1][0]+.5,'thud'),(S[2][0],'whoosh'),(T(2,1),'pop'),(T(2,2),'whoosh'),(S[3][0],'whoosh')]+[(S[3][0]+.35*n,'tick') for n in range(12)]+[(T(3,1),'pop'),(T(3,2),'pop'),(S[4][0],'whoosh'),(T(4,0,.55),'pop'),(T(4,0,.8),'whoosh'),(T(4,1,.55)+.28,'ding'),(S[5][0],'whoosh'),(S[5][0]+.75,'pop'),(T(5,1),'boing'),(T(5,2),'whoosh'),(T(5,2)+.12,'pop'),(S[6][0],'whoosh'),(T(6,1,.3),'pop'),(T(6,1,.65),'pop')]
KS={'francia','spagna','isola','fagiani','duecento','sei','viceré','nessuno','uno','gennaio','febbraio','estate','inverno','destate','dinverno',"d'estate"}
if __name__=='__main__':
    monta('fagiani',draw,vo,eff,'Last Cappuccino in Rio',6,[0.02,3.3,3.9,5.6,8,10.5,12,13.5,15.3,17.6,20.2,20.9,22.5,25,26.3,27.6,28.8,30.6],KS)
