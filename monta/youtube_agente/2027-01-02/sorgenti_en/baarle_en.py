"""Short in inglese n. 2: la casa di Baarle (b5uLM0pe-bE) rifatta. Scene dell'originale, in più un signore che sposta la porta di peso. Uso: python3 baarle_en.py s|r. VAR=0|1|2 primi fotogrammi."""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','2027-01-05','sorgenti'))
from comune06 import *
VAR=int(os.environ.get('VAR',1))
vo=Parlato(_H+'/voce_baarle',[
 ('a',["In this house,|you sleep|in Belgium…","and eat breakfast|in the Netherlands."]),
 ('a',["Welcome|to Baarle.","One town,|two countries,","and a border|that cuts|right through|people's homes."]),
 ('a',["Inside|the Netherlands,","there are|22 little pieces|of Belgium.","And inside|those pieces…","7 little pieces|of the Netherlands."]),
 ('a',["So which country|is your house in?"]),
 ('a',["Simple.","Look at|the front door.","Whatever country|it's in,","that's yours."]),
 ('a',["Wrong country?","Move the door!","People have|actually done it."]),
 ('a',["But in one house,","the border runs|right down|the middle|of the front door.","So it has|two addresses:","number 2|in Belgium,","number 19|in the Netherlands."]),
 ('a',["Which half|would you|knock on?"])],v=1.1,gap=.16,coda=1.3)
I,T=vo.I,vo.T; FIN=vo.dur
S=[(I(k),vo.F(k),'') for k in range(8)]
BE,NL='#f2b632','#e8632c'
def col(c,h,a=1.): c.set_source_rgba(*(rgb(h) if isinstance(h,str) else h),a)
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
HM=dict(cap='calvo',capk='#8a5a34',baffi='su',vest='camicia',vk='#3f6fb5',v2='#ffffff',pk='#4a403c',w=94,naso='g',scarpe='#3a2418',fase=.6)
def spinge_porta(c,x,t,q):
    mv=0<q<1; P_(c,x-205,1090,.84,HM,t,rot=.2 if mv else 0,umore=2 if mv else 1,b=.3 if mv else 0,gx=.9 if mv else .3,mani=((120,-330),(165,-240)) if mv else ((-130,-190),(190,-440)) if q>=1 else ((60,-300),(150,-260)))
    if mv: [(ell(c,x-280-60*((t*2.4+n/4)%1),1085-40*((t*2.4+n/4)%1),12+22*((t*2.4+n/4)%1),10+18*((t*2.4+n/4)%1)),col(c,'#fff1d4',.8*(1-(t*2.4+n/4)%1)),c.fill()) for n in range(4)]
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
    r=(150,112)[len(BL)] if len(BL)<2 else R.uniform(24,42); x,y=R.uniform(150,930),R.uniform(340,900)
    if len(BL)==0:x,y=360,590
    if len(BL)==1:x,y=800,450
    if all(math.hypot(x-a,y-b)> (r+s)*1.2+8 for a,b,s,_ in BL) and 60+r<x<1020-r and 300+r<y<965-r: BL.append((x,y,r,R.uniform(0,6)))
