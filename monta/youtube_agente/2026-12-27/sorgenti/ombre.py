"""«Le ombre non mentono»: enigma visivo con UNA sola stranezza (l'ombra del n. 2 ha l'angolo di una cornice). Uso: python3 ombre.py s|r"""
import sys,os
_H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(_H,'..','..','..','posti_impossibili'))
from serie import *
import serie
A,B_,CC,D,M_=[_H+f'/voce_ombre/{q}.flac' for q in('a','b','c','d','muto')]
vo=Racconto([
 (A,[(.20,1.48,"Uno di questi quattro"),(1.64,4.66,"ha appena rubato un quadro alla festa di Capodanno.")]),
 (A,[(6.86,7.33,"Quale?")]),
 (A,[(9.28,10.98,"Giurano tutti la stessa cosa:"),(11.85,13.61,"«Io? Stavo brindando!»")]),
 (B_,[(0.,1.28,"Ma uno mente."),(1.59,3.82,"E qualcosa, alle sue spalle, lo sta tradendo.")]),
 (B_,[(5.06,6.07,"Hai sei secondi.")]),
 (M_,[(0,6.96,"")]),
 (CC,[(.22,1.95,"È il numero due!"),(2.12,3.0,"Guarda le ombre:"),(3.17,5.04,"la sua ha un angolo di troppo.")]),
 (CC,[(6.85,8.43,"E dietro la schiena…"),(8.94,10.0,"ecco il quadro.")]),
 (D,[(.22,.92,"«Ehm…"),(1.16,1.9,"buon anno?»")])],v=1.16,gap=.12,coda=1.1)
S=vo.seg; T=vo.T; FIN=vo.dur
XS=[122,350,622,850]; PD=1395; Z=.47; OZ=.655; OX=74; OB=1312; LAD=1; Yl='#ffe08a'
def f_(c,k,w=9): col(c,k); c.fill_preserve(); st(c,w)
def quadretto(c,x,y,s,r=0):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-120,-92,240,184,8); f_(c,'#e0a83a',9); rr(c,-104,-76,208,152,4); f_(c,'#f7d583',5); c.rectangle(-88,-60,176,120); c.save(); c.clip(); col(c,'#8fcbe8'); c.paint(); col(c,'#fff0a8'); c.arc(44,-26,18,0,7); c.fill(); col(c,'#4f9a6a'); c.arc(-24,104,98,0,7); c.fill(); col(c,'#3a7f58'); c.arc(90,112,80,0,7); c.fill(); c.restore(); c.rectangle(-88,-60,176,120); st(c,6); c.restore()
GI=['#2d4a86','#7a2f5c','#1f7a6b','#3b3b4a']
def braccio(c,verso,al):
    """braccio alzato con il calice; al 0 giu, 1 su"""
    x0,y0=verso*108,74; x1,y1=verso*lerp(168,176,al),lerp(190,96,al); x2,y2=verso*lerp(150,150,al),lerp(292,-6,al)
    return x0,y0,x1,y1,x2,y2
def busto(c,pelle,vest,senza,su=0.):
    """come corpo() di personaggi.py, ma senza il braccio dal lato del calice"""
    for s in(-1,1): c.move_to(s*50,330); c.line_to(s*54,574); st(c,62); c.move_to(s*50,330); c.line_to(s*54,574); st(c,46,'#34507a'); c.save(); c.translate(s*66,618); c.scale(1.5,1.0); c.arc(0,0,38,math.pi,0); c.close_path(); c.restore(); col(c,INK); c.fill()
    rr(c,-34,-60,68,90,20); f_(c,pelle,8)
    c.move_to(-118,350); c.curve_to(-140,120,-130,20,-40,10); c.line_to(40,10); c.curve_to(130,20,140,120,118,350); c.close_path(); f_(c,vest,9)
    q=-senza; x0,y0=q*112,70; x1,y1,x2,y2=lerp(q*172,q*178,su),lerp(200,60,su),lerp(q*152,q*150,su),lerp(310,-110,su)
    c.move_to(x0,y0); c.curve_to(x1,y1-30,x1,y1,x2,y2); st(c,54); c.move_to(x0,y0); c.curve_to(x1,y1-30,x1,y1,x2,y2); st(c,38,vest); c.arc(x2,y2,27,0,7); f_(c,pelle,7)
