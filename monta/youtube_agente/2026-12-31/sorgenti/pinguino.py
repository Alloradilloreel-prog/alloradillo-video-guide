"""Animali nella storia vera n. 1: Sir Nils Olav, il pinguino generale (zoo di Edimburgo). Uso: python3 pinguino.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune31 import *
vo=Parlato(_H+'/voce_pinguino',[
 ('a',["Questo pinguino|è un generale.","Sul serio!"]),
 ('a',["Vive allo zoo|di Edimburgo,","si chiama|Sir Nils Olav,","ed è nella Guardia|del Re di Norvegia."]),
 ('a',["Nel 1972|i soldati norvegesi","lo scelgono|come mascotte.","E una visita|dopo l'altra,","lo promuovono."]),
 ('b',["Caporale.","Sergente.","Colonnello.","Nel 2008,","perfino cavaliere."]),
 ('b',["Un momento…","dal 1972?","Ma quanti anni ha,|questo pinguino?"]),
 ('b',["Infatti è il terzo!","Cambia il pinguino…","il grado resta."]),
 ('c',["Dal 2023|è generale maggiore:","il terzo grado|più alto","dell'esercito|norvegese."]),
 ('c',["E tu,|davanti a lui…","lo faresti,|il saluto?"])],v=1.18,gap=.18,coda=1.2)
I,T=vo.I,vo.T; FIN=vo.dur
def raggi(c,x,y,t,k,a=.2):
    c.save(); c.translate(x,y); c.rotate(t*.06)
    for j in range(12): c.new_path(); c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path(); col(c,k,a); c.fill()
    c.restore()
def zoo(c,t,cast=1,y=1010):
    grad(c,0,y,('#5cb3e6','#a9dcf3','#f3fbff')); [nuvola(c,a+t*9,b,s) for a,b,s in((160,560,.6),(900,500,.7))]
    if cast: # rocca e castello
        c.move_to(560,y+10); c.line_to(640,850); c.line_to(1100,820); c.line_to(1100,y+10); c.close_path(); f_(c,'#7d8a7a',8)
        for x,w,h in((660,110,90),(770,140,150),(910,120,100),(1020,90,130)):
            c.rectangle(x,848-h,w,h+10); f_(c,'#b7a58c',8); [ (c.rectangle(x+q*w/4+2,832-h,w/8,18),f_(c,'#b7a58c',5)) for q in range(4)]; rr(c,x+w/2-12,872-h,24,40,10); f_(c,'#5a4f48',5)
    c.move_to(-20,y); c.curve_to(300,y-40,700,y-10,1100,y-30); c.line_to(1100,1960); c.line_to(-20,1960); c.close_path(); f_(c,'#8cc46a',9)
    c.save(); c.translate(530,1420); c.scale(1,.24); c.new_path(); c.arc(0,0,640,0,7); c.restore(); f_(c,'#d9e3e8',9)
def petto(c,l1,l2,x,y,p,k='#ffd23c',w=460):
    if p<=0: return
    c.save(); c.translate(x,y); c.scale(p,p); rr(c,-w/2,-64,w,128,24); f_(c,k,10); q=64; font(c,'Inter ExtraBold',q)
    while wid(c,l1)>w-50: q-=2; font(c,'Inter ExtraBold',q)
    txt(c,l1,0,-2 if l2 else 22,q,INK); (txt(c,l2,0,48,42,'#7a3f1a') if l2 else None); c.restore()
def coriandoli(c,t,n=46):
    for j in range(n): x=(j*211)%1080+20*math.sin(t*3+j); y=(j*167+t*(230+j%5*40))%1960; c.save(); c.translate(x,y); c.rotate(t*4+j); c.rectangle(-9,-5,18,10); col(c,('#ffd23c','#d8323c','#ffffff','#3f7fb8')[j%4]); c.fill(); c.restore()
G_=[('CAPORALE','1982'),('SERGENTE','1987'),('COLONNELLO IN CAPO','2005'),('CAVALIERE','2008')]
def draw(c,t):
    i=max(j for j in range(8) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        zoo(c,t,0); raggi(c,530,1000,t,'#ffffff',.22)
        for x,sp,s in((60,1,.66),(1010,-1,.66)): guardia(c,x,1330,s,t+x,1,sp,gx=.8,baffo=x>500)
        guardia(c,232,1420,.80,t,1,1,gx=.9,occ='g',baffo=1); guardia(c,842,1420,.80,t+.7,1,-1,gx=.9,occ='g')
        s=1.12; pinguino(c,532,1440,s,t,1,(.12+.05*math.sin(t*4),.12+.05*math.sin(t*4)),occhi='s',med=3,becco=0)
    if i==1:
        zoo(c,t,1); ig=t>T(1,2); pinguino(c,400,1430,1.05,t,1,(.1,.1+.9*ease((t-T(1,1))/.3) if not ig else .1),cam=0,med=3,occhi='n',gx=.4,becco=.7*abs(math.sin(t*9)) if T(1,1)<t<T(1,2) else 0)
        if ig: u=back((t-T(1,2))/.3); c.move_to(820,1420); c.line_to(820,1420-600*u); st(c,24); c.move_to(820,1420); c.line_to(820,1420-600*u); st(c,12,'#e9e2d2'); norvegia(c,828,1420-600*u,250,170,t) if u>.4 else None
        else: petto(c,'ZOO DI EDIMBURGO','',790,1040,back(e/.3),'#fff6df',470) if t<T(1,1) else petto(c,'SIR NILS OLAV','piacere!',790,1040,back((t-T(1,1))/.25),'#ffd23c',470)
    if i==2:
        zoo(c,t,1); pr=t>=T(2,2); a=T(2,1)
        for n,x in enumerate((160,410)): guardia(c,x,1420-14*abs(math.sin(t*6+n))*(not pr),.78,t+n,1 if pr else 0,1,gx=.9,occ='g',baffo=n,bocca=0)
        h=-90*abs(math.sin(cl((t-a)/.5)*math.pi)); m=0 if not pr else 1+int(cl((t-T(2,3))/.5)*2.2) if t>T(2,3) else 1
        pinguino(c,790,1430+h,.92,t,1 if t>T(2,3) else 0,(.1+.7*(a<t<a+.7),.1+.7*(a<t<a+.7)),cam=1 if t<a else 0,gx=-.7,occhi='g' if t>a else 'n',med=m)
        if t>T(2,3): p=ease((t-T(2,3))/.5); [ (c.move_to(980,1330),c.line_to(980,1330-380*p),st(c,w,k)) for w,k in((40,INK),(22,Yl))]; c.move_to(980,1330-380*p-60); c.line_to(1030,1330-380*p+10); c.line_to(930,1330-380*p+10); c.close_path(); f_(c,Yl,9)
    if i==3:
        grad(c,0,1960,('#8a2430','#c8433f','#f0905a')); raggi(c,530,1000,t,'#ffd9a0',.18)
        k=max(q for q in range(4) if t>=T(3,(0,1,2,3)[q])-(.05 if q else 9))
        for q in range(4):
            h=90+q*110; x=60+q*245; c.rectangle(x,1420-h,240,h+600); f_(c,('#f3d9a8','#ecc987','#e4b765','#ffd23c')[q],9); txt(c,G_[q][1],x+120,1420-h+76,64,INK if q<=k else '#b08a4a')
        x=60+k*245+120; y=1420-(90+k*110); u=cl((t-(T(3,k)-.05 if k else I(3)))/.28)
        if k and u<1: x-=245*(1-u); y+=110*(1-u)-120*math.sin(u*math.pi)
        pinguino(c,x,y,.62,t,1 if k>=1 else 0,(.1+.8*(u<1),.1+.8*(u<1)),occhi='s' if k>1 else 'n',med=min(3,k+1))
        if k==3: 
            q=out((t-T(3,4)+.1)/.35)   # una mano gli posa la spada sulla spalla
            if q>0:
                X,Y=x-92,y-250-190*(1-q); c.save(); c.translate(X,Y); c.rotate(.30); c.translate(-X,-Y)
                for w,h in((74,INK),(56,'#27355e')): c.new_path(); c.move_to(X-900,Y+10); c.line_to(X-330,Y+6); st(c,w,h)
                c.rectangle(X-262,Y-9,262,18); f_(c,'#e9eef6',7); c.rectangle(X-282,Y-46,20,92); f_(c,'#ffd23c',7); c.rectangle(X-340,Y-10,60,20); f_(c,'#7a4326',7); c.arc(X-318,Y+4,32,0,7); f_(c,'#ffffff',7); c.restore()
    if i==4:
        grad(c,0,1960,('#2b4a6b','#4a7fa0','#8fc4d6')); raggi(c,530,900,t,'#ffffff',.08); v=ease((t-T(4,1)-.75)/.4)
        z=1.28 if v<.5 else 1.12; pinguino(c,530,1440,z,t,1,(.1,.1),occhi='n' if t>T(4,1) else 'g',gx=.9*math.sin(t*2.2),barba=v>.5,med=3)
        if v>.5: c.move_to(806,1440); c.line_to(806,1140); c.curve_to(806,1070,730,1070,734,1130); st(c,34); c.move_to(806,1440); c.line_to(806,1140); c.curve_to(806,1070,730,1070,734,1130); st(c,18,'#9a5b2e')
    if i==5:
        zoo(c,t,0); g=T(5,1); r=T(5,2); q=0 if t<g else min(2,int((t-g)/.55)+0)
        q=2 if t>=r else q
        if t<g: q=-1
        for n in range(3):
            x=(196,530,864)[n]; on=q in(-1,n); pinguino(c,x,1400,.80,t+n*.9,0,(.1,.1),occhi='n' if n==2 or q<0 else 'f' if n<q else 'n',gx=0 if q<0 else -.6 if n>q else 0)
            c.arc(x,1400-130,40,0,7); f_(c,'#ffd23c' if n==2 else '#ffffff',7); txt(c,('1°','2°','3°')[n],x,1287,44,INK)
        # cappello con stella che passa di testa in testa
        X=(196,530,864); 
        if t<g: hx,hy=196,0
        else: u=cl((t-g)/1.15)*2; n=min(1,int(u)); w=u-n; hx=lerp(X[n],X[n+1],ease(w)); hy=-150*math.sin(cl(w)*math.pi)
        c.save(); c.translate(hx,1400-.8*500-62+hy); c.scale(.86,.86); c.move_to(-104,0); c.curve_to(-140,-110,140,-110,104,0); c.close_path(); f_(c,'#27355e'); rr(c,-104,-16,208,34,12); f_(c,'#d8323c',8); c.move_to(-96,18); c.curve_to(-50,46,50,46,96,18); c.close_path(); f_(c,'#1d2130',7); c.arc(0,-46,24,0,7); f_(c,'#ffd23c',6); txt(c,'★',0,-35,32,'#a8701a',f='DejaVu Sans'); c.restore()
    if i==6:
        grad(c,0,1960,('#1f3f86','#3f6fc0','#a9cdf0')); raggi(c,400,900,t,'#ffffff',.12); s2=t>=T(6,1); (c.move_to(62,1440),c.line_to(62,460),st(c,24),c.move_to(62,1440),c.line_to(62,460),st(c,12,'#e9e2d2'),norvegia(c,70,470,250,170,t))
        c.rectangle(-20,1440,1120,600); f_(c,'#2b4a86',9)
        pinguino(c,340 if s2 else 530,1450,1.0 if s2 else 1.16,t,1,(.1,.1),occhi='s',med=3)
        if s2:
            for n in range(6):
                y=590+n*130; p=back((t-T(6,1)-n*.05)/.25); on=n==2
                if p>0: c.save(); c.translate(800,y); c.scale(p*(1.06 if on else 1),p*(1.06 if on else 1)); rr(c,-150,-54,300,108,20); f_(c,'#ffd23c' if on else '#dfe8f6',9); txt(c,f'{n+1}°',0,26,72,INK if on else '#93a5c4'); c.restore()
            if t>T(6,1)+.3: p=back((t-T(6,1)-.3)/.25); c.save(); c.translate(600,850); c.scale(p,p); c.move_to(-50,-30); c.line_to(0,-30); c.line_to(0,-58); c.line_to(50,0); c.line_to(0,58); c.line_to(0,30); c.line_to(-50,30); c.close_path(); f_(c,'#d8323c',9); c.restore()
        coriandoli(c,t)
    if i==7:
        zoo(c,t,0); raggi(c,530,1000,t,'#ffffff',.22); u=ease((t-T(7,1)+.05)/.25)
        guardia(c,232,1420,.80,t,1,1,gx=.9,occ='n',baffo=1); guardia(c,842,1420,.80,t+.7,1,-1,gx=.9)
        pinguino(c,532,1440,1.12+.10*u,t,1,(.12,.12),occhi='s',med=3,gx=0)
    c.restore()
    if i==0: titolo2(c,['QUESTO È','UN GENERALE'],270,118,1,['#ffffff',Yl]) if t<T(0,1) else titolo2(c,['SUL SERIO!'],270,132,back((t-T(0,1))/.2),[Yl])
    if i==1 and t>T(1,2): titolo2(c,['GUARDIA DEL RE','DI NORVEGIA'],270,96,1,['#ffffff',Yl])
    if i==2: titolo2(c,['1972: MASCOTTE'],270,104,1,[Yl]) if t<T(2,2) else None if t<T(2,3)+.03 else titolo2(c,['PROMOSSO!'],270,122,back((t-T(2,3))/.2),[Yl])
    if i==3: k=max(q for q in range(4) if t>=T(3,q)-(.05 if q else 9)); titolo2(c,[G_[k][0]+('!' if k==3 else '')],300,112,back((t-(T(3,k)-.05 if k else 0))/.18),[Yl])
    if i==4: titolo2(c,['UN MOMENTO…'],280,112,1,['#ffffff']) if t<T(4,1) else titolo2(c,['DAL 1972?!'],280,130,back((t-T(4,1))/.2),[Yl])
    if i==5: titolo2(c,['È IL TERZO!'],290,122,1,[Yl]) if t<T(5,1) else titolo2(c,['CAMBIA IL PINGUINO,','RESTA IL GRADO'],290,92,1,['#ffffff',Yl])
    if i==6: titolo2(c,['GENERALE MAGGIORE'],290,96,1,[Yl]) if t<T(6,1) else titolo2(c,['3° GRADO PIÙ ALTO'],290,96,1,[Yl])
    if i==7: titolo2(c,['TU LO FARESTI,','IL SALUTO?'],270,112,1,['#ffffff',Yl])
def fanf(f0):
    t=np.arange(int(.22*SR))/SR; return (.10*np.sign(np.sin(2*np.pi*f0*t))*np.exp(-t*9)).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: fanf(float(k[1:])) if k[0]=='f' and k[1:].isdigit() else _v(k)
eff=[(.02,'f392'),(.16,'f523'),(T(0,1),'ding'),(I(1),'whoosh'),(T(1,1),'pop'),(T(1,2),'whoosh'),(I(2),'whoosh'),(T(2,1),'pop'),(T(2,3),'ding')]+[(T(3,q),'f%d'%f) for q,f in enumerate((392,494,587,784))]+[(I(4),'thud'),(T(4,1)+.95,'pop'),(I(5),'ding'),(T(5,1)+.05,'whoosh'),(T(5,1)+.6,'whoosh'),(T(5,2),'thud'),(I(6),'f523'),(I(6)+.15,'f784'),(T(6,1),'pop'),(T(6,1)+.3,'ding'),(I(7),'whoosh'),(T(7,1),'pop')]
if __name__=='__main__':
    X=[]
    for n in range(8): b=I(n+1) if n<7 else FIN; X+=[I(n)*.75+b*.25,I(n)*.2+b*.8]
    X[0]=.02; X+=[T(3,1)+.4,T(3,2)+.4,T(5,1)+.8,T(1,1)+.4]
    cornice('pinguino',draw,vo,eff,'Jane Street',4,X,{'pinguino','generale','edimburgo','norvegia','1972','mascotte','caporale','sergente','colonnello','cavaliere','terzo','grado','resta','2023','saluto','re'},y=1545)