IN=[(-62,-50,30),(30,-68,26),(66,14,28),(-20,30,34),(-88,42,22),(40,86,24)]
def blob(c,x,y,r,s,p=1.):
    for i in range(0,41):
        a=i/40*2*math.pi; q=r*p*(1+.13*math.sin(3*a+s)+.09*math.sin(5*a+2*s)); (c.move_to if i==0 else c.line_to)(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path()
def mappa(c,t,t0,t1):
    col(c,'#f6a777'); rr(c,20,90,1040,910,60); c.fill()
    d=t1-t0; n=0
    for i,(x,y,r,s) in enumerate(BL):
        p=back((t-T(2,1)-i*.075)/.3)
        if t>T(2,1)+i*.075: n=i+1; blob(c,x,y,r,s,p); col(c,BE); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke()
    m=0; tt=T(2,3)
    inn=[(BL[0][0]+a,BL[0][1]+b,r) for a,b,r in IN]+[(BL[1][0],BL[1][1],34)]
    for i,(x,y,r) in enumerate(inn):
        if t>tt+i*.13: m=i+1; blob(c,x,y,r,i,back((t-tt-i*.13)/.3)); col(c,'#f6a777'); c.fill_preserve(); col(c,INK); c.set_line_width(6); c.stroke()
    txt(c,'diagram, not to scale',1030,985,26,INK,f='Inter',al='r',b=False)
    big=m or n
    if not big: txt(c,'THE NETHERLANDS',540,560,88,'#ffffff',st=INK,sw=24)
    if big:
        cc=NL if m else BE; x=300 if W_==1080 else 300
        txt(c,str(big),190,250,190,'#ffffff',st=INK,sw=26); txt(c,'pieces of '+('the Netherlands' if m else 'Belgium'),330 if big>9 else 290,232,52,'#ffffff',al='l',st=INK,sw=14)
W_=1080
def etich(c,y,p=1.):
    for x,k,s,be in((285,BE,'BELGIUM',1),(795,NL,'NETHERLANDS',0)):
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
            m=T(0,1)-a; A=ease((e-.55)/.5); B=ease((e-m)/.45); O=ease((e-d+.45)/.45); z=lerp(1+.05*e,1.42,A*(1-O)); fx=lerp(540,lerp(400,690,B),A*(1-O)); fy=lerp(600,lerp(560,740,B),A*(1-O))
        else: fy=620
        c.translate(540,560); c.scale(z,z); c.translate(-fx,-fy)
        prato(c); spaccato(c,t); croci(c,540,330,1130,1)
        if i==0 and e<.55: etich(c,1010,1-ease((e-.4)/.15)+.001)
        return
    if i==2: mappa(c,t,a,b); return
    prato(c)
    if i==3: facciata(c,t,540,1,.5+.5*math.sin(e*9),porta=0,q=True); croci(c,540,120,360); croci(c,540,930,1130)
    if i==4:
        p=back((t-T(4,1)-.1)/.4); facciata(c,t,360,1,.5+.5*ease((t-T(4,2))/.4),porta=max(0,p)); croci(c,540,120,1130)
        pole(c,60,930,520,1,ease((t-T(4,2)-.1)/.7)) if t>T(4,1)+.1 else None; 
    if i==5:
        q=ease((t-T(5,1)+.05)/1.1); x=lerp(360,720,q); facciata(c,t,x,1,1-ease((q-.45)/.15)); croci(c,540,120,1130)
        if q>.02 and q<.98:
            for j in range(4): col(c,'#ffffff',.7); c.set_line_width(8); c.move_to(x-110,700+j*55); c.line_to(x-110-70*math.sin(q*math.pi),700+j*55); c.stroke()
        if q<.5: pole(c,60,930,520,1,1-ease(q/.5))
        else: pole(c,916,930,520,0,ease((q-.5)/.5) if q<1 else 1)
        spinge_porta(c,x,t,q)
    if i>=6:
        p=ease(e/.8) if i==6 else 1; m=ease((t-T(6,2))/.5) if i==6 else 1
        c.translate(540,560); z=lerp(1,1.32,p) if i==6 else lerp(1.32,1.18,ease(e/.6)); c.scale(z,z); c.translate(-540,-lerp(560,700,p))
        prato(c); facciata(c,t,540,1,.5); croci(c,540,362,1130)
        for sx,n,be,tq in((-1,'2',1,.62),(1,'19',0,.80)):
            pp_=back((t-T(6,2)+.05-(0 if be else .15))/.35) if i==6 else 1
            if pp_>0:
                c.save(); c.translate(540+sx*195,700); c.scale(pp_,pp_); col(c,'#ffffff'); rr(c,-88,-85,176,170,16); c.fill_preserve(); col(c,INK); c.set_line_width(7); c.stroke(); flag(c,-40,-70,80,46,be); txt(c,n if t>T(6,3 if be else 4)-.05 else '?',0,64,82,INK); c.restore()
        if i==6: P_(c,lerp(-160,262,ease((t-T(6,0))/.7))-460*ease((t-T(6,2)+.5)/.5),1120,.74,HM,t,umore=0,occ='g',gx=.9,gy=-.2,mani=((-120,-190),(60,-470)))
        if i==7:
            for sx in(-1,1):
                o=12*math.sin(t*9); c.save(); c.translate(540+sx*(270+o),860); c.scale(-sx,1); c.move_to(70,0); c.line_to(10,-45); c.line_to(10,-20); c.line_to(-60,-20); c.line_to(-60,20); c.line_to(10,20); c.line_to(10,45); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); col(c,INK); c.set_line_width(7); c.stroke(); c.restore()
def prato(c):
    col(c,'#7cc4ea'); c.rectangle(-2500,-1500,6000,2432); c.fill()
    for x,y,s in((140,60,1),(860,-60,1.3),(420,-260,1.1),(1300,80,1.2),(1650,-40,.9),(-300,0,1)):
        col(c,'#ffffff',.8); 
        for a,b,r in((0,0,46),(52,-18,58),(112,0,44),(56,14,46)): c.arc(x+a*s,y+b*s,r*s,0,7); c.fill()
    col(c,'#86b85c'); c.rectangle(-2500,930,3040,2500); c.fill(); col(c,'#6fa850'); c.rectangle(540,930,3000,2500); c.fill()

