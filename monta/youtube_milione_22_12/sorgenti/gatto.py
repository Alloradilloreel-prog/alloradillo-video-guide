from com import *
DUR=20.0
K='#2b2733'
def micio(c,x,y,s,t,posa='s',occhi='a',giro=0):
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(giro)
    for q in(1,):
        w=0 if posa=='f' else math.sin(t*3+q)*12; c.move_to(q*22,78); c.curve_to(q*100,88,q*94+w,0,q*66+w,-34); c.curve_to(q*58+w,-60,q*88+w,-68,q*92+w,-44); st(c,27,'#efe6d8' if 0 else INK); c.move_to(q*22,78); c.curve_to(q*100,88,q*94+w,0,q*66+w,-34); c.curve_to(q*58+w,-60,q*88+w,-68,q*92+w,-44); st(c,18,'#4b4558')
    c.save(); c.scale(1,1.35); c.arc(0,30,50,0,7); c.restore(); col(c,'#4b4558'); c.fill_preserve(); st(c,7); c.save(); c.scale(1,1.3); c.arc(0,40,26,0,7); c.restore(); col(c,'#cfc6da'); c.fill()
    for q in(-1,1): c.move_to(q*46,-42); c.line_to(q*42,-96); c.line_to(q*8,-70); c.close_path(); col(c,'#4b4558'); c.fill_preserve(); st(c,7)
    c.arc(0,-30,50,0,7); col(c,'#4b4558'); c.fill_preserve(); st(c,7)
    for q in(-1,1):
        if occhi=='c' or occhi=='o' and q==1: c.arc(q*19,-32,11,math.pi*1.1,math.pi*1.9); st(c,5,'#f2d64b'); continue
        c.arc(q*19,-34,14,0,7); col(c,'#f2d64b'); c.fill(); g={'l':-5,'r':5}.get(occhi,0); c.rectangle(q*19-3+g,-43,6,18); col(c,INK); c.fill()
    c.move_to(-6,-17); c.line_to(6,-17); c.line_to(0,-10); c.close_path(); col(c,'#ef7f86'); c.fill()
    for q in(-1,1):
        for d in(-4,6): c.move_to(q*24,-14+d); c.line_to(q*62,-18+d*2); st(c,3,'#efe6d8')
    if posa=='m': c.save(); c.translate(0,2); c.scale(1,.8); c.arc(0,0,12+5*math.sin(t*20),0,7); c.restore(); col(c,'#7a1f2b'); c.fill()
    c.restore()
def pesce(c,x,y,s,t,lisca=False):
    c.save(); c.translate(x,y+math.sin(t*4+x)*6); c.scale(s,s)
    if lisca:
        c.move_to(-60,0); c.line_to(50,0); st(c,8,'#ffffff')
        for k in range(-3,3): c.move_to(k*16,-22); c.line_to(k*16,22); st(c,6,'#ffffff')
        c.arc(-64,0,20,0,7); col(c,'#ffffff'); c.fill(); c.arc(-68,-4,5,0,7); col(c,INK); c.fill(); c.move_to(50,0); c.line_to(76,-22); c.move_to(50,0); c.line_to(76,22); st(c,8,'#ffffff')
    else:
        c.move_to(44,0); c.line_to(86,-32); c.line_to(86,32); c.close_path(); col(c,'#e0662a'); c.fill_preserve(); st(c,6); c.save(); c.scale(1.5,1); c.arc(0,0,38,0,7); c.restore(); col(c,'#f28c3a'); c.fill_preserve(); st(c,6); c.arc(-30,-8,9,0,7); col(c,'#ffffff'); c.fill(); c.arc(-32,-8,4,0,7); col(c,INK); c.fill()
    c.restore()
def cornice(c,x,y,w,h,dentro):
    rr(c,x-34,y-34,w+68,h+68,14); col(c,'#d9a441'); c.fill_preserve(); st(c,9); rr(c,x-16,y-16,w+32,h+32,6); col(c,'#f3cf7c'); c.fill_preserve(); st(c,5); c.save(); c.rectangle(x,y,w,h); c.clip(); dentro(); c.restore(); c.rectangle(x,y,w,h); st(c,6)
def guardia(c,x,t,gx,bocca=0,occhi='n',passo=True,br=.05):
    c.save(); c.translate(x,1010+(abs(math.sin(t*7))*-14 if passo else 0)); c.scale(.98,.98); corpo(c,SK,'#2f4a7d',(.05,br)); 
    for q in(90,160,230): c.arc(0,q,9,0,7); col(c,'#f2c230'); c.fill_preserve(); st(c,3)
    c.translate(0,-150); testa(c,SK,t,bocca=bocca,occhi=occhi,cap=False,gx=gx)
    c.move_to(-122,-62); c.curve_to(-130,-160,130,-160,122,-62); c.close_path(); col(c,'#2f4a7d'); c.fill_preserve(); st(c,8); c.save(); c.translate(0,-62); c.scale(1,.22); c.arc(0,0,140,0,7); c.restore(); col(c,'#1d2f54'); c.fill_preserve(); st(c,7); c.arc(0,-104,17,0,7); col(c,'#f2c230'); c.fill_preserve(); st(c,4); c.restore()
