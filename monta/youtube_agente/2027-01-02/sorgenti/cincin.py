"""«Perché lo fai?» n. 1: cin cin. Uso: python3 cincin.py s|r"""
import sys,os; _H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,_H)
from comune02 import *
vo=Parlato(_H+'/voce_cincin',[
 ('a',["Perché, quando brindi,","dici cin cin?"]),
 ('a',["Per il rumore|dei bicchieri?","A quanto pare no:","stai parlando cinese!"]),
 ('a',["Sembra che venga|da un'espressione","che suona|quasi uguale,","e vuol dire:","prego, prego."]),
 ('a',["A Canton i marinai|si salutavano così."]),
 ('b',["Poi è arrivata|nei porti europei,","dove la ripetevano|per scherzo."]),
 ('b',["E siccome sembra|proprio il suono|dei bicchieri…","è rimasta."]),
 ('b',["E la storia|del veleno?","Quella dei bicchieri|sbattuti forte,","così il vino|si mescolava?"]),
 ('b',["Bella.","Ma non c'è|nessuna prova."]),
 ('b',["Quindi,|al prossimo brindisi,","sai che cosa|stai dicendo:","prego, prego!"]),
 ('b',["E tu come brindi?","Cin cin…","o salute?"])],v=1.2,gap=.15,coda=1.1)