def ospite(c,k,t,occhi='n',gx=0,gy=0,bocca=0,al=.8,ombra=0,cornice=0,su=0.):
    """origine = base del collo. ombra=1: solo sagoma (stesso disegno)"""
    v=GI[k]
    if cornice: c.save(); c.translate(104,-22); c.rotate(.12); c.rectangle(-112,-92,224,184); col(c,INK); c.fill(); c.restore()
    if k==2: # chignon dietro
        c.arc(0,-150-150,54,0,7); f_(c,'#5a2f22')
        c.save(); c.translate(0,-160); c.scale(1.12,1.12); c.arc(0,0,122,0,7); c.restore(); f_(c,'#5a2f22')
    V=-1 if k<2 else 1; busto(c,SK if k!=3 else '#c98f60',v,V,su)
    # copro il braccio sinistro di chi guarda e metto quello col calice
    c.move_to(-34,14); c.line_to(0,150); c.line_to(34,14); c.close_path(); f_(c,'#ffffff',7)
    if k!=2:
        for q in(-1,1): c.move_to(0,44); c.line_to(q*40,22); c.line_to(q*40,66); c.close_path(); f_(c,['#e23a45','#f2b93b','','#8fd0f0'][k],6)
        for j in range(3): c.arc(0,190+j*52,8,0,7); col(c,Yl); c.fill()
    else:
        for j in range(5): c.arc(-40+j*20,26+(10,18,22,18,10)[j],10,0,7); f_(c,'#fff6e0',4)
    pel=SK if k!=3 else '#c98f60'; x0,y0,x1,y1,x2,y2=braccio(c,V,al)
    for w,h in((56,INK),(40,v)): c.move_to(x0,y0); c.curve_to(x1,y1,x1,y1,x2,y2); st(c,w,h)
    # calice
    c.save(); c.translate(x2+4*V,y2-10); c.rotate(.10*V+.05*math.sin(t*4+k)); c.move_to(0,30); c.line_to(0,-34); st(c,9); c.move_to(-22,-36); c.line_to(22,-36); c.line_to(26,-128); c.line_to(-26,-128); c.close_path(); f_(c,'#f7e29a',7); c.move_to(-24,-104); c.line_to(24,-104); st(c,5,'#ffffff'); c.restore()
    c.arc(x2,y2,28,0,7); f_(c,pel,7)
    c.save(); c.translate(0,-150+4*math.sin(t*3+k)); testa(c,pel,t+k*.7,bocca=bocca,occhi=occhi,cap=False,gx=gx,gy=gy)
    if k==0: # cilindro e barba
        c.move_to(-114,10); c.curve_to(-120,120,-60,160,0,162); c.curve_to(60,160,120,120,114,10); c.curve_to(90,50,46,40,0,40); c.curve_to(-46,40,-90,50,-114,10); c.close_path(); f_(c,'#8a4a2a',8)
        if bocca>0: c.save(); c.translate(0,74); c.scale(1.25,1); c.arc(0,0,6+28*bocca,0,7); c.restore(); f_(c,'#7a1f2b',6)
        else: c.arc(0,56,28,.3,math.pi-.3); st(c,8)
        rr(c,-150,-92,300,30,14); f_(c,'#2a2838'); c.rectangle(-94,-250,188,164); f_(c,'#2a2838'); c.rectangle(-92,-126,184,32); col(c,'#e23a45'); c.fill()
    if k==1: # cappellino da festa e baffi
        c.move_to(-92,-86); c.line_to(6,-280); c.line_to(92,-86); c.curve_to(40,-68,-40,-68,-92,-86); c.close_path(); f_(c,'#f26d5b')
        c.save(); c.move_to(-92,-86); c.line_to(6,-280); c.line_to(92,-86); c.close_path(); c.clip(); [ (c.arc(a,b,13,0,7),col(c,'#ffffff'),c.fill()) for a,b in((-40,-112),(20,-120),(-8,-170),(30,-190),(8,-230),(58,-104))]; c.restore()
        c.arc(6,-284,22,0,7); f_(c,'#ffd23c',7)
        c.move_to(0,44); c.curve_to(-24,20,-66,26,-84,54); c.curve_to(-50,74,-16,70,0,52); c.curve_to(16,70,50,74,84,54); c.curve_to(66,26,24,20,0,44); c.close_path(); f_(c,'#3a2a22',6)
        if bocca>0: c.save(); c.translate(0,88); c.scale(1.2,1); c.arc(0,0,5+18*bocca,0,7); c.restore(); f_(c,'#7a1f2b',5)
    if k==2: # frangia, orecchini
        c.move_to(-120,-30); c.curve_to(-116,-140,116,-140,120,-30); c.curve_to(70,-96,-10,-104,-120,-30); c.close_path(); f_(c,'#5a2f22',8)
        for q in(-1,1): c.arc(q*122,48,13,0,7); f_(c,'#ffd23c',5)
    if k==3: # basco/turbante? occhiali e ciuffo riccio
        for a,b,r in((-84,-84,42),(-40,-116,48),(14,-126,50),(64,-106,46),(98,-70,36)): c.arc(a,b,r,0,7); f_(c,'#2c2024',8)
        for a,b,r in((-84,-84,34),(-40,-116,40),(14,-126,42),(64,-106,38),(98,-70,28)): c.arc(a,b,r,0,7); col(c,'#2c2024'); c.fill()
        for q in(-1,1): c.new_sub_path(); c.arc(q*46,-18,40,0,7); st(c,8,'#e0a83a')
        c.move_to(-7,-20); c.line_to(7,-20); st(c,8,'#e0a83a')
    c.restore()