QX,QY,QW,QH=215,520,650,480
def draw(c,t,W,H):
    T=t+1.0
    col(c,'#b8465a'); c.paint(); col(c,'#c2526a')
    for k in range(0,1080,90): c.rectangle(k,0,45,1500)
    c.fill(); col(c,'#f4e3cf'); c.rectangle(0,1440,1080,26); c.fill(); col(c,'#8a5426'); c.rectangle(0,1466,1080,460); c.fill()
    for k in range(6): c.move_to(0,1500+k*76); c.line_to(1080,1500+k*76)
    st(c,4,'#6f4219')
    # tempi: 0-2 gatto guarda; 2-2.9 salto; 2.9-6.6 mangia; 7 guardia entra; 9-13.2 guarda; 13.2-15.4 esce; 15.4 occhiolino; 16.8-18 esce; 18-21 altro quadro vuoto/ciclo
    mang=[3.5,4.5,5.5]; pes=[(330,650),(720,700),(480,830)]
    dent=2.75<=T<17.0
    def acqua():
        col(c,'#5fc0d8'); c.paint(); 
        for k in range(5): c.move_to(QX,QY+60+k*95+6*math.sin(T*2+k)); c.curve_to(QX+200,QY+30+k*95,QX+400,QY+90+k*95,QX+QW,QY+60+k*95); col(c,'#8fd9ea'); c.set_line_width(7); c.stroke()
        rit=ease((T-19.2)/.8)
        for n,(x,y) in enumerate(pes):
            if T<mang[n] or T>19.2: 
                if T>19.2: c.save(); c.translate((1-rit)*-700,0); pesce(c,x,y,1.15,T); c.restore()
                else: pesce(c,x,y,1.15,T)
            else: pesce(c,x,y,1.0,0,True)
        if dent:
            if T<mang[0]+.25: x,y=lerp(540,350,ease((T-2.75)/.6)),680
            elif T<mang[1]+.25: q=ease((T-mang[0]-.3)/.55); x,y=lerp(350,690,q),lerp(680,730,q)
            elif T<mang[2]+.25: q=ease((T-mang[1]-.3)/.55); x,y=lerp(690,500,q),lerp(730,830,q)
            else: q=ease((T-mang[2]-.4)/.5); x,y=lerp(500,540,q),lerp(830,800,q)
            fermo=T>6.4; m=any(0<T-k+.1<.5 for k in mang); micio(c,x,y,1.75 if fermo else 1.6,0 if 7.3<T<15.2 else T,'f' if 7.3<T<15.2 else 'm' if m else 's',('o' if 15.4<T<16.4 else 'l' if 9.9<T<10.7 else 'a') if fermo else 'a')
    cornice(c,QX,QY,QW,QH,acqua)
    # targhetta
    rr(c,340,1075,400,96,12); col(c,'#f3cf7c'); c.fill_preserve(); st(c,6)
    font(c,'Fraunces',40); txt(c,'Tre pesci' if T<11.2 or T>19.2 else 'Un gatto',540,1138,46,INK,f='Fraunces')
    if T<2.75:
        if T<2.1: micio(c,540,1420-6*abs(math.sin(T*3)),1.6,T,'s','a')
        else: q=(T-2.1)/.65; micio(c,540,lerp(1420,760,out(q)),lerp(1.6,1.3,q),T,'s','a')
    if 17.0<=T<19.4: q=cl((T-17.0)/.45); x=540+max(0,(T-17.5))*430; micio(c,x,lerp(800,1420,q*q)-(abs(math.sin((T-17.5)*9))*50 if T>17.5 else 0),1.75,T,'s','r')
    if 7.2<T<15.4:
        if T<9: x=lerp(-220,210,ease((T-7.2)/1.6)); gx=.9; b=0; oc='n'; ps=T<8.8
        elif T<13.2: x=210; gx=1.0; ps=False; b=0; oc='g' if 9.4<T<10.6 else 'n'
        else: x=lerp(210,-260,ease((T-13.2)/1.7)); gx=-1; ps=True; b=-2; oc='n'
        guardia(c,x,T,gx,b if T<13.2 else -2,oc,ps,lerp(.05,.72,ease((T-10.4)/.3)*(1-ease((T-11.6)/.3))))
        if 10.65<T<11.65:
            k=math.sin(T*40)*8; c.move_to(412,1050); c.line_to(474+k,1128); st(c,24); c.move_to(412,1050); c.line_to(474+k,1128); st(c,14,'#f2c230')
        if 9.4<T<10.6: txt(c,'?',330,700,190,'#ffffff',st=INK,sw=26)
        if 11.7<T<13.1: titolo(c,['OK, TUTTO','IN ORDINE'],320,100,back((T-11.7)/.22),['#ffffff','#ffe27a'])
    if T<3.6: titolo(c,['MAI LASCIARLO SOLO','IN UN MUSEO'],330,92,back((T-.88)/.25),['#ffffff','#ffe27a'])
    firma(c,W,60,130)
eff=[(0,'thud'),(2.1,'boing')]+[(k,'gulp') for k in(3.5,4.5,5.5)]+[(7.2,'tick'),(7.7,'tick'),(8.2,'tick'),(8.7,'tick'),(9.4,'pop'),(10.8,'tick'),(11.2,'pop'),(11.7,'ding'),(13.3,'tick'),(13.8,'tick'),(14.3,'tick'),(15.4,'ding'),(17,'whoosh'),(17.45,'thud'),(19.2,'whoosh')]
eff=[(max(0,x-1.0),k) for x,k in eff]
fai('gatto',draw,DUR,eff,'Running Errands.mp3',20,[.2,1.3,3.6,5.8,8.8,10.1,11.3,14.8,17])