I,T=vo.I,vo.T; FIN=vo.dur; CJK='Noto Sans CJK SC'
LEI=dict(cap='caschetto',capk='#7a3322',vest='abito',vk='#d8323c',v2='#ffd97a',gonna=1,ciglia=1,naso='p',w=82,orecchini='#ffd23c',collana='#ffffff',fase=.4)
LUI=dict(cap='ciuffo',capk='#2f2430',vest='giacca',vk='#2f4f8f',v2='#ffffff',papillon='#d8323c',naso='g',w=98,fase=1.5)
NON=dict(cap='chignon',capk='#e6e3ee',vest='abito',vk='#7a5bb0',v2='#ffffff',gonna=1,occhiali='stanghe',naso='g',w=92,collana='#fff0c4',fase=2.2)
CIN=[dict(cap='corti',capk='#231c26',vest='camicia',vk='#2f6f9e',v2='#ffffff',naso='a',w=90,pk='#3a4766',fase=.2),dict(cap='riga',capk='#231c26',vest='camicia',vk='#c8652f',v2='#ffffff',naso='g',baffi='fini',w=96,pk='#3a4766',fase=1.3)]
MAR=[dict(cap='corti',capk='#c98a3a',vest='righe',vk='#ffffff',v2='#2f4f8f',maniche='#ffffff',barba='piena',barbak='#c98a3a',naso='g',cappello='coppola',ck='#23324f',w=104,fase=.6),dict(cap='ricci',capk='#5a3022',vest='righe',vk='#ffffff',v2='#c8323c',maniche='#ffffff',naso='l',cappello='fascia',ck='#c8323c',w=88,fase=1.9)]
RE=[dict(cap='lunghi',capk='#8a5a34',vest='toga',vk='#8a2f4a',v2='#ffd97a',barba='pizzo',naso='l',w=94,fase=.2),dict(cap='caschetto',capk='#2b2430',vest='toga',vk='#3f6f4a',v2='#ffd97a',naso='g',baffi='fini',w=98,fase=1.7)]
def calice(c,x,y,s,rot=0,t=0,liv=.62,faccia=0,gx=0,b=0,k='#ffe27a'):
    """flute: (x,y) = centro della coppa"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.move_to(0,150); c.line_to(0,300); st(c,26); c.move_to(0,150); c.line_to(0,300); st(c,11,'#eef7ff'); ell(c,0,306,84,16); fs(c,'#eef7ff',9)
    def cop(): c.new_path(); c.move_to(-86,-180); c.curve_to(-92,20,-70,130,0,156); c.curve_to(70,130,92,20,86,-180); c.close_path()
    cop(); col(c,'#ffffff',.35); c.fill(); c.save(); cop(); c.clip(); c.rotate(-rot); c.rectangle(-300,-180+336*(1-liv),600,600); g=C.LinearGradient(0,-100,0,160); g.add_color_stop_rgb(0,*rgb('#fff0a8')); g.add_color_stop_rgb(1,*rgb(k)); c.set_source(g); c.fill()
    for j in range(9): u=(t*.7+j*.113)%1; ell(c,-46+j*12+6*math.sin(t*4+j),140-u*230,6,6); col(c,'#ffffff',.9); c.fill()
    c.restore(); cop(); st(c,11); c.move_to(-60,-140); c.line_to(-56,-10); st(c,10,'#ffffff')
    if faccia:
        for q in(-1,1): ell(c,q*32,0,22,24); fs(c,'#ffffff',7); ell(c,q*32+gx*8,2,10,11); col(c,INK); c.fill()
        ell(c,0,56,16+6*b,6+18*b) if b>.05 else c.arc(0,36,24,.4,PI-.4)
        fs(c,'#7a1f2b',6) if b>.05 else st(c,7)
    c.restore()
def scintille(c,x,y,u,n=12,r=330):
    if 0<u<1:
        for j in range(n): a=j*2*PI/n+.2; q=r*out(u); c.move_to(x+math.cos(a)*q*.55,y+math.sin(a)*q*.55); c.line_to(x+math.cos(a)*q,y+math.sin(a)*q); st(c,26*(1-u)+6); c.move_to(x+math.cos(a)*q*.55,y+math.sin(a)*q*.55); c.line_to(x+math.cos(a)*q,y+math.sin(a)*q); st(c,13*(1-u)+2,Yl)
def coppa(c,x,y,s,rot=0,t=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.move_to(0,110); c.line_to(0,290); st(c,44); c.move_to(0,110); c.line_to(0,290); st(c,26,'#d9a441'); ell(c,0,300,92,20); fs(c,'#d9a441',10)
    poly(c,[(-120,-110),(-122,60,-60,130,0,130),(60,130,122,60,120,-110)]); forma(c,'#e8b84c',11,26); ell(c,0,-110,120,26); fs(c,'#a8243c',10); [ (ell(c,q,10,15,18),fs(c,'#c8324a' if q else '#3f8f6b',7)) for q in(-62,0,62)]; c.restore()
def brindano(c,t,P,Q,y,s,per=1.5,k='#ffe27a',dx=250,liv=.6,**kw):
    """due persone, i calici si toccano ogni `per` secondi"""
    u=(t%per)/per; d=70*abs(math.cos(PI*u))**.7 if per else 0; toc=u if per else 1
    for p,x,q in((P,540-dx,1),(Q,540+dx,-1)):
        hx=(540-q*(46+d)-x)/s; m=(hx,-330); P_(c,x,y,s,p,t,mani=((-120,-170),m) if q>0 else (m,(120,-170)),gx=q,**kw)
    for q in(1,-1): (coppa if P in RE else calice)(c,540-q*((62 if P in RE else 40)+d),y-330*s-105*s,.46*s,q*.14,t)
    if .5<u<.85 and P not in RE: scintille(c,540,y-330*s-150*s,(u-.5)/.35,10,190)
def festa(c,t,k=('#2a1f5a','#5a2f7a','#a8446a')):
    grad(c,0,1920,k); r=random.Random(8)
    for j in range(16): x,y=r.uniform(0,1080),r.uniform(420,1200); q=30+20*math.sin(t*1.5+j); ell(c,x,y,q,q); col(c,Yl,.13); c.fill()
    for l in range(3):
        for j in range(9):
            x=j*135; y=60+l*0+70*math.sin(PI*((j%4)/4+.12)); 
            if l==0: ell(c,x,y+140*0+470,13,17); fs(c,('#ffd23c','#ff7a5f','#7ee0d0')[j%3],5)
    coriandoli_(c,t)
def coriandoli_(c,t,n=34):
    for j in range(n): x=(j*211)%1080+20*math.sin(t*3+j); y=(j*167+t*(150+j%5*30))%1960; c.save(); c.translate(x,y); c.rotate(t*4+j); c.rectangle(-9,-5,18,10); col(c,('#ffd23c','#ff6a5a','#ffffff','#6fc0e8')[j%4]); c.fill(); c.restore()
def giunca(c,x,y,s,t,k='#c8452e'):
    c.save(); c.translate(x,y+6*math.sin(t*1.6)); c.scale(s,s); c.rotate(.02*math.sin(t*1.3))
    for X,h in((-120,360),(70,460)):
        c.move_to(X,-40); c.line_to(X,-h-40); st(c,18); poly(c,[(X-16,-h),(X+150,-h+50),(X+170,-110),(X-26,-90)]); forma(c,k,9,20)
        for q in range(1,5): c.move_to(X-18,-h+q*(h-90)/5); c.line_to(X+158,-h+46+q*(h-150)/5); st(c,8,'#7a2418')
    poly(c,[(-300,-110),(-250,-20,-200,40,-120,50),(150,50),(240,40,290,-40,310,-140),(200,-60),(-200,-50)]); forma(c,'#8a5a34',10,24); c.restore()
def porto(c,t,cina):
    if cina: grad(c,0,980,('#f6b45a','#ffd99a','#fff0cf')); ell(c,560,640,70,70); col(c,'#fff3cf'); c.fill()
    else: grad(c,0,980,('#7fb6d8','#cfe6ee','#f6efd8'))
    if cina:
        for a,h in((-80,190),(180,300),(480,220),(760,330)): poly(c,[(a-40,960),(a+60,960-h,a+180,960-h,a+320,960)]); fs(c,'#7fa88a',7)
        for a in(60,): 
            for l in range(4): w=190-l*34; y=930-l*92; c.rectangle(a+100-w/2+20,y-60,w-40,60); fs(c,'#f0dcb8',6); poly(c,[(a+100-w/2-26,y-58),(a+100-w/2+20,y-92),(a+100+w/2-20,y-92),(a+100+w/2+26,y-58)]); fs(c,'#b5432f',7)
    else:
        for x,w,h,k in((-40,220,330,'#c8653f'),(180,170,400,'#e0b05a'),(350,190,300,'#8fa8b8'),(720,180,380,'#d98a6a'),(900,220,310,'#b8c08a')):
            c.rectangle(x,960-h,w,h); fs(c,k,8); poly(c,[(x-10,960-h),(x+w/2,860-h),(x+w+10,960-h)]); fs(c,'#6b3a34',8)
            for r in range(2):
                for j in(0,1): rr(c,x+w*(.2+.38*j),990-h+r*110,w*.22,62,5); fs(c,'#fff0c4',6)
    c.rectangle(-20,950,1120,260); f_(c,'#3f97a8' if not cina else '#4fa39a',8); onde(c,t,960,1200,'#ffffff',.35,60)
    giunca(c,800,1090,.72,t) if cina else None
    if not cina:
        c.save(); c.translate(560,1090+5*math.sin(t*1.7)); c.scale(.72,.72)
        for X,h in((-140,420),(60,500)): c.move_to(X,-40); c.line_to(X,-h-40); st(c,18); [ (poly(c,[(X-110+q*14,-h+q*140),(X+110-q*14,-h+q*140),(X+130-q*10,-h+116+q*140),(X-130+q*10,-h+116+q*140)]),forma(c,'#fff6e4',9,20)) for q in(0,1)]
        poly(c,[(-280,-110),(-240,30,-180,50,-120,50),(170,50),(240,40,270,-40,290,-130),(180,-60),(-200,-60)]); forma(c,'#5a3a2a',10,24); c.restore()
    c.rectangle(-20,1190,1120,760); f_(c,'#c9a273' if cina else '#b8a58f',9)
    for j in range(8): c.move_to(-60+j*170,1194); c.line_to(-220+j*216,1920); st(c,5,'#a07c52' if cina else '#93826e')
def bolla(c,T_,x,y,px,py,t,t0,t1=1e9,s=76,f=None,k='#fff6df'):
    if not t0<=t<t1: return
    ff=f or 'Inter ExtraBold'; p=back((t-t0)/.22); c.save(); c.translate(px,py); c.scale(p,p); c.translate(-px,-py); font(c,ff,s); w=wid(c,T_)+70; h=s*1.75
    c.move_to(px-26+(x-px)*.35,y+h/2-14); c.line_to(px,py); c.line_to(px+30+(x-px)*.35,y+h/2-14); c.close_path(); fs(c,k,9); rr(c,x-w/2,y-h/2,w,h,40); fs(c,k,9); c.move_to(px-20+(x-px)*.35,y+h/2-10); c.line_to(px+22+(x-px)*.35,y+h/2-10); st(c,16,k)
    txt(c,T_,x,y+s*.36,s,INK,f=ff); c.restore()
def taverna(c,t):
    grad(c,0,1920,('#4a2f2a','#6b4434','#3a231c')); r=random.Random(2)
    for l in range(12):
        for j in range(8): x=j*150-(75 if l%2 else 0); rr(c,x,420+l*70,144,64,10); col(c,'#7a5240' if (l+j)%3 else '#6a4536'); c.fill()
    for x in(90,960): alone_(c,x,720,300); rr(c,x-14,720,28,120,6); fs(c,'#5a3a22',8); u=math.sin(t*11+x)*6; poly(c,[(x-32,722),(x-36,670,x+u-10,650,x+u,610),(x+12,650,x+36,670,x+32,722)]); fs(c,'#ffb23c',7)
def alone_(c,x,y,r): Z.alone(c,x,y,r,'#ffc86a',.5)
def draw(c,t):
    i=max(j for j in range(10) if t>=I(j)-(.05 if j else 1)); e=t-I(i); c.save(); entra(c,e+(0 if i else .4))
    if i==0:
        festa(c,t); u=(t+.62)%1.5; d=120*abs(math.cos(PI*u/1.5)); per=1.5; w=(t+.75)%1.5
        d=130*(abs(w-.75)/.75)**1.2 if t>.02 else 0; d=130*min(1,abs(((t+.75)%1.5)-.75)/.55)
        if VAR in(0,1):
            for q in(1,-1): calice(c,540-q*(120+d),900,1.5,q*(.20+.0008*d),t,.62,faccia=1,gx=q,b=.7 if d<60 else 0)
            f=t%1.5; scintille(c,540,560,(f+.12)/.62,12,330)
        else: brindano(c,t+.8,LEI,LUI,1440,1.45,1.5)
    elif i==1:
        festa(c,t); n=T(1,1); z=T(1,2)
        P_(c,540,1440,1.3,LUI,t,mani=((-150,-170),(150,-440)),occ='n' if t<n else 'g',umore=1 if t<n else 0,gx=.4,b=.0 if t<n else parla(t,vo,1,(z,vo.F(1)))); calice(c,540+150*1.3,1440-440*1.3-126,.6,.1,t)
        bolla(c,'CIN CIN!',400,530,480,655,t,I(1)+.1,z,92) ; bolla(c,'請請!',400,530,480,655,t,z,1e9,104,CJK)
    elif i==2:
        grad(c,0,1920,('#d8553d','#e98a4a','#f6c06a')); raggi_(c,t); v=T(2,2)
        # due calici davanti a una porta: «prego!» «prego!»
        rr(c,360,560,360,860,14); fs(c,'#7a4a2a',14); rr(c,396,600,288,820,8); fs(c,'#ffe6a8',9); ell(c,660,1020,15,15); fs(c,'#ffd23c',6)
        op=ease((t-v+.1)/.4); 
        if op>0: g=C.LinearGradient(0,600,0,1420); g.add_color_stop_rgb(0,*rgb('#fff6c8')); g.add_color_stop_rgb(1,*rgb('#ffc24a')); c.rectangle(396,600,288,820); c.set_source(g); c.fill_preserve(); st(c,9); poly(c,[(396,600),(396-150*op+0,560),(396-150*op,1440),(396,1420)]) if 0 else poly(c,[(396,600),(lerp(684,470,op),lerp(600,640,op)),(lerp(684,470,op),lerp(1420,1455,op)),(396,1420)]); fs(c,'#e0b05a',9); ell(c,lerp(660,452,op),1030,12,15); fs(c,'#ffd23c',6)
        c.rectangle(-20,1410,1120,540); f_(c,'#a8452e',9)
        o=8*math.sin(t*5)
        for q in(1,-1): calice(c,540-q*330+q*(18*max(0,math.sin(t*3+q)) if t>v else 0),1170+0*o,.86,q*(.05+.10*max(0,math.sin(t*3+(0 if q>0 else PI))) if t>v else .02*math.sin(t*3)),t,.6,1,q,.6 if t>v and (math.sin(t*3+(0 if q>0 else PI))>0) else 0)
        if t>v: bolla(c,'PREGO!',290,800,230,1000,t,T(2,3)-.1,1e9,74); bolla(c,'PREGO!',790,690,850,1000,t,T(2,3)+.42,1e9,74)
    elif i==3:
        porto(c,t,1)
        for q,x in enumerate((270,810)): s=1 if q==0 else -1; P_(c,x,1440,1.2,CIN[q],t,rot=s*.05*max(0,math.sin(t*4)),mani=((-150,-190),(215,-545+14*math.sin(t*9))) if q==0 else ((-215,-545+14*math.sin(t*9+1)),(150,-190)),ditini=True,umore=1,gx=s)
        bolla(c,'請請!',290,560,280,690,t,I(3)+.25,1e9,96,CJK); bolla(c,'請請!',790,510,800,690,t,I(3)+.75,1e9,96,CJK)
    elif i==4:
        porto(c,t,0); g=T(4,1)
        for q,x in enumerate((290,800)): s=1 if q==0 else -1; y=1440-(18*abs(math.sin(t*8+q)) if t>g else 0); P_(c,x,y,1.2,MAR[q],t,mani=((-150,-190),(125,-430)) if q==0 else ((-125,-430),(150,-190)),umore=1,b=.8*abs(math.sin(t*9+q)) if t>g else 0,occ='n',gx=s); 
        bolla(c,'CIN CIN!',285,560,290,680,t,g,1e9,78); bolla(c,'CIN CIN!',790,540,800,680,t,g+.5,1e9,84)
    elif i==5:
        festa(c,t,('#1f4f6f','#2f8f9e','#f2b35a')); d=130*min(1,abs(((t-I(5)+.0)%1.1)-.55)/.4)
        for q in(1,-1): calice(c,540-q*(120+d),1000,1.35,q*.2,t,.62,1,q,.7 if d<60 else 0)
        f=((t-I(5))%1.1-.47)/.3; scintille(c,540,690,f,12,300)
        if 0<f<1: [ (c.save(),c.translate(540+q*290,620-60*f),c.rotate(q*.12),txt(c,'CIN!',0,0,110,Yl,st=INK,sw=28),c.restore()) for q in(-1,1)]
    elif i==6:
        taverna(c,t); b=T(6,1); per=.8; brindano(c,t,RE[0],RE[1],1440,1.4,1.6 if t<b else .7,'#a8243c',270,.75,umore=0 if t<b else 2,occ='s' if t<b else 'g')
        if t>b:
            u=((t-b)%.7)/.7
            for j in range(10): a=-PI/2+(j-4.5)*.28; v=300*u; ell(c,540+math.cos(a)*v,800+math.sin(a)*v+260*u*u,13*(1-u)+4,17*(1-u)+4); fs(c,'#c8324a' if j%3 else '#8fd04a',5)
        else: p=pp(t,T(6,0)); c.save(); c.translate(540,600); c.scale(p*1.2,p*1.2); fiala(c,t); c.restore()
    elif i==7:
        taverna(c,t); P_(c,300,1440,1.3,RE[0],t,umore=-1,occ='n',gx=.8); P_(c,790,1440,1.3,RE[1],t,umore=-1,occ='n',gx=-.8); c.save(); c.translate(540,880); c.rotate(-.04); rr(c,-300,-250,600,500,20); fs(c,'#f0dcb0',11); txt(c,'LE PROVE',0,-160,72,INK); [ (c.move_to(-220,-80+j*70),c.line_to(220,-80+j*70),st(c,5,'#c9b083')) for j in range(4)]; c.restore()
        timbro(c,'NESSUNA',540,930,120,t,T(7,1),rot=-.14)
    elif i==8:
        festa(c,t); g=T(8,2)
        P_(c,540,1300,1.05,NON,t,mani=((-150,-190),(140,-400)),umore=1,b=.7*abs(math.sin(t*9)) if t>g else 0); calice(c,540+147,1300-400*1.05-84,.40,.05,t)
        for p,x,q in((LEI,230,1),(LUI,850,-1)): P_(c,x,1450,1.2,p,t,mani=((-120,-170),(130,-380)) if q>0 else ((-130,-380),(120,-170)),umore=1,gx=q,b=.7*abs(math.sin(t*9+q)) if t>g else 0); calice(c,x+q*156,1450-380*1.2-96,.5,q*.12,t)
        bolla(c,'PREGO!',250,560,235,690,t,g,1e9,72); bolla(c,'PREGO!',830,560,845,680,t,g+.35,1e9,72)
    else:
        for q,(x,k) in enumerate(((0,'#c8323c'),(540,'#2f6fb0'))): c.rectangle(x,0,540,1920); col(c,k); c.fill()
        c.move_to(540,0); c.line_to(540,1920); st(c,16,'#fff6df'); a,b=T(9,1),T(9,2)
        for q,(x,p,t0,T1,L) in enumerate(((270,LEI,a,'CIN CIN','A'),(810,LUI,b,'SALUTE','B'))):
            on=t>t0; P_(c,x,1400,1.12,p,t,mani=((-110,-180),(150,-400)),umore=1,b=.7*abs(math.sin(t*9)) if on and t<t0+.8 else 0,gx=0); calice(c,x+168,1400-400*1.12-92,.5,.08,t)
            u=pp(t,I(9)+.15*q); c.save(); c.translate(x+10,545); c.scale(max(.01,u),max(.01,u)); rr(c,-210,-70,420,140,34); fs(c,'#fff6df' if not on else Yl,10); txt(c,T1,0,26,76,INK); c.restore()
            numero(c,x-185,475,L,on,44)
    c.restore()
    if i in(0,1): serie_tag(c,'PERCHÉ LO FAI? N. 1')
    if i==0: titolo2(c,[['NON È PER','IL RUMORE'],['STAI DICENDO','UN\'ALTRA COSA'],['SAI CHE COSA','STAI DICENDO?']][VAR],322,104,1,['#ffffff',Yl])
    if i==1: tit(c,t,I(1),['PER IL RUMORE?'],['#ffffff'],108) if t<T(1,1) else (tit(c,t,T(1,1),['PARE DI NO'],[Yl],130) if t<T(1,2) else tit(c,t,T(1,2),['È CINESE?'],[Yl],130))
    if i==2: tit(c,t,I(2)+.2,['SUONA QUASI','UGUALE'],['#ffffff',Yl]) if t<T(2,2) else tit(c,t,T(2,3),['PREGO, PREGO!'],[Yl],116)
    if i==3: tit(c,t,I(3),['CANTON, CINA'],[Yl],110)
    if i==4: tit(c,t,I(4),['NEI PORTI','D\'EUROPA'],['#ffffff',Yl])
    if i==5: tit(c,t,T(5,1),['È RIMASTA!'],[Yl],120)
    if i==6: tit(c,t,T(6,0),['E IL VELENO?'],['#b9e07a'],120)
    if i==7: tit(c,t,T(7,0),['BELLA STORIA…'],['#ffffff'],104)
    if i==8: tit(c,t,T(8,2),['PREGO, PREGO!'],[Yl],110)
    if i==9: tit(c,t,I(9),['E TU?'],[Yl],160)
def raggi_(c,t):
    c.save(); c.translate(540,950); c.rotate(t*.05)
    for j in range(12): c.new_path(); c.move_to(0,0); c.arc(0,0,2400,j*PI/6,j*PI/6+PI/12); c.close_path(); col(c,'#ffffff',.12); c.fill()
    c.restore()
def fiala(c,t):
    rr(c,-22,-120,44,60,6); fs(c,'#c98a4a',8); poly(c,[(-26,-66),(26,-66),(30,-20),(76,20,76,100,40,110),(-40,110),(-76,100,-76,20,-30,-20)]); fs(c,'#8fd04a',10); c.move_to(-46,40); c.line_to(-46,70); st(c,9,'#ffffff')
    ell(c,0,36,30,28); fs(c,'#ffffff',6); [ (ell(c,q*12,34,8,9),col(c,INK),c.fill()) for q in(-1,1)]; rr(c,-14,56,28,18,4); fs(c,'#ffffff',5)
def cin():
    t=np.arange(int(.9*SR))/SR; return (.15*(np.sin(2*np.pi*2350*t)+.6*np.sin(2*np.pi*3710*t)+.35*np.sin(2*np.pi*5230*t))*np.exp(-t*6.5)).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: cin() if k=='cin' else _v(k)
eff=[(.03,'cin'),(1.5,'cin'),(T(1,1),'thud'),(T(1,2),'ding'),(T(2,3)-.1,'pop'),(T(2,3)+.42,'pop'),(I(3)+.25,'pop'),(I(3)+.75,'pop'),(T(4,1),'pop'),(T(4,1)+.5,'pop')]+[(I(5)+.55+1.1*n,'cin') for n in range(8) if I(5)+.55+1.1*n<vo.F(5)]+[(T(6,0),'pop')]+[(T(6,1)+.35+.7*n,'thud') for n in range(9) if T(6,1)+.35+.7*n<vo.F(6)]+[(T(7,1),'thud'),(T(8,2),'pop'),(T(9,1),'cin'),(T(9,2),'cin')]
if __name__=='__main__':
    cornice('cincin',draw,vo,eff,'Little Samba',30,[.02,.7,T(1,0)+.4,T(1,1)+.3,T(1,2)+.6,T(2,1)+.3,T(2,3)+.8,I(3)+1.2,T(4,0)+.5,T(4,1)+.9,I(5)+.7,T(5,1)+.3,T(6,0)+.5,T(6,1)+.6,T(7,1)+.6,T(8,0)+.5,T(8,2)+.7,T(9,1)+.4,T(9,2)+.6,FIN-.2],{'cin','perché','cinese','prego','canton','rumore','scherzo','rimasta','veleno','prova','salute'})