def sagoma(c,k,t,al,cornice,h,a,oltre=0,su=0.):
    c.save(); c.translate(XS[k]+OX,OB-640*OZ); c.scale(OZ,OZ); c.push_group()
    if su: c.save(); c.translate(lerp(60,104,su)/Z,-lerp(-60,96,su)/Z); c.rotate(.10); c.rectangle(-150*su,-114*su,300*su,228*su); col(c,INK); c.fill(); c.restore()
    ospite(c,k,t,al=al,cornice=cornice,su=su); g=c.pop_group()
    if oltre:
        for j in range(16): c.save(); c.translate(oltre*math.cos(j*math.pi/8),oltre*math.sin(j*math.pi/8)); col(c,'#ffd23c'); c.mask(g); c.restore()
    col(c,h,a); c.mask(g); c.restore()
def parete(c,t,va=1.):
    grad(c,0,1312,('#d98a4a','#f0b866','#f7cf86'))
    g=C.RadialGradient(560,900,60,560,900,820); g.add_color_stop_rgba(0,1,.97,.8,.75); g.add_color_stop_rgba(1,1,.97,.8,0); c.set_source(g); c.rectangle(0,0,1080,1312); c.fill()
    # festoni
    KF=('#e23a45','#2f9e8f','#ffffff','#3f6fc4','#f7c948')
    for j,(y,h) in enumerate(((60,70),)):
        P=lambda u:(lerp(-30,1110,u),y+h*4*u*(1-u))
        c.move_to(*P(0)); [c.line_to(*P(n/30)) for n in range(31)]; st(c,6)
        for n in range(13): x,yy=P((n+.5)/13); w=10*math.sin(t*2+n); c.move_to(x-32,yy); c.line_to(x+32,yy); c.line_to(x+w,yy+66); c.close_path(); f_(c,KF[n%5],6)
    # dove stava il quadro
    if va>0: c.push_group(); c.rectangle(410,428,260,160); col(c,'#fbe3ae'); c.fill_preserve(); c.set_dash([18,14]); st(c,6,'#a8713a'); c.set_dash([]); c.arc(540,414,9,0,7); col(c,INK); c.fill(); txt(c,'QUI C\'ERA',540,498,34,'#8a5426'); txt(c,'UN QUADRO',540,544,34,'#8a5426'); c.pop_group_to_source(); c.paint_with_alpha(va)
    # battiscopa e pavimento
    grad(c,1312,1920,('#8f4a34','#6b3426','#4a231c')); c.rectangle(-20,1290,1120,26); f_(c,'#fff0d2',7)
    for n in range(9): c.move_to(540+(n-4)*150,1318); c.line_to(540+(n-4)*330,1920); st(c,5,'#5a2b20')
def faretto(c,t):
    c.save(); c.translate(96,1668); c.rotate(.5); 
    g=C.LinearGradient(0,0,0,-420); g.add_color_stop_rgba(0,1,.95,.7,.55); g.add_color_stop_rgba(1,1,.95,.7,0); c.move_to(-56,-60); c.line_to(56,-60); c.line_to(230,-440); c.line_to(-170,-440); c.close_path(); c.set_source(g); c.fill()
    rr(c,-62,-60,124,120,24); f_(c,'#2a2838'); c.save(); c.translate(0,-60); c.scale(1,.32); c.arc(0,0,70,0,7); c.restore(); f_(c,'#fff3b8',8); c.restore(); rr(c,20,1722,150,26,10); f_(c,'#2a2838')