def hook1(c,t):
    """primo fotogramma: il signore porta via la porta di casa, fra le due bandiere"""
    prato(c); facciata(c,t,540,1,.5,porta=0); croci(c,540,120,1190); c.rectangle(250,640,150,290); f_(c,'#3a2a34',12,1); c.rectangle(250,640,150,290); st(c,20,'#ffffff'); c.rectangle(238,628,174,302); st(c,7); x=lerp(470,660,ease((t+.35)/1.4))
    pole(c,60,930,520,1); pole(c,916,930,520,0)
    hop=14*abs(math.sin(t*9)); P_(c,x-165,1100-hop,1.0,HM,t,rot=.1,umore=2,b=.35,gx=.8,mani=((150,-420),(190,-170)))
    c.save(); c.translate(x+115,1085-hop); c.rotate(.07+.03*math.sin(t*9)); c.scale(1.25,1.25); rr(c,-66,-300,132,300,6); f_(c,'#2f6f5c',10); [ (rr(c,-44,yy,88,100,8),f_(c,'#255a4a',6)) for yy in(-274,-148)]; ell(c,44,-150,11,11); fs(c,'#f5c935',5); c.restore()
def draw(c,t):
    i=max(k for k,s in enumerate(S) if t>=s[0]-(0 if k else 9)); mp=i==2
    col(c,'#7cc4ea' if not mp else '#24314f'); c.paint(); c.save(); c.translate(0,330)
    h1=t<.95 and VAR==1
    c.save()
    if h1: hook1(c,t)
    elif t<1.1 and VAR==2:
        c.translate(540,560); c.scale(1.35,1.35); c.translate(-360,-560); prato(c); spaccato(c,t); croci(c,540,120,1130)
    else: scena(c,t)
    c.restore(); c.restore()
    if i==0:
        if h1: titolo2(c,['ONE HOUSE,','TWO COUNTRIES'],290,104,1,['#ffffff',Yl])
        else: titolo2(c,['SLEEP IN','BELGIUM'],180,104,1,['#ffffff',Yl]) if t<T(0,1) else titolo2(c,['EAT IN','THE NETHERLANDS'],180,104,pp(t,T(0,1)),['#ffffff',Yl])
    if i==1: tit(c,t,T(1,0),['BAARLE'],[Yl],150)
    if i==3: tit(c,t,I(3),['WHICH COUNTRY?'],['#ffffff'],112)
    if i==4: tit(c,t,T(4,1),['THE DOOR DECIDES'],[Yl],108) if t>T(4,1) else None
    if i==5: tit(c,t,T(5,0),['WRONG COUNTRY?'],['#ffffff'],108) if t<T(5,1)-.05 else tit(c,t,T(5,1)-.05,['MOVE THE DOOR!'],[Yl],116)
    if i==6: tit(c,t,I(6),['ONE HOUSE…'],['#ffffff'],112,225) if t<T(6,2) else tit(c,t,T(6,2),['TWO ADDRESSES'],[Yl],112,225)
    if i==7: tit(c,t,I(7),['LEFT OR RIGHT?'],[Yl],116,215); (titolo2(c,['Follow for more true stories'],322,52,pp(t,I(7)+.9),['#ffffff']))
KS={'belgium','netherlands','22','7','2','19','door','border','two','move','half','country'}
eff=[(0.05,'thud'),(.95,'whoosh'),(I(1),'whoosh'),(I(2),'whoosh')]+[(T(2,1)+n*.075,'pop') for n in range(0,22,2)]+[(T(2,3)+n*.13,'pop') for n in range(7)]+[(I(3),'whoosh'),(T(4,1)+.2,'thud'),(T(5,1),'whoosh'),(T(5,1)+1.,'thud'),(T(6,3),'ding'),(T(6,4),'ding'),(I(7),'pop')]
if __name__=='__main__':
    cornice('baarle_en',draw,vo,eff,'Candy Apple Town',4,[.02,.6,1.2,T(0,1)+.6,I(1)+.4,I(1)+2.5,T(2,1)+1.4,T(2,3)+1.3,I(3)+.8,T(4,1)+.5,T(4,3)+.4,T(5,0)+.6,T(5,1)+.45,T(5,2)+.6,T(6,1)+.8,T(6,3)+.5,T(6,4)+.7,FIN-.2],KS)
