"""«Chi è il ladro?» n. 6: il ghiaccio galleggia, il diamante no. Uso: python3 diamante.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune31 import *
vo=Parlato(_H+'/voce_diamante',[
 ('a',["Uno di questi quattro|ha rubato un diamante,","e lo ha nascosto|nel suo bicchiere!","Quale?"]),
 ('a',["Giurano tutti|la stessa cosa:","«Ma no,|è solo ghiaccio!»"]),
 ('a',["Uno mente.","Hai sei secondi."]),
 ('muto',6.2),
 ('b',["È il numero due!","Il ghiaccio galleggia.","Il suo|è andato a fondo!"]),
 ('b',["Perché non è ghiaccio:","è il diamante!"]),
 ('b',["«Ehm…","cin cin?»"]),
 ('b',["Domani,|una storia vera:","il pinguino|che è diventato|generale."])],v=1.15,gap=.14,coda=.7)
I,T=vo.I,vo.T; FIN=vo.dur; LAD=1; LV=[232,196,150,214]; XS=[146,394,642,890]; BY=1330
VE=['#7a3f9c','#3f7fb8','#2f8f6b','#d0563f']; PE=['#f6d2b4',SK,'#a8683f','#f1c29a']
def h0(c): # signora con turbante e orecchini
    c.move_to(-120,-40); c.curve_to(-140,-200,140,-200,120,-40); c.curve_to(60,-92,-60,-92,-120,-40); c.close_path(); f_(c,'#e2a93b'); c.move_to(-100,-100); c.curve_to(-20,-60,60,-90,104,-120); st(c,7); c.arc(0,-108,22,0,7); f_(c,'#d8323c',7)
    for q in(-1,1): c.arc(q*114,46,14,0,7); f_(c,'#ffd23c',6)
def h1(c): # rosso con cilindro da festa
    for q in(-1,1): c.move_to(q*118,-30); c.curve_to(q*128,30,q*110,60,q*92,40); c.curve_to(q*96,0,q*92,-30,q*100,-60); c.close_path(); f_(c,'#c8562c',7)
    c.move_to(-86,-70); c.line_to(0,-256); c.line_to(86,-70); c.close_path(); f_(c,'#ff6b8a'); c.move_to(-58,-126); c.line_to(48,-150); st(c,16,'#ffe08a'); c.move_to(-34,-180); c.line_to(28,-196); st(c,13,'#ffe08a'); c.arc(0,-256,20,0,7); f_(c,'#ffe08a',7)
def h2(c): # occhiali tondi e pelato, barba nera
    c.move_to(-114,14); c.curve_to(-120,130,-60,168,0,170); c.curve_to(60,168,120,130,114,14); c.curve_to(90,48,46,42,0,42); c.curve_to(-46,42,-90,48,-114,14); c.close_path(); f_(c,'#2b2430',8); c.arc(0,66,22,.3,math.pi-.3); st(c,8,'#f3e6da')
    for q in(-1,1): c.new_sub_path(); c.arc(q*46,-18,38,0,7); st(c,8,'#ffd23c')
def h3(c): # caschetto biondo
    c.move_to(-126,60); c.curve_to(-160,-190,160,-190,126,60); c.line_to(92,64); c.curve_to(100,-30,70,-74,40,-78); c.curve_to(-10,-50,-60,-54,-90,-60); c.curve_to(-98,-10,-96,30,-92,64); c.close_path(); f_(c,'#ffd873',9)
HH=[h0,h1,h2,h3]
def sala(c,t):
    grad(c,0,1960,('#141a3f','#2a2f6b','#5a3a7a')); c.rectangle(90,440,900,560); f_(c,'#0f1433',14)
    for n in range(3):
        u=(t*.45+n/3)%1; x=(300,560,800)[n]; y=(600,560,620)[n]; k=('#ffd23c','#ff6b8a','#6fd6ff')[n]
        if u<.6:
            for j in range(12): a=j*math.pi/6; r=30+150*out(u/.6); c.new_path(); c.arc(x+math.cos(a)*r,y+math.sin(a)*r+50*u*u,8*(1-u),0,7); col(c,k,1-u); c.fill()
    for j in range(9): h=70+(j*67)%150; c.rectangle(90+j*100,1000-h,96,h); col(c,'#232a5c'); c.fill(); [ (c.rectangle(108+j*100+w*34,1000-h+16+r*36,16,18),col(c,'#ffd97a',.8 if (j+r+w)%3 else .15),c.fill()) for r in range(int(h//44)) for w in range(2)]
    c.rectangle(90,440,900,560); st(c,14,'#c98a52'); c.move_to(540,440); c.line_to(540,1000); st(c,12,'#c98a52')
    for j in range(13): x=20+j*88; y=430+50*math.sin(math.pi*((j%6)/6)); c.move_to(x-28,y); c.line_to(x+28,y); c.line_to(x,y+58); c.close_path(); f_(c,('#ffd23c','#ff6b8a','#6fd6ff','#8fe08a')[j%4],6)
def banco(c):
    c.rectangle(-300,BY-14,1700,900); f_(c,'#7a4326',12); c.rectangle(-300,BY-14,1700,54); f_(c,'#b06a3a',10)
    for j in range(-1,6): rr(c,j*216+18,BY+78,184,330,14); st(c,8,'#5a2f1a')
def tipo(c,k,t,occ,gx,gy,b):
    s=.76; c.save(); c.translate(XS[k],1010); c.scale(s,s); corpo1(c,PE[k],VE[k],PE[k]) if k==LAD and t>I(6) else corpo(c,PE[k],VE[k],(0,0))
    if k in(1,2): [ (c.move_to(0,26),c.line_to(q*46,0),c.line_to(q*46,54),c.close_path(),f_(c,'#d8323c' if k==1 else '#ffd23c',6)) for q in(-1,1)]
    c.translate(0,-150+4*math.sin(t*3+k)); 
    if k==3: c.save(); c.move_to(-120,-20); c.line_to(-128,90); c.line_to(128,90); c.line_to(120,-20); c.close_path(); f_(c,'#ffd873',8); c.restore()
    testa(c,PE[k],t+k*.7,bocca=b,occhi=occ,cap=False,gx=gx,gy=gy); HH[k](c); c.restore()
def draw(c,t):
    i=max(j for j in range(8) if t>=I(j)-(.05 if j else 1)); e=t-I(i); tg=T(4,1); tf=T(4,2); td=T(5,1); fuori=t>=td
    z=0 if i<4 else ease((t-tg)/.5)*.55 if t<tf else lerp(.55,1.,ease((t-tf)/.4)); 
    if i>=6: z=lerp(1.,.5,ease((t-I(6)+.05)/.4))
    k_=1+.02*min(t,10)/10+1.0*z; fx=lerp(530,lerp(518,XS[1],cl(z*1.5)),cl(z*1.5)); fy=lerp(1000,1150 if i<6 else 1090,z)
    c.save(); c.translate(530,1000); c.scale(k_,k_); c.translate(-fx,-fy); sala(c,t)
    for k in range(4):
        dice=i==1 and t>T(1,1); b=.55*abs(math.sin(t*11+k*1.3)) if dice else 0; occ='n'; gx=.8*math.sin(t*1.4+k*1.7); gy=0
        if i>=4 and k!=LAD: gx=1 if k<LAD else -1; gy=.4; occ='g' if fuori else 'n'
        if i>=4 and k==LAD: occ='g'; gx=.6*math.sin(t*3); b=.45*abs(math.sin(t*10)) if i==6 and t<vo.F(6) else 0; b=-2 if i==6 and t>T(6,1) else b
        tipo(c,k,t,occ,gx,gy,b)
    banco(c)
    for k in range(4):
        su=0
        if k==LAD and i>=6: su=ease((e-.1)/.3) if i==6 else 1
        if k==LAD and fuori:
            bicchiere(c,XS[k],BY+20-60*su,.80,t+k*.8,1,niente=1,rot=-.12*su,liv=LV[k]); 
            c.save(); c.translate(XS[k],BY+20-60*su); c.rotate(-.12*su); c.scale(.8,.8); c.restore()
        else: bicchiere(c,XS[k],BY+20,.80,t+k*.8,k==LAD,liv=LV[k])
        if z<.12 and i<5: numero(c,XS[k],BY+86,k+1,k==LAD and i>=4,34)
    if fuori:
        u=t-td; y=lerp(BY-31,BY-72,out(u/.45))-60*(ease((e-.1)/.3) if i==6 else 1 if i>6 else 0); x=XS[1]+(0 if i<6 else 0); s=lerp(.8,1.2,out(u/.45)); brilla(c,x,y,74*s,t,7); taglio(c,x,y,s,.12+.10*math.sin(t*3)); 
        if i>=6:   # la mano che alza il bicchiere
            su=ease((e-.1)/.3) if i==6 else 1; q=.76; A=((XS[1]+112*q,1010+72*q),(XS[1]+168,1200),(XS[1]+84,BY-86-60*su))
            for w,h in((54*q,INK),(38*q,VE[1])): c.new_path(); c.move_to(*A[0]); c.line_to(*A[1]); c.line_to(*A[2]); st(c,w,h)
            c.new_path(); rr(c,A[2][0]-52,A[2][1]-22,66,44,20); f_(c,PE[1],6)
    c.restore()
    if i==4 and t>tf+.12: p=back((t-tf-.12)/.3); X=530+(XS[1]-fx)*k_; Y=1000+(BY-36-fy)*k_; [ (c.new_path(),c.arc(X,Y,132*p,0,7),st(c,w,h)) for w,h in((26,INK),(13,'#ff5a4f'))]
    if i<4: serie_tag(c,'CHI È IL LADRO? N. 6')
    if i==0: titolo2(c,["DOV'È",'IL DIAMANTE?'],328,98,1,['#ffffff',Yl])
    if i==1: titolo2(c,['«È SOLO','GHIACCIO!»'],328,98,back((t-T(1,1))/.2),['#ffffff',Yl]) if t>T(1,1) else titolo2(c,['GIURANO TUTTI'],328,96,1,['#ffffff'])
    if i==2: titolo2(c,['UNO MENTE'],328,120,1,[Yl])
    if i==3:
        conto(c,e,330)
        if e>3.4: p=back((e-3.4)/.25); c.save(); c.translate(520,1510); c.scale(p,p); txt(c,'indizio: il ghiaccio cosa fa?',0,20,64,Yl,st=INK,sw=18); c.restore()
    if i==4: titolo2(c,['È IL NUMERO 2!'] if t<tg else ['IL GHIACCIO GALLEGGIA'] if t<tf else ['IL SUO NO!'],300,108,1,[Yl])
    if i==5 and fuori: titolo2(c,['IL DIAMANTE!'],300,112,back((t-td)/.2),[Yl])
    if i==6: titolo2(c,["IN QUANTI SECONDI","L'HAI VISTO?"],300,84,1,['#ffffff',Yl])
    if i==7:
        def d(c):
            c.save(); c.translate(530,930); c.rotate(t*.06); [ (c.new_path(),c.move_to(0,0),c.arc(0,0,900,j*math.pi/6,j*math.pi/6+math.pi/12),c.close_path(),col(c,'#8fd0f0'),c.fill()) for j in range(12)]; c.restore()
            guardia(c,240,1330,.74,t,1,gx=.6); guardia(c,824,1330,.74,t+1,1,spec=-1,gx=.6,baffo=1); pinguino(c,532,1290,.86,t,1,(.1,.1),med=3,occhi='s')
        invito(c,t,e,['DOMANI, STORIA VERA:','IL PINGUINO GENERALE'],['#ffffff',Yl],d)
eff=[(T(0,2),'pop'),(T(1,1),'pop'),(I(2),'thud')]+[(I(3)+k,'tick') for k in range(6)]+[(I(3)+3.4,'pop'),(I(4),'ding'),(tgx:=T(4,1),'whoosh'),(T(4,2),'thud'),(T(5,1),'whoosh'),(T(5,1)+.2,'ding'),(T(6,1),'ding'),(I(7),'whoosh')]
if __name__=='__main__':
    cornice('diamante',draw,vo,eff,'Last Cappuccino in Rio',5,[.02,T(0,1)+.4,T(1,1)+.5,T(2,0)+.4,I(3)+1.5,I(3)+4.6,T(4,0)+.5,T(4,1)+.9,T(4,2)+.8,T(5,1)+.6,T(6,1)+.4,T(7,0)+.7,FIN-.3],{'diamante','bicchiere','quale','ghiaccio','mente','sei','due','galleggia','fondo','cin','pinguino','generale'},y=1530)