def coriandoli(c,t):
    for n in range(26):
        x=(n*173+26*math.sin(t*1.3+n))%1100-10; y=(n*263+t*(110+n%5*24))%1960-20; 
        if 640<y<1330 and n%2: continue
        c.save(); c.translate(x,y); c.rotate(t*2+n); c.scale(1,abs(math.cos(t*3+n))+.15); c.rectangle(-9,-6,18,12); col(c,('#e23a45','#2f9e8f','#ffffff','#3f6fc4','#f7c948')[n%5],.95); c.fill(); c.restore()
def numero(c,k,evid=0):
    x,y=XS[k],PD-640*Z+232*Z; c.arc(x,y,32,0,7); f_(c,'#ffd23c' if evid else '#ffffff',7); txt(c,str(k+1),x,y+17,46,INK)
def draw(c,t):
    i=max(j for j in range(9) if t>=S[j][0]-(.05 if j else 1)); e=t-S[i][0]
    lu=ease((t-T(6,1))/.35) if i==6 else 0; bu=.55*ease((e+.05)/.3) if i==6 else .55*(1-ease((e+.05)/.3)) if i==7 else 0
    z=ease((e+.05)/.5) if i==7 else 1 if i==8 else 0
    z0=.02*ease(t/S[5][0]) if i<5 else .02
    if i==6: z=.36*ease((t-T(6,1))/.4)
    if i==7: z=lerp(.36,1,z)
    c.save(); k_=1+z0+.62*z; c.translate(lerp(530,520,z),lerp(1000,930,z)); c.scale(k_,k_); c.translate(-lerp(530,470,z),-lerp(1000,1030,z))
    parete(c,t,cl(1-4*z) if i>=6 else 1.); su=T(7,1)
    fuori=back((t-su+.08)/.35) if t>su-.08 else 0
    AL=lambda k: .8+.12*math.sin(t*2.6+k*1.6)
    c.push_group()
    for k in range(4):
        if k!=LAD: sagoma(c,k,t,AL(k),0,'#7a3f2c',1)
    if i!=6: sagoma(c,LAD,t,AL(1),0 if fuori else 1,'#7a3f2c',1,su=cl(fuori))
    c.pop_group_to_source(); c.paint_with_alpha(.62)
    if bu: col(c,'#1d1024',bu); c.rectangle(-900,-900,3000,3800); c.fill()
    if i==6: sagoma(c,LAD,t,AL(1),0 if fuori else 1,'#7a3f2c' if not lu else '#3a1c1c',.62 if not lu else 1,oltre=11*lu if i==6 else 0,su=cl(fuori))
    def uno(k):
        parla=i==2 and t>T(2,1); w=.6*abs(math.sin(t*12+k*1.1)) if parla else 0
        occ='n'; gx=.9*math.sin(t*1.7+k*1.4); gy=0
        if i>=7 and k!=LAD: gx=(1 if k<LAD else -1); occ='g'
        if k==LAD:
            if i==6 and lu>.3: occ='g'; gx=.9
            if i==7: occ='g'; gx=-.6 if not fuori else 0; gy=-1 if fuori else 0
            if i==8: occ='g'; gx=.0; w=.45*abs(math.sin(t*11)) if T(8,0)<t<T(8,0,1.) or T(8,1)<t<T(8,1,1.) else 0
        c.save(); c.translate(XS[k],PD-4); c.scale(1,.2); c.arc(0,0,96,0,7); c.restore(); col(c,'#2a1210',.45); c.fill()
        if k==LAD and fuori: quadretto(c,XS[k]+lerp(60,130,fuori),PD-640*Z-lerp(-60,132,fuori),.75*max(.05,fuori),.10+.04*math.sin(t*5))
        c.save(); c.translate(XS[k],PD-640*Z); c.scale(Z,Z); ospite(c,k,t,occ,gx,gy,w if w else (-2 if k in(2,3) and i<7 else 0),al=AL(k),su=cl(fuori) if k==LAD else 0); c.restore()
        numero(c,k,k==LAD and i>=6)
    for k in range(4):
        if k==LAD: continue
        c.push_group(); uno(k); g=c.pop_group(); c.set_source(g); c.paint()
        if bu: col(c,'#1d1024',bu); c.mask(g)
    uno(LAD)
    if i==6 and t>T(6,2,.25):
        x,y=XS[LAD]+OX+164*OZ,OB-640*OZ-40*OZ; p=back((t-T(6,2,.25))/.3); c.new_path(); c.arc(x,y,92*p,0,7); st(c,24); c.arc(x,y,92*p,0,7); st(c,13,'#ff5a4f')
    c.restore()
    if i<6 or i==8: coriandoli(c,t)
    if i<6: faretto(c,t)
    if i==0: titolo2(c,['UNO DI LORO HA','RUBATO IL QUADRO'],290,84,1,['#ffffff',Yl])
    if i==1: titolo2(c,['QUALE?'],290,150,back(e/.2),[Yl])
    if i==2: titolo2(c,['«IO? STAVO','BRINDANDO!»'],290,92,back((t-T(2,1))/.2),['#ffffff',Yl]) if t>T(2,1) else titolo2(c,['CHI MENTE?'],290,110,1,['#ffffff'])
    if i in(3,4): titolo2(c,['UNO MENTE'],290,120,1,[Yl])
    if i==5:
        r=max(1,6-int(e/1.0)); f=(e%1.0); p=1+.18*(1-out(f/.3)); c.save(); c.translate(530,276); c.scale(p,p); c.arc(0,0,100,0,7); col(c,INK); c.fill(); c.arc(0,0,84,-math.pi/2,-math.pi/2+2*math.pi*(1-cl(e/6.0))); c.set_line_width(15); col(c,Yl); c.stroke(); txt(c,str(r),0,40,112); c.restore()
        if e>3.2: p=back((e-3.2)/.25); c.save(); c.translate(520,1500); c.scale(p,p); txt(c,'indizio: non guardare loro',0,0,70,Yl,st=INK,sw=20); c.restore()
    if i==6: titolo2(c,['È IL NUMERO 2!'] if t<T(6,2) else ['UN ANGOLO DI TROPPO'],290,104,1,[Yl])
    if i==7: titolo2(c,['ECCO IL QUADRO!'],290,104,back((t-T(7,1))/.2),[Yl]) if t>T(7,1) else None
    if i==8: titolo2(c,['LE OMBRE','NON MENTONO'],290,104,1,['#ffffff',Yl])
