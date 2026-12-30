"""«Chi è il ladro?» n. 7: quattro gondole, una quasi affonda. Uso: python3 gondole.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune02 import *
vo=Parlato(_H+'/voce_gondole',[
 ('a',["Una statua rubata|è nascosta in una|di queste gondole.","In quale?"]),
 ('a',["È di bronzo,","e pesa tantissimo."]),
 ('a',["Guarda bene.","Hai sei secondi."]),
 ('muto',6.2),
 ('b',["È la numero tre!"]),
 ('b',["Guarda l'acqua:","le altre stanno|belle alte,","questa quasi affonda."]),
 ('b',["Via il telo…","ed eccola!"]),
 ('b',["E il ladro:","«È mia nonna.","Soffre|il mal di mare».",]),
 ('b',["Domani un altro furto:","tre sospettati|con le mani sporche,","e un solo colpevole."])],v=1.17,gap=.14,coda=.25)
I,T=vo.I,vo.T; FIN=vo.dur; LAD=2; POS=[(275,985),(790,985),(275,1370),(790,1370)]; TL=T(6,0)+.25
TEL=['#c8553d','#3f8f6b','#4a6fb5','#d99a2e']
GO=[dict(cap='corti',capk='#3a2620',vest='righe',vk='#ffffff',v2='#d8323c',maniche='#ffffff',cappello='paglia',ck='#f0d48a',cf='#d8323c',naso='g',w=92,pk='#23324f',baffi='folti',fase=.1),
    dict(cap='riga',capk='#d2a24a',vest='righe',vk='#ffffff',v2='#2f6fc0',maniche='#ffffff',cappello='paglia',ck='#f0d48a',cf='#2f6fc0',naso='a',w=82,pk='#23324f',fase=1.1),
    dict(cap='ricci',capk='#7a3f22',vest='righe',vk='#ffffff',v2='#2f9e6f',maniche='#ffffff',cappello='paglia',ck='#f0d48a',cf='#2f9e6f',naso='l',w=86,pk='#23324f',fase=2.),
    dict(cap='chignon',capk='#2b2030',vest='righe',vk='#ffffff',v2='#8a5bd1',maniche='#ffffff',cappello='paglia',ck='#f0d48a',cf='#8a5bd1',naso='p',w=80,pk='#23324f',ciglia=1,fase=2.7)]
def palazzo(c,x,w,h,k,y=800):
    c.rectangle(x,y-h,w,h+20); fs(c,k,8); c.rectangle(x-6,y-h-16,w+12,24); fs(c,'#f6e6cf',7); n=max(2,int(w/84))
    for r in range(int(h/150)):
        for j in range(n):
            X=x+(j+.5)*w/n; Y=y-h+110+r*150; c.new_path(); c.move_to(X-22,Y+30); c.line_to(X-22,Y-20); c.curve_to(X-22,Y-46,X,Y-50,X,Y-66); c.curve_to(X,Y-50,X+22,Y-46,X+22,Y-20); c.line_to(X+22,Y+30); c.close_path(); fs(c,'#4a5f8f' if (r+j)%3 else '#ffd97a',6); c.move_to(X-30,Y+34); c.line_to(X+30,Y+34); st(c,9,'#f6e6cf')
def venezia(c,t):
    grad(c,0,810,('#3f5fa8','#e58a7a','#ffcf8f')); ell(c,540,640,92,92); col(c,'#fff0c4'); c.fill()
    # campanile e cupola
    c.rectangle(700,400,74,400); fs(c,'#b5533f',8); c.rectangle(692,380,90,60); fs(c,'#f6e6cf',7); c.move_to(692,380); c.line_to(737,262); c.line_to(782,380); c.close_path(); fs(c,'#5f9e86',8)
    c.rectangle(300,640,170,170); fs(c,'#e9dcc9',7); c.new_path(); c.arc(385,640,85,PI,0); c.close_path(); fs(c,'#8fb0b8',8); c.rectangle(375,520,20,40); fs(c,'#e9dcc9',6)
    palazzo(c,-60,300,440,'#d2694f'); palazzo(c,850,300,470,'#c98a4a')
    # ponte
    poly(c,[(190,812),(250,760,360,706,540,700),(720,706,830,760,890,812),(780,812),(700,752,380,752,300,812)]); fs(c,'#e9dcc9',9)
    c.move_to(200,786); c.curve_to(280,720,400,676,540,672); c.curve_to(680,676,800,720,880,786); st(c,16); c.move_to(200,786); c.curve_to(280,720,400,676,540,672); c.curve_to(680,676,800,720,880,786); st(c,7,'#f6e6cf')
    for a in range(9): u=(a+.5)/9; x=lerp(215,865,u); y=690+110*(2*u-1)**2; c.move_to(x,y-8); c.line_to(x,y+34); st(c,6)
    acqua(c,t,800,1920)
def acqua(c,t,y0,y1):
    g=C.LinearGradient(0,800,0,1920); [g.add_color_stop_rgb(a,*rgb(k)) for a,k in((0,'#5fb0b8'),(.4,'#2f8f9e'),(1,'#1f5f78'))]; c.rectangle(-300,y0,1700,y1-y0); c.set_source(g); c.fill()
    if y1-y0>300: c.move_to(-20,802); c.line_to(1100,802); st(c,8); [ (ell(c,540+20*math.sin(t*2+j),840+j*46,90-j*14,7),col(c,'#fff0c4',.55),c.fill()) for j in range(4)]
    onde(c,t,y0+20,y1,'#ffffff',.25,86)
def monte(c,k,x=0):
    poly(c,[(x-128,0),(x-124,-60,x-96,-96,x-60,-108),(x-30,-150,x+40,-150,x+64,-112),(x+104,-96,x+124,-50,x+128,0)]); forma(c,k,9,24)
    for a,b in((-70,-96),(-6,-128),(60,-104)): c.move_to(x+a,b+8); c.curve_to(x+a-8,-60,x+a+12,-40,x+a+4,-8); st(c,5,scuro(k,.3))
    c.move_to(x-120,-34); c.curve_to(x-40,-18,x+40,-18,x+120,-34); st(c,13); c.move_to(x-120,-34); c.curve_to(x-40,-18,x+40,-18,x+120,-34); st(c,6,'#f6e6cf')
def statua(c,x,y,s,t,verde=0,occ='n',nome=0):
    """busto della nonna: bronzo dorato con patina, occhi senza pupille, piedistallo"""
    b=mixhex('#cf9638','#8fc06a',verde); sc_=mixhex(b,'#4a2f10',.45); lu='#ffe9a6'
    c.save(); c.translate(x,y); c.scale(s,s); rr(c,-104,-64,208,64,8); fs(c,'#cfd3dc',9); rr(c,-62,-52,124,34,5); fs(c,'#8a6a2a',5); (txt(c,'NONNA',0,-25,26,'#ffe9a6') if nome else None)
    poly(c,[(-88,-64),(-112,-130,-92,-172,-40,-182),(40,-182),(92,-172,112,-130,88,-64)]); forma(c,b,9,30,.24); [ (c.move_to(q*20,-180),c.curve_to(q*30,-130,q*14,-100,q*8,-68),st(c,6,sc_)) for q in(-1,1)]
    c.save(); c.translate(0,-262); ell(c,0,-112,40,36); forma(c,b,9,14,.24); ell(c,0,-4,88,98); forma(c,b,10,30,.24)
    poly(c,[(-90,-4),(-104,-118,104,-118,90,-4),(70,-62,30,-78,0,-78),(-30,-78,-70,-62,-90,-4)]); forma(c,b,8,16,.24); [ (c.move_to(q*18,-84),c.curve_to(q*40,-84,q*66,-66,q*78,-34),st(c,5,sc_)) for q in(-1,1)]
    for q in(-1,1):
        ell(c,q*36,-6,23,20); fs(c,mixhex(b,'#ffffff',.25),6,sc_)
        if verde>.3: c.move_to(q*36-20,-8); c.line_to(q*36+20,-2); st(c,7,sc_)
        ell(c,q*36,-6,33,30); st(c,7); c.move_to(q*18,-46); c.line_to(q*56,-46-(0 if verde<.3 else -8)); st(c,9,sc_)
    c.move_to(-4,-6); c.line_to(4,-6); st(c,7); c.move_to(4,2); c.curve_to(20,24,14,34,-8,32); st(c,7,sc_)
    if verde>.3: [ (ell(c,q*56,40,22,18),col(c,'#6f9e3f'),c.fill()) for q in(-1,1)]; c.arc(0,82,24,PI+.4,2*PI-.4); st(c,8,sc_)
    else: c.move_to(-22,58); c.line_to(22,56); st(c,8,sc_)
    c.move_to(-62,-52+20); c.curve_to(-74,0,-70,30,-58,50); st(c,10,lu); c.restore()
    c.move_to(-84,-120); c.curve_to(-88,-146,-76,-160,-54,-166); st(c,10,lu)
    for X,Y,r in((60,-98,13),(74,-120,8),(-20,-90,9)): ell(c,X,Y,r,r*.8); col(c,'#6fb09a',.8); c.fill()
    c.restore()
def gondola(c,k,t,on=0,tel=1,b=0,occ='n',gx=0,umore=0,num=1,mani=None,verde=0):
    x,y=POS[k]; low=k==LAD; bob=5*math.sin(t*1.8+k*1.7); im=42 if low else 0; rol=.012*math.sin(t*1.5+k)
    c.save(); c.translate(x,y+bob+im); c.rotate(rol)
    # gondoliere a poppa (sinistra)
    c.move_to(-120,-250); c.line_to(-236,30); st(c,17); c.move_to(-120,-250); c.line_to(-236,30); st(c,8,'#c98a4a')
    c.save(); c.translate(-150,-46); c.scale(.50,.50); pers(c,GO[k],t,mani=mani or ((-60,-300),(70,-330)),gx=gx,b=b,occ=occ,umore=umore); c.restore()
    if tel: c.save(); c.translate(50,-44); c.scale(1.1,1.4); monte(c,TEL[k]); c.restore()
    elif low: statua(c,50,-44,.52,t,verde,nome=t>T(7,1))
    # scafo
    poly(c,[(-250,-96),(-236,-60,-216,-50,-180,-48),(170,-48),(204,-52,214,-90,216,-150),(232,-150),(240,-70,226,-6,176,28),(90,44,-110,44,-170,24),(-216,6,-244,-40,-250,-96)]); fs(c,'#23263a',9)
    c.move_to(-206,-34); c.line_to(176,-34); st(c,8,'#f2c75a'); 
    for j in range(5): c.move_to(218,-140+j*16); c.line_to(244,-140+j*16); st(c,8,'#dfe6ee')
    c.restore()
    # acqua davanti: copre lo scafo sotto la linea di galleggiamento
    c.save(); c.rectangle(x-262,y+6,524,130); c.clip(); g=C.LinearGradient(0,800,0,1920); [g.add_color_stop_rgb(a,*rgb(q)) for a,q in((0,'#5fb0b8'),(.4,'#2f8f9e'),(1,'#1f5f78'))]; c.rectangle(x-262,y+6,524,130); c.set_source(g); c.fill(); onde(c,t,y-6,y+130,'#ffffff',.25,60); c.restore()
    c.move_to(x-246,y+6); 
    for j in range(6): c.curve_to(x-246+j*82+20,y-3+4*math.sin(t*3+j),x-246+j*82+60,y+15+4*math.sin(t*3+j),x-246+(j+1)*82,y+6)
    st(c,8,'#dff6f5')
    if num: (None if low and not tel else numero(c,x+54,y-112+bob+im,k+1,on,42))
ORD=(0,1,2,3)
SO=[dict(cap='chignon',capk='#7a4a2a',vest='abito',vk='#5b8a9a',v2='#fff6df',gonna=1,ciglia=1,naso='p',w=80,fase=.3),dict(cap='corti',capk='#3a2a22',vest='maglia',vk='#e98a2c',v2='#fff6df',naso='g',w=100,fase=1.2),dict(cap='calvo',capk='#6b5a4a',vest='camicia',vk='#5b8a4a',v2='#fff6df',baffi='folti',naso='l',w=94,fase=2.2)]
def draw(c,t):
    i=max(j for j in range(9) if t>=I(j)-(.05 if j else 1)); e=t-I(i); z=0
    if i in(4,5): z=ease((t-I(5)-T(5,2)+I(5))/.6) if 0 else ease((t-T(5,2))/.5)*1.
    if i in(6,7): z=1
    k_=1+.02*min(t,9)/9+1.25*z; fx,fy=lerp(540,275,z),lerp(1000,1290,z)
    if VAR==2 and i==0: k_*=1+.28*(1-ease((t-T(0,1)+.5)/.5)); fy=lerp(1090,1000,ease((t-T(0,1)+.5)/.5))
    c.save(); c.translate(530,lerp(1000,930,z)); c.scale(k_,k_); c.translate(-fx,-fy); venezia(c,t); via=t>TL
    ord_={0:(0,1,2,3),1:(0,1,2,3),2:(0,1,2,3)}[VAR]
    for k in ord_:
        kw={}
        if k==LAD:
            if i>=4: kw=dict(occ='g',umore=-1,gx=.8)
            if i==7: kw=dict(occ='n',umore=1,gx=.6*math.sin(t*2),b=parla(t,vo,7,(T(7,1),vo.F(7))),mani=((-60,-300),(150,-260)))
        elif i>=5: kw=dict(gx=-1 if POS[k][0]>500 else 0,occ='g' if via else 'n')
        else: kw=dict(gx=.8*math.sin(t*1.4+k*1.6))
        if i<4 and k==LAD: kw=dict(gx=.8*math.sin(t*1.4+k*1.6))
        if z>0 and k!=LAD:
            if z>=1 or i==8: continue
            c.push_group(); gondola(c,k,t,0,**kw); c.pop_group_to_source(); c.paint_with_alpha(1-z); continue
        gondola(c,k,t,k==LAD and i>=4,tel=not(k==LAD and via),verde=ease((t-T(7,2)+.2)/.7) if k==LAD and i>=7 else 0,**kw)
    if via and t-TL<.9:
        u=(t-TL)/.9; c.save(); c.translate(POS[2][0]+50+u*300,POS[2][1]-40-520*u+260*u*u); c.rotate(u*2.2); c.scale(1.1,1.4-u*.3); monte(c,TEL[2]); c.restore()
    if i==5 and t>T(5,0):
        p=ease((t-T(5,0))/.4); al=1
        for k in range(4):
            if k==LAD and t<T(5,2): continue
            if k!=LAD and t>=T(5,2): continue
            x,y=POS[k]; w,h=(24,13) if k!=LAD else (26,14)
            for q,kk in((w,INK),(h,Ve if k!=LAD else Ro)): c.move_to(x-240,y+6); c.line_to(x-240+480*p,y+6); st(c,q,kk)
    if i==4:
        r=170+14*math.sin(t*7); [ (ell(c,POS[2][0]+20,POS[2][1]-40,(r+70)*pp(t,I(4)+.15),r*.75*pp(t,I(4)+.15)),st(c,w,h)) for w,h in((28,INK),(14,Ro))]
    if via and t<T(7,1): brilla(c,POS[2][0]+50,POS[2][1]-90,130,t,7)
    c.restore()
    if VAR==1 and i==0 and t<T(0,1): p=1-ease((t-T(0,1)+.3)/.3); c.save(); c.translate(530,850); c.scale(max(.01,p),max(.01,p)); statua(c,0,0,.98,t); txt(c,'?',170,-120,190,Yl,st=INK,sw=34); c.restore()
    if i<4: serie_tag(c,'CHI È IL LADRO? N. 7')
    if i==0: titolo2(c,[['STATUA RUBATA:','DOV\'È?'],['DOVE L\'HANNO','NASCOSTA?'],['QUALE GONDOLA','MENTE?']][VAR],322,104,1,['#ffffff',Yl]) if t<T(0,1) else titolo2(c,['QUALE?'],322,150,back((t-T(0,1))/.2),[Yl])
    if i==1: titolo2(c,['È DI BRONZO'] if t<T(1,1) else ['PESA TANTISSIMO'],322,112,1,[Yl])
    if i==2: titolo2(c,['GUARDA BENE'],322,112,1,[Yl])
    if i==3:
        conto(c,e,330)
    if i==4: titolo2(c,['È LA NUMERO 3!'],300,110,1,[Yl])
    if i==5: titolo2(c,["GUARDA L'ACQUA"] if t<T(5,2) else ['QUASI AFFONDA!'],300,108,1,[Yl])
    if i==6: titolo2(c,['ECCOLA!'],300,140,back((t-T(6,1))/.2),[Yl]) if t>T(6,1) else None
    if i==7: titolo2(c,['«È MIA NONNA»'],300,108,back((t-T(7,1))/.2),['#ffffff']) if T(7,1)<t<T(7,2) else titolo2(c,['MAL DI MARE'],300,112,back((t-T(7,2))/.2),['#b9e07a']) if t>=T(7,2) else None
    if i==8:
        def d(c):
            grad(c,560,1300,('#5a2f4a','#a84a5c'))
            for q,x in enumerate((290,530,770)):
                Z.ombra_t(c,x,1290,60); c.save(); c.translate(x,1330); c.scale(.98,.98); pers(c,SO[q],t,mani=((-104,-190),(66,-300)),ditini=True,gx=.6*math.sin(t*2+q),occ='g'); [ (ell(c,66+a,-300+b,r,r*.8),col(c,'#ffffff',.92),c.fill()) for a,b,r in((-4,-2,19),(14,10,11),(-18,14,10),(-26,-24,9),(-6,-36,9),(16,-36,9),(34,-22,9),(-60,20,7),(-44,52,6),(20,48,7))]; c.restore()
            txt(c,'?',530,770,170,Yl,st=INK,sw=30)
        invito(c,t,e,['DOMANI','3 SOSPETTATI'],['#ffffff',Yl],d)
def acq():
    n=int(.8*SR); r=np.random.default_rng(5); x=np.cumsum(r.normal(size=n)); x-=np.convolve(x,np.ones(90)/90,'same'); x/=np.abs(x).max(); return (.11*x*np.sin(np.linspace(0,np.pi,n))**2).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: acq() if k=='acq' else _v(k)
eff=[(.4,'acq'),(2.4,'acq'),(T(0,1),'pop'),(T(1,1),'thud'),(I(2),'pop')]+[(I(3)+k,'tick') for k in range(6)]+[(I(3)+1.2,'acq'),(I(3)+4,'acq'),(I(4),'ding'),(T(5,0),'whoosh'),(T(5,2),'thud'),(TL,'whoosh'),(T(6,1),'ding'),(T(7,1),'pop'),(T(7,2),'acq'),(I(8),'whoosh')]
if __name__=='__main__':
    cornice('gondole',draw,vo,eff,'Bossa Sonsa',22,[.02,T(0,1)+.3,T(1,0)+.4,T(1,1)+.4,I(3)+.9,I(3)+4.6,I(4)+.5,T(5,1)+.6,T(5,2)+.9,TL+.4,T(6,1)+.5,T(7,1)+.5,T(7,2)+1.,I(8)+.9,FIN-.3],{'statua','quale','bronzo','tantissimo','sei','tre','acqua','affonda','telo','nonna','mare','domani','colpevole'})
