"""«Posti impossibili»: l'isola di Hans, la guerra delle bottiglie (Canada e Danimarca, 1973-2022). Uso: python3 hans.py s|r (voci in voce_hans/)"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
from com import titolo
A,B_,CC,D,E_=[_H+f'/voce_hans/{q}.flac' for q in 'abcde']
from voce_hans.tempi import FINALE
vo=Racconto([
 (A,[(.18,1.33,"Pianta la bandiera…"),(1.60,4.30,"e lascia una bottiglia|in regalo al rivale!")]),
 (A,[(9.48,10.72,"È l'isola di Hans,"),(10.98,14.0,"uno scoglio|fra il Canada|e la Groenlandia danese.")]),
 (A,[(17.89,20.68,"Per quasi cinquant'anni|l'hanno voluta in due.")]),
 (B_,[(0.,1.29,"Arrivano i canadesi:"),(1.64,2.85,"su la bandiera,"),(2.95,4.34,"e una bottiglia|di whisky.")]),
 (B_,[(5.01,6.25,"Poi arrivano i danesi:"),(6.77,7.75,"via quella bandiera,"),(8.02,8.77,"su la loro…"),(9.15,10.66,"e una bottiglia|di acquavite.")]),
 (CC,[(0.,.85,"E un biglietto:"),(.96,2.68,"«Benvenuti|sull'isola danese!»")]),
 (CC,[(2.86,4.53,"Avanti così per anni."),(4.63,5.52,"Spari: zero."),(5.55,6.20,"Feriti: zero."),(6.40,6.92,"Bottiglie:"),(7.38,7.84,"parecchie.")]),
 (D,[(0.,1.92,"Nel 2022 fanno pace:"),(2.16,3.73,"l'isola si divide a metà,"),(3.93,5.67,"lungo una crepa|nella roccia.")]),
 (D,[(5.83,6.62,"E alla firma,"),(6.93,7.47,"indovina?"),(8.0,9.31,"Si scambiano|le bottiglie.")]),
 (E_,FINALE)],v=1.17,gap=.12,coda=.55)
S=vo.seg; T=vo.T; FIN=vo.dur
def gruppi():
    g=[]
    for i,(f,fr) in enumerate(vo.righe):
        for a,b,tx in fr:
            gr=tx.split('|'); pes=[len(x)+2 for x in gr]; k=S[i][0]+(a-fr[0][0])/vo.v; d=(b-a)/vo.v
            for x,q in zip(gr,pes): g.append([k,k+d*q/sum(pes),x]); k+=d*q/sum(pes)
    for n in range(len(g)-1):
        if g[n+1][0]-g[n][1]<.6: g[n][1]=g[n+1][0]
    return g
vo.gruppi=gruppi; _cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,x,1492,s,m,acc,ks)
_p=serie._piatta
FOGLIA=[(0,-50),(9,-32),(22,-39),(17,-10),(31,-24),(35,-15),(50,-18),(44,-3),(50,4),(26,24),(30,34),(4,30),(5,52),(-5,52),(-4,30),(-30,34),(-26,24),(-50,4),(-44,-3),(-50,-18),(-35,-15),(-31,-24),(-17,-10),(-22,-39),(-9,-32)]
def piatta(c,k,w,h):
    def r(x,y,a,b,q): col(c,q); c.rectangle(x,y,a,b); c.fill()
    if k=='ca':
        r(0,0,w,h,'#ffffff'); r(0,0,w*.25,h,'#e0262f'); r(w*.75,0,w*.26,h,'#e0262f'); c.save(); c.translate(w/2,h/2); q=h*.0078; c.scale(q,q); c.move_to(*FOGLIA[0]); [c.line_to(*z) for z in FOGLIA[1:]]; c.close_path(); col(c,'#e0262f'); c.fill(); c.restore()
    elif k=='dk': r(0,0,w,h,'#d8243a'); r(w*.31,0,w*.13,h,'#ffffff'); r(0,h*.40,w,h*.19,'#ffffff')
    else: _p(c,k,w,h)
serie._piatta=piatta
def bott(c,x,y,s,k='w',fiocco=1,r=0.,et_=1):
    """bottiglia con la base in (x,y): w = whisky, a = acquavite"""
    if s<=.02: return
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); vet,liq,et,tx=('#e9b04a','#b5651d','#fff0cc','WHISKY') if k=='w' else ('#d3f0ee','#8fd0cf','#ffffff','AKVAVIT')
    c.move_to(-46,0); c.line_to(-46,-120); c.curve_to(-46,-160,-17,-158,-17,-190); c.line_to(-17,-226); c.line_to(17,-226); c.line_to(17,-190); c.curve_to(17,-158,46,-160,46,-120); c.line_to(46,0); c.close_path(); col(c,vet); c.fill_preserve(); c.save(); c.clip(); col(c,liq); c.rectangle(-60,-132,120,140); c.fill(); col(c,'#ffffff',.45); c.rectangle(-36,-150,10,150); c.fill(); c.restore()
    c.move_to(-46,0); c.line_to(-46,-120); c.curve_to(-46,-160,-17,-158,-17,-190); c.line_to(-17,-226); c.line_to(17,-226); c.line_to(17,-190); c.curve_to(17,-158,46,-160,46,-120); c.line_to(46,0); c.close_path(); st(c,9)
    rr(c,-22,-250,44,32,7); col(c,'#8a3f2a' if k=='w' else '#3d68a8'); c.fill_preserve(); st(c,8); rr(c,-46,-102,92,62,4); col(c,et); c.fill_preserve(); st(c,6); txt(c,tx,0,-63,20 if k=='w' else 18,INK) if et_ else None
    if fiocco:
        for q in(-1,1): c.move_to(0,-176); c.curve_to(q*20,-214,q*70,-206,q*56,-172); c.curve_to(q*48,-150,q*20,-156,0,-176); c.close_path(); col(c,'#ff5a4f'); c.fill_preserve(); st(c,7)
        c.arc(0,-176,12,0,7); col(c,'#ff5a4f'); c.fill_preserve(); st(c,6)
    c.restore()
def cielo(c,t,y0=900,k=('#5b8fd0','#a9d3f0','#eef9ff')):
    grad(c,0,y0,k)
    for x,w,h,q in((60,360,210,'#dbeefa'),(420,300,150,'#eaf6fd'),(760,420,250,'#d3e8f6'),(1040,300,170,'#e6f3fb')):
        c.move_to(x-w/2,y0); c.line_to(x-w*.28,y0-h*.8); c.line_to(x-w*.05,y0-h); c.line_to(x+w*.2,y0-h*.66); c.line_to(x+w/2,y0); c.close_path(); col(c,q); c.fill_preserve(); st(c,7,'#6d93b5')
    grad(c,y0,1920,('#2f7fb0','#1f5c8c','#173f68')); onde(c,t,y0+20,1900,a=.22)
    for n in range(7):
        x=(n*197+t*9)%1240-80; y=y0+60+(n*83)%260; q=.5+.12*(n%4); c.move_to(x-70*q,y); c.line_to(x-40*q,y-26*q); c.line_to(x+50*q,y-22*q); c.line_to(x+80*q,y); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); st(c,5,'#6d93b5')
def scoglio(c,y=1330,x0=-70,x1=1150,crepa=0.):
    """la roccia nuda, con la cima quasi piatta a quota y"""
    P=[(x0,1960),(x0+30,y+250),(x0+110,y+110),(x0+210,y+16),(x0+420,y-4),((x0+x1)/2,y+4),(x1-400,y-6),(x1-190,y+14),(x1-90,y+120),(x1-20,y+270),(x1,1960)]
    c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); g=C.LinearGradient(0,y,0,1920); g.add_color_stop_rgb(0,*rgb('#a7998b')); g.add_color_stop_rgb(1,*rgb('#5f544d')); c.set_source(g); c.fill_preserve(); st(c,11)
    for n in range(16):
        x=x0+130+(n*211)%int(x1-x0-260); yy=y+70+(n*97)%430; c.move_to(x-46,yy+16); c.line_to(x-10,yy-10); c.line_to(x+44,yy+8); st(c,7,'#6e625a')
    for n in range(6): x=x0+230+n*(x1-x0-420)/5.4; c.move_to(x-70,y+26+(n%2)*10); c.curve_to(x-30,y-6,x+40,y-4,x+80,y+22); c.curve_to(x+40,y+44,x-20,y+40,x-70,y+26+(n%2)*10); c.close_path(); col(c,'#ffffff',.92); c.fill()
VE={'ca':'#d8322e','dk':'#2f5fa8'}
def tipo(c,x,piedi,s,t,k,verso=1,br=(.05,.05),**q):
    """k: ca = canadese (parka rosso, colbacco) · dk = danese (parka blu, barba bionda)"""
    persona(c,x,piedi,s,t,VE[k],br,spec=verso,cap=False,**q)
    c.save(); c.translate(x,piedi-640*s); c.scale(s*verso,s); c.move_to(0,24); c.line_to(0,344); st(c,8); [ (c.arc(0,80+n*80,9,0,7),col(c,'#ffe08a'),c.fill()) for n in range(4)]; rr(c,-122,316,244,44,20); col(c,'#f3ead8'); c.fill_preserve(); st(c,8); c.save(); c.scale(1,.42); c.arc(0,16,96,0,7); c.restore(); col(c,'#f3ead8'); c.fill_preserve(); st(c,8); c.restore()
    def capo(c):
        if k=='ca':
            for q_ in(-1,1): rr(c,q_*118-30,-70,60,130,28); col(c,'#8a5a33'); c.fill_preserve(); st(c,8)
            c.move_to(-120,-56); c.curve_to(-126,-190,126,-190,120,-56); c.close_path(); col(c,'#c8322e'); c.fill_preserve(); st(c,9); rr(c,-128,-112,256,62,28); col(c,'#8a5a33'); c.fill_preserve(); st(c,9)
        else:
            c.move_to(-112,6); c.curve_to(-124,120,-60,164,0,166); c.curve_to(60,164,124,120,112,6); c.curve_to(92,46,46,38,0,38); c.curve_to(-46,38,-92,46,-112,6); c.close_path(); col(c,'#f0c45a'); c.fill_preserve(); st(c,8)
            b=q.get('bocca',0); 
            if b>0: c.save(); c.translate(0,74); c.scale(1.25,1); c.arc(0,0,8+26*b,0,7); c.restore(); col(c,'#7a1f2b'); c.fill_preserve(); st(c,7)
            else: c.arc(0,58,30,.3,math.pi-.3); st(c,8)
            c.move_to(-120,-58); c.curve_to(-120,-180,120,-180,120,-58); c.close_path(); col(c,'#2a3f6e'); c.fill_preserve(); st(c,9); rr(c,-126,-92,252,44,18); col(c,'#ffffff'); c.fill_preserve(); st(c,8); c.arc(0,-160,24,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
    sulla_testa(c,x,piedi,s,capo,verso,t)
def astaS(c,x,y,h,k,t,su=1.,w=290,fh=190):
    """asta con la bandiera verso sinistra: non finisce dietro le teste"""
    asta(c,x,y,h,None,t); bandiera(c,x-6-w,y-lerp(fh+16,h,su),w,fh,k,t)
def mano_b(x,piedi,s,verso,q):
    """dove sta la mano con quota braccio q (stesso conto di corpo())"""
    X=112+(60+40*q)+(20*q)-20*(1-q); Yy=70+130-150*q+110-210*q; return x+verso*X*s,piedi-640*s+Yy*s
def barca(c,x,y,s,k,t):
    c.save(); c.translate(x,y+7*math.sin(t*2.4)); c.scale(s,s); c.rotate(.03*math.sin(t*2)); c.move_to(-190,0); c.line_to(190,0); c.curve_to(170,86,120,100,0,100); c.curve_to(-120,100,-170,86,-190,0); c.close_path(); col(c,VE[k]); c.fill_preserve(); st(c,10); rr(c,-204,-20,408,36,14); col(c,'#ffffff'); c.fill_preserve(); st(c,9); c.restore()
def tit(c,ls,y=310,s=92,t0=0,t=1,ks=None): 
    if t>=t0: c.save(); c.translate(510-540*.92,y*.08); c.scale(.92,.92); titolo(c,ls,y,s,back((t-t0)/.25),ks); c.restore()
Yl='#ffe08a'
def mappa(c,t,e):
    grad(c,0,1920,('#5aa9d6','#3f8fc4','#2f78ae')); onde(c,t,60,1900,a=.18); z=1+.10*ease(e/3.6); c.translate(540,880); c.scale(z,z); c.translate(-540,-880)
    c.move_to(-200,-200); c.line_to(300,-200); c.curve_to(380,120,250,300,330,520); c.curve_to(390,700,270,860,320,1040); c.curve_to(360,1260,220,1500,260,2100); c.line_to(-200,2100); c.close_path(); col(c,'#f3efe2'); c.fill_preserve(); st(c,11)
    c.move_to(1300,-200); c.line_to(850,-200); c.curve_to(730,60,860,300,760,520); c.curve_to(690,720,820,880,770,1060); c.curve_to(730,1300,860,1500,820,2100); c.line_to(1300,2100); c.close_path(); col(c,'#ffffff'); c.fill_preserve(); st(c,11)
    p=back((e-.05)/.3); c.save(); c.translate(545,900); c.scale(max(.02,p),max(.02,p)); c.move_to(-58,10); c.curve_to(-70,-50,-10,-62,20,-40); c.curve_to(66,-30,70,30,34,46); c.curve_to(8,56,4,24,-18,38); c.curve_to(-40,50,-56,34,-58,10); c.close_path(); col(c,'#a7998b'); c.fill_preserve(); st(c,9); c.restore()
    c.save(); c.translate(545,900); q=(t*1.1)%1; c.arc(0,0,70+80*q,0,7); st(c,10,'#ffd23c') if q<.85 else c.new_path(); c.restore()
    if p>0: c.save(); c.translate(545,700); c.scale(max(.02,p),max(.02,p)); rr(c,-165,-70,330,140,28); col(c,INK); c.fill_preserve(); st(c,8,Yl); txt(c,'HANS',0,-2,72,Yl); txt(c,'1,2 km²',0,48,42); c.restore()
    for x,k,nm,t0 in((205,'ca','CANADA',T(1,1,.25)),(757,'dk','GROENLANDIA',T(1,1,.45))):
        q=back((t-t0)/.25) if t>t0 else 0
        if q>.02: c.save(); c.translate(x,1130); c.scale(q,q); bandiera(c,-95,-64,190,126,k,t); txt(c,nm,0,108,52 if k=='ca' else 40,st=INK,sw=17); c.restore()
def draw(c,t):
    i=max(j for j in range(10) if t>=S[j][0]-(0 if j else 1)); e=t-S[i][0]; G=1330
    if i==0:
        t1=T(0,1,.25); cielo(c,t); scoglio(c,G); su=1; giu=1-out((t+.12)/.35)
        astaS(c,412,G+14-90*giu,760,'ca',t,1,320,210); poof(c,412,G+6,(t-.18)/.5,90)
        q=ease((t-T(0,1,.30))/.22); mx,my=mano_b(590,G+20,.86,1,.0)
        tipo(c,590,G+20,.86,t,'ca',1,br=(lerp(.75,.1,ease((t-.5)/.4)),lerp(0,.30,q)),bocca=-2,occhi='n',gx=1)
        bx=lerp(775,860,q); b0=back((t+.3)/.2); bott(c,bx,G+14-lerp(60,0,ease((t-T(0,1,.36))/.14)),1.05*b0,'w')
        tit(c,['PIANTA LA BANDIERA','E LASCIA UN REGALO'],300,96,-1,t,['#ffffff',Yl])
        if t>T(0,1,.35): poof(c,860,G+10,(t-T(0,1,.35)-.15)/.4,70)
    if i==1: entra(c,e); mappa(c,t,e)
    if i==2:
        entra(c,e); cielo(c,t); scoglio(c,G); k=math.sin(t*9)*26
        asta(c,540+k*.5,G+6,790,None,t); bandiera(c,540+k*.5-242,G-790,236,156,'ca',t); bandiera(c,540+k*.5+6,G-790,236,156,'dk',t)
        tipo(c,250+k,G+20,.80,t,'ca',1,br=(.1,.42),bocca=-1,occhi='n',gx=1); tipo(c,830+k,G+20,.80,t+.6,'dk',-1,br=(.1,.42),bocca=.3,occhi='n',gx=1)
        a=int(lerp(1973,2022,ease((t-S[2][0])/(S[2][1]-S[2][0]-.35)))); p=back(e/.25); c.save(); c.translate(510,320); c.scale(p,p); rr(c,-210,-96,420,192,34); col(c,INK); c.fill_preserve(); st(c,9,Yl); txt(c,str(a),0,48,140,Yl); c.restore()
    if i==3:
        entra(c,e); cielo(c,t); scoglio(c,G); x=lerp(-150,550,ease(e/.75)); up=ease((t-T(3,1))/.45); bt=t>T(3,2,.35)
        astaS(c,372,G+10,740,'ca',t,up) if t>T(3,1)-.1 else None
        tipo(c,x,G+20,.84,t,'ca',1,br=(.6*(1-ease((t-T(3,2))/.3)) if t>T(3,1)-.1 else .1,.30 if t>T(3,2) else .05),bocca=-2,occhi='n',gx=1)
        if t>T(3,2): bott(c,830,G+14,1.25*back((t-T(3,2,.1))/.25),'w'); poof(c,830,G+6,(t-T(3,2,.2))/.4,80)
        tit(c,['PRIMA: WHISKY'],290,112,T(3,2,.3),t,[Yl]); tit(c,['TURNO DEI CANADESI'],290,90,-1,t) if t<T(3,2,.3) else None
    if i==4:
        entra(c,e); cielo(c,t); scoglio(c,G); x=lerp(1230,660,ease(e/.75)); via=ease((t-T(4,1))/.55); up=ease((t-T(4,2))/.4)
        if via<1:
            c.save(); c.translate(372-via*160,G+10-via*900); c.rotate(-via*2.4); astaS(c,0,0,740,'ca',t); c.restore()
        if t>T(4,2)-.05: astaS(c,372,G+10,740,'dk',t,up)
        ar=t>T(4,3,.05); tipo(c,x,G+20,.84,t,'dk',-1,br=(.32 if ar else .05,(.75 if via and t<T(4,3) else .1)),bocca=.45 if via and via<1 else 0,occhi='n',gx=1)
        if not ar: bott(c,455,G+14,1.0,'w')
        else: bott(c,900,G+14,1.25*back((t-T(4,3,.05))/.25),'a'); poof(c,900,G+6,(t-T(4,3,.15))/.4,80)
        if ar: bott(c,*[lerp(a,b,ease((t-T(4,3))/.3)) for a,b in zip((455,G+14),mano_b(x,G+20,.84,-1,.1))],.8,'w',1)
        tit(c,['POI: ACQUAVITE'],290,112,T(4,3,.3),t,[Yl]) if t>T(4,3,.3) else tit(c,['TURNO DEI DANESI'],290,96,-1,t)
    if i==5:
        entra(c,e); cielo(c,t,1150); scoglio(c,1400); asta(c,150,1412,860,'dk',t,1,300,196); bott(c,330,1420,2.5,'a')
        p=back((t-S[5][0]+.05)/.3); c.save(); c.translate(672,900); c.rotate(.05+.02*math.sin(t*3)); c.scale(p*.88,p*.88); rr(c,-290,-215,580,430,14); col(c,'#fffaf0'); c.fill_preserve(); st(c,10)
        for n in range(5): c.move_to(-250,-110+n*70); c.line_to(250,-110+n*70); st(c,3,'#cfd8e6')
        txt(c,'Velkommen',0,-68,80,'#2a4f96',f='Fraunces',i=True); txt(c,'til den danske ø',0,24,66,'#2a4f96',f='Fraunces',i=True); bandiera(c,-70,75,140,92,'dk',t,3); c.restore()
        tit(c,['IL BIGLIETTO'],290,108,-1,t,[Yl])
    if i==6:
        entra(c,e); cielo(c,t); scoglio(c,G); f=t<T(6,1); n=int(e/.27); k='ca' if n%2==0 else 'dk'
        if f:
            u=(e/.27)%1; asta(c,405,G+10,790,k,t,out(u*2.2),290,190); tipo(c,215,G+20+(14*math.sin(u*math.pi)),.72,t,'ca',1,br=(.1,.7 if k=='ca' else .1),bocca=-2 if k=='ca' else 0,occhi='n',gx=1); tipo(c,865,G+20,.72,t,'dk',-1,br=(.1,.7 if k=='dk' else .1),bocca=0,occhi='n',gx=1)
            tit(c,['E AVANTI COSÌ…'],290,104,-1,t)
        else:
            if t<T(6,3): tipo(c,250,G+20,.72,t,'ca',1,br=(.05,.05),bocca=-2,occhi='n',gx=1); tipo(c,830,G+20,.72,t+.4,'dk',-1,br=(.05,.05),bocca=0,occhi='n',gx=1)
            for m,(l,v,t0) in enumerate((('SPARI','0',T(6,1)),('FERITI','0',T(6,2)))):
                if t>t0: p=back((t-t0)/.22); c.save(); c.translate(280+m*460,470); c.scale(p,p); rr(c,-205,-165,410,330,36); col(c,'#fff6df'); c.fill_preserve(); st(c,11); txt(c,l,0,-78,70,INK); txt(c,v,0,112,200,'#3fa95a'); c.restore()
            tb=T(6,3); N=0 if t<tb else min(15,1+int((t-tb)/.055))
            for m in range(N):
                r,q=divmod(m,8); p=back((t-tb-m*.055)/.2); bott(c,140+q*114+(57 if r else 0)*1,G+40-(250 if r else 0)*1.0+ (0 if r==0 else 10),.98*p,'wa'[m%2],0)
            if N: tit(c,['BOTTIGLIE: PARECCHIE!'],760,92,T(6,4),t,[Yl])
    if i==7:
        entra(c,e); cielo(c,t); scoglio(c,G); w=ease((t-T(7,1))/.5); q=cl((t-T(7,1))/.6)
        asta(c,92,G+10,800,'ca',t,1,260,170); astaS(c,985,G+10,800,'dk',t,1,260,170)
        P=[(540,G-2),(505,G+90),(566,G+180),(518,G+290),(574,G+400),(530,G+600)]
        if t>T(7,1)-.05: m=max(2,int(q*6+.99)); c.move_to(*P[0]); [c.line_to(*z) for z in P[1:m]]; st(c,30); c.move_to(*P[0]); [c.line_to(*z) for z in P[1:m]]; st(c,12,'#ffd23c' if t>T(7,2) else '#2b2420')
        s=.72; g=ease((t-S[7][0])/.5); tipo(c,lerp(250,322,g),G+20,s,t,'ca',1,br=(.05,lerp(0,.36,g)),bocca=-2,occhi='n',gx=1); tipo(c,lerp(830,758,g),G+20,s,t+.4,'dk',-1,br=(.05,lerp(0,.36,g)),bocca=0,occhi='n',gx=1)
        tit(c,['2022: PACE!'] if t<T(7,1) else ['UN PEZZO A TE,','UN PEZZO A ME'],300,112,-1,t,[Yl] if t<T(7,1) else ['#ffffff',Yl])
    if i==8:
        entra(c,e); sfondo_=('#f2b84b'); col(c,sfondo_); c.paint(); c.save(); c.translate(540,950); c.rotate(t*.05)
        for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
        col(c,'#ffffff',.16); c.fill(); c.restore()
        r=t>T(8,2); q=ease((t-T(8,2)-.1)/.55); s=.94; bandiera(c,110,452,250,164,'ca',t); bandiera(c,720,452,250,164,'dk',t)
        tipo(c,235,1500,s,t,'ca',1,br=(.05,.40),bocca=.5 if r and q==1 else -2,occhi='g' if t>T(8,1) and not r else 'n',gx=1); tipo(c,845,1500,s,t+.4,'dk',-1,br=(.05,.40),bocca=.4 if r else 0,occhi='g' if t>T(8,1) and not r else 'n',gx=1)
        (rr(c,-60,1300,1200,700,10),col(c,'#7a4a2b'),c.fill_preserve(),st(c,11))
        if not r: 
            c.save(); c.translate(540,1290); c.rotate(-.04); rr(c,-150,-50,300,70,8); col(c,'#fffaf0'); c.fill_preserve(); st(c,7); txt(c,'14 giugno 2022',0,0,34,INK); c.restore()
            if t>T(8,1): p=back((t-T(8,1))/.22); c.save(); c.translate(540,880); c.scale(p,p); txt(c,'?',0,60,260,'#ff5a4f',st='#ffffff',sw=34); c.restore()
        else:
            h=130*math.sin(q*math.pi); bott(c,lerp(400,680,q),1290-90-h,1.15*back((t-T(8,2)+.05)/.2),'w',1,.12*math.sin(q*math.pi),0); bott(c,lerp(680,400,q),1290-90+h*.5,1.15*back((t-T(8,2)+.05)/.2),'a',1,-.12*math.sin(q*math.pi),0)
        tit(c,['ALLA FIRMA…'] if not r else ['L\'ULTIMO SCAMBIO!'],300,108,-1,t,['#ffffff'] if not r else [Yl])
    if i==9:
        entra(c,e); grad(c,0,930,('#4fa9e6','#9ed6f5','#e4f6ff')); grad(c,930,1920,('#7cc653','#5aa83f')); c.move_to(-60,930); c.line_to(1200,930); st(c,8); tratti(c,[(540,940),(540,1960)],1,16); asta(c,120,1180,400,'se',t,1,200,130); asta(c,760,1180,400,'fi',t,1,200,130)
        u=cl((t-T(9,1)+.1)/(S[9][1]-T(9,1))) if len(FINALE)>1 else cl(e/2.4); xb,yb=lerp(230,850,u),lerp(1380,1330,u)-4*400*u*(1-u)
        for n in range(1,9): 
            v=max(0,u-.03*n); c.arc(lerp(230,850,v),lerp(1380,1330,v)-1600*v*(1-v),24*(1-n/10),0,7); col(c,'#ffffff',.6-.06*n); c.fill()
        c.arc(xb,yb,32,0,7); col(c,'#ffffff'); c.fill_preserve(); st(c,8)
        for x,h,m in((255,0,'12:00'),(795,1,'13:00')):
            if h and u<.85: continue
            c.save(); c.translate(x,560); p=back((e-.1)/.25) if not h else 1; c.scale(p,p); rr(c,-165,-66,330,132,26); col(c,INK); c.fill_preserve(); st(c,8,Yl); txt(c,m,0,36,104,Yl); c.restore()
        tit(c,['DOMANI: GOLF!'],320,120,-1,t,['#ffffff'])
eff=[(0.02,'thud'),(T(0,1,.35)+.1,'pop'),(S[1][0],'whoosh'),(T(1,1,.25),'pop'),(T(1,1,.45),'pop'),(S[2][0],'pop')]+[(S[2][0]+.2+k*.2,'tick') for k in range(9)]+[(S[3][0],'whoosh'),(T(3,1)+.3,'thud'),(T(3,2,.1),'ding'),(S[4][0],'whoosh'),(T(4,1),'boing'),(T(4,2)+.3,'thud'),(T(4,3,.05),'ding'),(S[5][0],'pop')]+[(S[6][0]+k*.27,'tick') for k in range(5)]+[(T(6,1),'pop'),(T(6,2),'pop')]+[(T(6,3)+k*.11,'tick') for k in range(8)]+[(T(6,4),'ding'),(S[7][0],'pop'),(T(7,1),'thud'),(T(7,2),'tick'),(S[8][0],'whoosh'),(T(8,1),'pop'),(T(8,2)+.1,'whoosh'),(T(8,2)+.6,'ding'),(S[9][0],'whoosh'),(S[9][0]+.6,'thud'),(S[9][1]-.15,'ding')]
_v=base.sfx
def boing(): t=np.arange(int(.5*SR))/SR; return (.22*np.sin(2*np.pi*(190*t+22*np.sin(2*np.pi*11*t)*np.exp(-t*4)/11*3))*np.exp(-t*6)).astype(np.float32)
base.sfx=lambda k: boing() if k=='boing' else _v(k)
KS={'bandiera','bottiglia','regalo','hans','canada','groenlandia','due','whisky','acquavite','zero','parecchie','pace','metà','crepa','bottiglie','domani','mezzogiorno','una','canadesi','danesi'}
_f=serie.firma; serie.firma=lambda c,W,x,y,*a:_f(c,W,60,110)
if __name__=='__main__':
    monta('hans',draw,vo,eff,'Bossa Sonsa',6,[0.02,T(0,1,.8),T(1,1,.9),T(2,0,.6),T(3,1,.8),T(3,2,.8),T(4,1,.5),T(4,3,.8),T(5,1,.5),T(6,0,.5),T(6,2,.8),T(6,4,.9),T(7,0,.6),T(7,2,.8),T(8,1,.8),T(8,2,.4),T(8,2,1.),FIN-.2],KS)