def titolo2(c,ls,y,s,p,ks):
    if p<=0: return
    c.save(); c.translate(520,y); c.scale(p,p)
    for j,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>850: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(j-(len(ls)-1)/2)*s*1.12+s*.35,q,ks[j],st=INK,sw=q*.28)
    c.restore()
def brindisi():
    t=np.arange(int(.9*SR))/SR; return (.10*(np.sin(2*np.pi*2093*t)+.6*np.sin(2*np.pi*3140*t)+.3*np.sin(2*np.pi*4710*t))*np.exp(-t*6)).astype(np.float32)
_v=base.sfx; base.sfx=lambda k: brindisi() if k=='cin' else _v(k)
eff=[(.02,'cin'),(S[1][0],'pop'),(T(2,1),'cin'),(T(2,1)+.18,'cin'),(S[3][0],'thud')]+[(S[5][0]+k,'tick') for k in range(6)]+[(S[5][0]+3.2,'pop'),(S[6][0],'ding'),(T(6,1),'whoosh'),(T(6,2,.25),'pop'),(S[7][0],'whoosh'),(T(7,1),'ding'),(T(8,0),'pop'),(FIN-.75,'cin')]
KS={'uno','quadro','quale','capodanno','mente','spalle','due','ombre','angolo','schiena','sei','anno','brindando'}
_f=serie.firma; serie.firma=lambda c,W,x,y,*a:_f(c,W,60,150) if 0 else None
_cap=serie.captions; serie.captions=lambda c,G,t,x,y,s,m,acc,ks:_cap(c,G,t,x,1492,s,m,acc,ks)
if __name__=='__main__':
    monta('ombre',draw,vo,eff,'Little Samba',4,[0.02,T(0,1,.6),T(2,1,.5),T(3,1,.5),S[5][0]+1.5,S[5][0]+4.5,T(6,0,.6),T(6,1,.8),T(6,2,.8),T(7,0,.6),T(7,1,.8),FIN-.4],KS)
