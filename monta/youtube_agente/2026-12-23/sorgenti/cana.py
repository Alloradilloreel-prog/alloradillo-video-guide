"""«Il più grande del Louvre»: le Nozze di Cana cercano in tutti i modi di farsi guardare. Tutto disegnato da noi."""
from kit import *
DUR=25.0
FX,FY,FW,FH=30,560,1020,694      # tela (proporzione 9,94 x 6,77)
B=[0,2.7,5.3,8.3,10.9,13.7,17.1,20.0]
SK=['#e9b48c','#d99a70','#f0c4a0','#c98a62']
AB=['#c8413a','#2f7f6d','#d9a13b','#7a4f9a','#3d68a8','#e8d9b8','#b5563c','#4d8f4f','#f1e6d0','#8f2f46']
R=np.random.default_rng(11)
_n=(R.normal(128,46,(960,540)).clip(0,255)).astype(np.uint8); _g=np.zeros((960,540,4),np.uint8); _g[...,:3]=_n[...,None]; _g[...,3]=255
GRANA=C.ImageSurface.create_for_data(bytearray(_g.tobytes()),C.FORMAT_RGB24,540,960,2160)
def pennello(c,f):   # stesa di colore con ombra laterale
    x0,y0,x1,y1=c.path_extents(); lg(c,x0,y0,x1,y1,(0,_sc(f,1.18)),(.5,f),(1,_sc(f,.62))); c.fill()
def _sc(h,k): r=[int(cl(v*k)*255) for v in rgb(h)]; return '#%02x%02x%02x'%tuple(r)
def persona(c,x,y,s,i,t,umore,br=0.,gx=0,cappello=None,barba=False,donna=False):
    """mezzobusto dipinto. umore: n g(gioia) a(aspetta, sorriso finto) d(deluso) u(urla). br 0..1 braccia alzate"""
    sk=SK[i%4]; ab=AB[(i*7+3)%10]; c.save(); c.translate(x,y); c.scale(s,s)
    if umore=='d': c.translate(0,14); c.rotate((-1)**i*.05)
    for q in(-1,1):
        if br>.02:
            w=math.sin(t*11+i)*.25*br; m=(q*(66+26*br+w*50),lerp(20,-128,br)); linea(c,[(q*44,0),(q*92,lerp(40,-20,br)),(q*92,lerp(40,-30,br)),m],30,_sc(ab,.8)); ell(c,*m,15,15,sk)
    c.move_to(-70,120); c.curve_to(-78,10,-50,-22,-16,-26); c.line_to(16,-26); c.curve_to(50,-22,78,10,70,120); c.close_path(); pennello(c,ab)
    linea(c,[(-26,-20),(0,14),(26,-20)] if not donna else [(-34,-14),(0,20),(34,-14)],8,'#f3e3b8'); 
    if donna: ell(c,0,-8,24,16,sk)
    testa(c,0,-66,sk,i,t,umore,gx,cappello,barba,donna); c.restore()
def testa(c,x,y,sk,i,t,umore,gx,cappello,barba,donna):
    c.save(); c.translate(x,y); c.rotate(math.sin(t*1.7+i)*.05 if umore!='a' else 0)
    if umore=='d': c.rotate(.12*(-1)**i); c.translate(0,8)
    hk=['#5a3420','#2e2018','#a8662c','#8a4a22'][i%4]
    if donna: ell(c,0,-6,45,50,hk)
    ell(c,0,0,36,43); lg(c,-36,-40,40,40,(0,_sc(sk,1.12)),(.55,sk),(1,_sc(sk,.68))); c.fill()
    if barba: c.move_to(-35,4); c.curve_to(-34,74,34,74,35,4); c.curve_to(20,24,-20,24,-35,4); c.close_path(); pennello(c,hk)
    c.move_to(-37,-4); c.curve_to(-42,-60,42,-60,37,-4); c.curve_to(24,-32,-24,-32,-37,-4); c.close_path(); col(c,hk); c.fill()
    if cappello=='t':
        ell(c,0,-40,48,27); pennello(c,'#f0e3c4'); 
        for k in range(-2,3): linea(c,[(k*16-10,-58+abs(k)*5),(k*19+6,-24)],4,'#b99a5e')
    if cappello=='b': c.move_to(-46,-26); c.curve_to(-56,-72,40,-76,48,-30); c.close_path(); pennello(c,'#8f2f46'); (c.move_to(28,-50),c.curve_to(40,-104,84,-104,96,-70),c.curve_to(76,-78,54,-66,28,-50),c.close_path(),pennello(c,'#f8f0da'))
    if cappello=='o': c.move_to(-26,-42); c.line_to(-30,-66); c.line_to(-14,-54); c.line_to(0,-72); c.line_to(14,-54); c.line_to(30,-66); c.line_to(26,-42); c.close_path(); col(c,'#f2c84b'); c.fill()
    bl=(t*1.0+i*.77)%3.1<.1 and umore!='a'
    for q in(-1,1):
        if bl: linea(c,[(q*14-7,-3),(q*14+7,-3)],3,'#2e2018'); continue
        r=9.5 if umore in 'uag' else 8; ell(c,q*14,-4,r,r*(.55 if umore=='d' else 1),'#fff9ee'); ell(c,q*14+gx*4,-4+(2 if umore=='d' else 0),4.4,4.8,'#1c1410')
        up={'u':-4,'g':-4,'a':-6}.get(umore,0); linea(c,[(q*6,-19+up+(-5 if umore=='d' else 0)),(q*23,-17+up+(3 if umore=='d' else 0))],4,_sc(hk,.8))
    linea(c,[(0,-2),(4,9),(-2,11)],3,_sc(sk,.6))
    if umore=='u': ell(c,0,24,10,11+3*math.sin(t*24+i),'#5a1512')
    elif umore=='g': c.new_path(); c.arc(0,18,13,.1,math.pi-.1); c.close_path(); col(c,'#5a1512'); c.fill()
    elif umore=='a': c.new_path(); c.arc(0,14,17,.15,math.pi-.15); c.close_path(); col(c,'#fffdf4'); c.fill_preserve(); c.set_line_width(3); col(c,'#5a1512'); c.stroke()
    elif umore=='d': c.new_path(); c.arc(0,31,9,math.pi+.3,-.3); c.set_line_width(4); col(c,'#5a1512'); c.stroke()
    else: linea(c,[(-8,22),(8,22)],4,'#7a2a20')
    c.restore()
def architettura(c):
    lg(c,0,0,0,420,(0,'#5f93b8'),(.6,'#a9c7cf'),(1,'#e9dcc0')); c.rectangle(0,0,FW,FH); c.fill()
    for x,y,s in((420,70,1.),(620,120,1.2),(520,40,.8)): 
        for d in(-46,0,44): ell(c,x+d*s,y+abs(d)*.2,52*s,18*s,'#f7efe0',.55)
    c.rectangle(486,96,58,240); pennello(c,'#d8c7a4'); c.move_to(478,96); c.line_to(515,40); c.line_to(552,96); c.close_path(); pennello(c,'#b9a27a')
    for k in range(3): c.rectangle(500,130+k*66,30,38); col(c,'#8c7a5a'); c.fill()
    for q in(0,1):
        c.save()
        if q: c.translate(FW,0); c.scale(-1,1)
        for x,w,k in((0,74,1.),(112,62,.94),(212,48,.88),(300,36,.82)):
            top=lerp(0,96,x/300); c.rectangle(x,top,w,344-top); lg(c,x,0,x+w,0,(0,_sc('#e6d6b4',k*1.08)),(.4,_sc('#d9c69c',k)),(1,_sc('#8f7a55',k))); c.fill()
            for j in range(3): linea(c,[(x+w*(.25+.25*j),top+34),(x+w*(.25+.25*j),334)],2,'#8c7550',.5)
            c.rectangle(x-9,top,w+18,26); pennello(c,_sc('#efe0be',k))
        c.move_to(0,0); c.line_to(360,70); c.line_to(360,98); c.line_to(0,34); c.close_path(); pennello(c,'#cdb98f'); c.restore()
    c.rectangle(0,330,FW,18); pennello(c,'#efe2c2')
    for k in range(34): c.move_to(k*31+4,348); c.curve_to(k*31-4,366,k*31+26,372,k*31+12,396); c.line_to(k*31+20,396); c.curve_to(k*31+34,372,k*31+4,366,k*31+14,348); c.close_path(); col(c,'#dccba4'); c.fill()
    c.rectangle(0,394,FW,14); pennello(c,'#e6d6b0'); lg(c,0,406,0,FH,(0,'#a8835a'),(1,'#5d3f28')); c.rectangle(0,406,FW,FH-406); c.fill()
FILA1=[(60+k*82,300-(k%2)*10,.46,k) for k in range(12)]                      # sulla balconata
FILA2=[(78+k*96,470-(k%3)*8,.66,k+20) for k in range(10)]                    # a tavola, dietro
def gente(c,t,um,br,ola,gx,nob,giu=0):
    for j,(x,y,s,i) in enumerate(FILA1): persona(c,x,y+20*giu,s,i,t,um,max(br*.8,ola(x)),gx,[None,'t','b',None,'t'][i%5],i%3==0,i%4==1)
    c.rectangle(0,330,FW,18); pennello(c,'#efe2c2')
    for j,(x,y,s,i) in enumerate(FILA2):
        sp=i in(20,21); persona(c,x,y-34*ola(x)+24*giu,s,i,t,um,max(br*.7,ola(x)),gx,'o' if sp else ['t',None,'b',None][i%4],i%3==1,i%4==1)
    # tavola apparecchiata
    c.move_to(0,520); c.line_to(FW,520); c.line_to(FW,600); c.line_to(0,600); c.close_path(); lg(c,0,520,0,600,(0,'#fff8e8'),(1,'#cbb894')); c.fill()
    for k in range(18): linea(c,[(k*60+10,540),(k*60+4,600)],3,'#b9a57e',.6)
    for k in range(16):
        x=36+k*63; 
        if k%3==0: ell(c,x,524,24,7,'#c9b27a'); ell(c,x,516,14,9,'#b5563c')
        elif k%3==1: c.move_to(x-9,498); c.line_to(x+9,498); c.line_to(x+3,512); c.line_to(x+3,526); c.line_to(x-3,526); c.line_to(x-3,512); c.close_path(); col(c,'#8f2f46'); c.fill()
        else: ell(c,x-6,518,13,9,'#e8b65a'); ell(c,x+8,519,10,8,'#d9a13b')
def musici(c,t,um,suona,gx):
    for j,(x,i,k) in enumerate(((400,41,'liuto'),(520,42,'viola'),(640,43,'tromba'))):
        a=math.sin(t*16+j)*5*suona; persona(c,x,590+a,.92,i,t,um if k!='tromba' or not suona else 'n',0,gx,'b' if j==1 else None,j!=2,False)
        c.save(); c.translate(x,626+a)
        if k=='liuto': c.rotate(-.5); linea(c,[(0,0),(108,0)],13,'#5a3420'); ell(c,-16,0,44,32); pennello(c,'#c98a3f'); ell(c,-6,0,10,10,'#3a2114'); linea(c,[(-40,0),(104,0)],2,'#fff4d0')
        if k=='viola': c.rotate(1.2); linea(c,[(-20,0),(-112,0)],12,'#3a2114'); ell(c,18,0,34,24); pennello(c,'#9a4a24'); ell(c,-14,0,24,19); pennello(c,'#a8542a'); q=math.sin(t*17)*26*suona; linea(c,[(4+q*.2,-58+q),(4+q*.2,62+q)],5,'#f3e3b8')
        if k=='tromba':
            c.translate(0,-72); 
            c.rotate(-.35*suona+.9*(1-suona)); linea(c,[(8,0),(104,0)],11,'#e2b13c'); c.move_to(96,-5); c.line_to(142,-30); c.line_to(142,30); c.line_to(96,5); c.close_path(); pennello(c,'#f2c84b')
        c.restore()
def cagnolino(c,x,y,t,giu):
    c.save(); c.translate(x,y); linea(c,[(40,-20),(66,-48),(60,-66+(0 if giu else math.sin(t*18)*8))],9,'#f1e6d0'); ell(c,8,-22,42,24); pennello(c,'#f4ead6'); ell(c,-34,-46,22,20); pennello(c,'#f4ead6'); ell(c,-22,-48,9,17,'#a8662c'); ell(c,-54,-42,5,5,'#1c1410'); ell(c,-40,-50,3.5,4,'#1c1410')
    for q in(-18,28): linea(c,[(q,-8),(q,6)],10,'#e6d8bc')
    c.restore()
NX,NY=256,1330
def nobile(c,t,posa,um,fuori):
    """il signore in verde che si sporge dalla cornice"""
    x=lerp(FX+190,NX,fuori); y=lerp(FY+690,FY+FH+20,fuori); s=lerp(1.5,2.0,fuori); c.save(); c.translate(x,y); c.scale(s,s)
    if um=='d': c.rotate(-.06)
    sv,oro='#2f8f62','#e8c25a'
    def braccio(q,g,m,d=False):
        linea(c,[(q*50,-104),g,g,m],42,_sc(sv,.72)); linea(c,[(q*50,-104),g,g,m],34,sv); ell(c,*m,17,17,'#e9b48c')
        if d: linea(c,[m,(m[0]+q*36,m[1]-2)],10,'#e9b48c')
    w=math.sin(t*13)*16
    if posa=='sbraccia': braccio(-1,(-96,-150),(-84+w,-236)); braccio(1,(96,-150),(84+w,-236))
    elif posa=='indica': braccio(1,(104,-116),(168,-136),True)
    elif posa=='mani': braccio(-1,(-92,-76),(-40,-52)); braccio(1,(92,-76),(40,-52))
    c.move_to(-84,20); c.curve_to(-92,-90,-58,-132,-20,-136); c.line_to(20,-136); c.curve_to(58,-132,92,-90,84,20); c.close_path(); pennello(c,sv)
    for k in(-44,0,44): linea(c,[(k*.5,-122),(k,16)],6,oro)
    ell(c,0,-132,44,17); pennello(c,'#fff6e2')
    if posa=='posa': braccio(-1,(-98,-70),(-58,-28)); linea(c,[(50,-104),(96,-70),(96,-70),(20,-62)],42,_sc(sv,.72)); linea(c,[(50,-104),(96,-70),(96,-70),(20,-62)],34,sv); ell(c,18,-62,17,17,'#e9b48c')
    c.save(); c.translate(0,-176); c.scale(1.12,1.12); testa(c,0,0,'#e9b48c',2,t,um,0,'b',True,False); c.restore(); c.restore()
def cornice(c,z=0):
    x,y,w,h=FX,FY,FW,FH; ombra(c,540,y+h+50,620,40)
    for d,a,b in((44,'#7a5420','#d9a441'),(32,'#f7dc8c','#b9812c'),(12,'#8a6126','#f0c866')):
        rr(c,x-d,y-d,w+2*d,h+2*d,6); c.new_sub_path(); c.rectangle(x,y,w,h); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); lg(c,x,y-d,x+w,y+h+d,(0,b),(.5,a),(1,b)); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
    for k in range(27): ell(c,x+k*w/26,y-22,8,6,'#fbe6a6'); ell(c,x+k*w/26,y+h+22,8,6,'#e2b85a')
def telefono(c,x,y,s,r,dietro=True,flash=0,schermo=None):
    c.save(); c.translate(x,y); c.rotate(r); c.scale(s,s); rr(c,-56,-104,112,208,20); col(c,'#0b0f18'); c.fill(); rr(c,-52,-100,104,200,17)
    if dietro: lg(c,-50,-100,50,100,(0,'#59647c'),(1,'#2a3144')); c.fill(); rr(c,-42,-90,40,64,14); col(c,'#1a2030'); c.fill(); ell(c,-22,-74,11,11,'#070a10'); ell(c,-22,-46,11,11,'#070a10'); ell(c,-25,-77,3,3,'#9fc4ff'); ell(c,14,-78,6,6,'#fff6d8')
    else: col(c,'#cfd8e6'); c.fill(); c.save(); rr(c,-52,-100,104,200,17); c.clip(); schermo(); c.restore()
    c.restore()
    if flash>0: c.save(); c.translate(x+14*s,y-78*s); rg(c,0,0,260*s,(0,'#ffffffee'),(.25,'#ffffff88'),(1,'#ffffff00')); c.arc(0,0,260*s,0,7); c.set_operator(C.OPERATOR_OVER); c.fill(); c.restore()
FOLLA=[(120,1560,1.05,0),(700,1530,1.0,1),(930,1590,1.1,2),(330,1640,1.12,3),(560,1690,1.2,4),(800,1740,1.25,5),(130,1790,1.3,6)]
VK=['#26345c','#3b2f5c','#1f4a5a','#4a2f4a','#2f3f6a','#24506a','#352c58']
def turista(c,x,y,s,i,t,fronte=True,fel=True,muta=False):
    sk=['#e8b48e','#8a5a3c','#f0c8a6','#b9825a','#e2a87e','#6f452c','#edc09a'][i%7]; hk=['#2b1c14','#33241d','#c98f3c','#4a2c1a','#6a3520','#0f0c0c','#8a3f1f'][i%7]
    c.save(); c.translate(x,y+math.sin(t*2.4+i)*4); c.scale(s,s)
    c.move_to(-120,330); c.curve_to(-126,120,-84,86,-30,80); c.line_to(30,80); c.curve_to(84,86,126,120,120,330); c.close_path(); lg(c,-100,80,110,300,(0,_sc(VK[i%7],1.5)),(1,VK[i%7])); c.fill()
    rr(c,-22,40,44,60,16); col(c,_sc(sk,.75)); c.fill()
    lungo=i in(1,2,4,6)
    if fronte and lungo: rr(c,-74,-70,148,170,60); col(c,_sc(hk,.8)); c.fill()
    ell(c,0,0,60,70); lg(c,-60,-60,60,60,(0,_sc(sk,1.1)),(1,_sc(sk,.74))); c.fill()
    if fronte:
        c.move_to(-62,0); c.curve_to(-70,-104,70,-104,62,0); c.curve_to(40,-48,-40,-48,-62,0); c.close_path(); col(c,hk); c.fill()
        if i==4:
            for q in(-1,1):
                for k in(0,1): linea(c,[(q*(66+k*5),-20),(q*(70+k*4),20),(q*(68+k*4),50),(q*(64+k*4),82)],4,'#a8694a',.7)
            linea(c,[(4,-76),(-22,-60),(-40,-46),(-52,-26)],4,'#a8694a',.8); rr(c,12,-72,30,14,7); col(c,'#e0435c'); c.fill()
        if not fel:
            for q in(-1,1): linea(c,[(q*10,-22),(q*34,-32)],7,INK)
        for q in(-1,1):
            if fel: c.new_path(); c.arc(q*23,0,10,math.pi*1.1,math.pi*1.9); c.set_line_width(6); col(c,INK); c.stroke()
            else: ell(c,q*23,-4,9,10,INK)
        if fel: c.new_path(); c.arc(0,22,20,.1,math.pi-.1); c.close_path(); col(c,'#7a1f2b'); c.fill()
        elif muta: ell(c,0,34,8,9,'#7a1f2b')
        else: linea(c,[(-10,34),(10,34)],5,'#7a1f2b')
    else:
        if lungo: rr(c,-72,-78,144,180,64); lg(c,-70,-70,70,90,(0,_sc(hk,1.5)),(1,_sc(hk,.8))); c.fill()
        else: ell(c,0,-10,63,68); lg(c,-60,-70,60,50,(0,_sc(hk,1.7)),(1,hk)); c.fill()
    c.restore()
def sala(c,t,k=0):
    lg(c,0,0,0,1500,(0,'#16233f'),(1,'#2a3f66')); c.paint(); lg(c,540,0,540,900,(0,'#ffe9b033'),(1,'#ffe9b000')); c.move_to(200,0); c.line_to(880,0); c.line_to(1180,1300); c.line_to(-100,1300); c.close_path(); c.fill()
    lg(c,0,1390,0,1920,(0,'#8a5f3a'),(1,'#3a2616')); c.rectangle(0,1390,1080,530); c.fill(); c.rectangle(0,1374,1080,18); col(c,'#0f1930'); c.fill()
_AR=None
def scena_quadro(c,t):
    global _AR
    i=max(j for j,s in enumerate(B) if t>=s-1e-6); e=t-B[i]
    sala(c,t)
    if _AR is None: _AR=C.ImageSurface(C.FORMAT_RGB24,FW,FH); architettura(C.Context(_AR))
    um={0:'u',2:'u',3:'g',4:'g',5:'a',6:'d',7:'d'}[i]; br={0:.7,2:.35,3:0,4:0}.get(i,0.)
    if i==5: um='n' if e<.35 else 'a'
    if i==6: um='a' if e<1.25 else 'd'
    if i==6 and e<.0: um='a'
    ola=(lambda x:0.) if i!=3 else (lambda x: max(0,math.sin(cl((e-.45-x/FW*.55)/.55)*math.pi))+max(0,math.sin(cl((e-1.45-(1-x/FW)*.55)/.55)*math.pi)))
    giu=ease((t-B[6]-1.25)/.3) if i>=6 else 0
    c.save(); c.translate(FX,FY); c.rectangle(0,0,FW,FH); c.clip(); c.set_source_surface(_AR,0,0); c.paint()
    tt=t if um!='a' else 0; suona=1. if i==4 else 0.
    gente(c,tt,um,br,ola,0,None,giu); musici(c,tt,um,suona,0); cagnolino(c,870,676,t,giu>.5 or um=='a')
    rg(c,FW/2,FH*.45,FW*.72,(0,'#00000000'),(.7,'#1a0d0400'),(1,'#1a0d0499')); c.rectangle(0,0,FW,FH); c.fill()
    c.save(); c.scale(2,2); c.set_source_surface(GRANA,0,0); c.paint_with_alpha(.055); c.restore()
    c.restore(); cornice(c)
    fu=1.
    posa={0:'sbraccia',2:'mani',3:'sbraccia',4:'mani',5:'posa',6:'posa' if e<1.25 else 'mani',7:'indica'}[i]
    if i==5 and e<.35: posa='mani'
    nobile(c,tt,posa,um,fu)
    if i==4:
        for n in range(7):
            u=(e*.7+n/7)%1; x=760+math.sin(n*2.3)*120+u*60; y=1150-u*520; a=math.sin(u*math.pi); c.save(); c.translate(x,y); c.rotate(math.sin(t*4+n)*.3); c.scale(1.5,1.5); ell(c,-12,20,13,10,'#ffd98a',a); linea(c,[(0,18),(0,-30),(20,-22)],6,'#ffd98a',a); c.restore()
    # folla davanti
    if i>=5: c.save(); c.translate(575,1600); rg(c,0,0,520,(0,'#ffe9b0cc'),(1,'#ffe9b000')); c.rectangle(-600,-206,1200,600); c.fill(); c.restore()
    G=4      # la signora che si gira
    for n,(x,y,s,k) in enumerate(FOLLA):
        gir=k==G and i in(5,6,7)
        if gir: continue
        else: turista(c,x,y,s,k,t,True,not(k==1 and i==4 and e>1.3))
    if 1:
        for n,(x,y,s,k) in enumerate(FOLLA):
            if k in(G,1,3) and i>=5: continue
            f=(t*1.55+n*.37)%1.9; telefono(c,x+(-86 if n%2 else 86),y+(84 if n<3 else 30),s*.92,(-.10 if n%2 else .10),True,max(0,1-f/.16) if f<.16 and i!=5 else 0)
def signora(c,t,i,e):
    x,y=575,1640
    if i==7 and e>1.6: turista(c,x,y,1.4,4,t,True,True); telefono(c,x+110,y+60,1.1,.1); return
    g=1 if i!=5 else ease(e/.3); c.save(); c.translate(x,y); c.restore()
    c.save(); c.translate(x,0); c.scale(max(.12,abs(math.cos(math.pi*g))),1); c.translate(-x,0); turista(c,x,y,1.4,4,t*.3,g<.5,False)
    if g>=.5:
        for k in(-3,-2,-1,1,2,3): linea(c,[(x+k*8,y-92),(x+k*27,y-60),(x+k*30,y+40),(x+k*25,y+118)],5,'#a8694a',.6)
        rr(c,x-46,y+44,92,26,13); col(c,'#e0435c'); c.fill()
    c.restore()
def lisa(c,x,y,s,t,sm=1,occ=0):
    """caricatura nostra della signora più fotografata del mondo"""
    c.save(); c.translate(x,y); c.scale(s,s); c.rectangle(-60,-84,120,168); c.clip(); lg(c,0,-84,0,84,(0,'#9db07e'),(.45,'#c2b277'),(1,'#5d5a34')); c.paint()
    c.move_to(-60,0); c.curve_to(-40,-26,-30,10,-10,-10); c.line_to(60,-24); c.line_to(60,84); c.line_to(-60,84); c.close_path(); col(c,'#6f7a4a'); c.fill(); linea(c,[(30,10),(44,-4),(34,-14),(52,-24)],5,'#d8c98f')
    c.move_to(-36,40); c.curve_to(-44,-76,44,-76,36,40); c.close_path(); col(c,'#33231a'); c.fill(); c.move_to(-54,84); c.curve_to(-50,24,-20,22,0,22); c.curve_to(20,22,50,24,54,84); c.close_path(); lg(c,-50,20,50,84,(0,'#4d4a2c'),(1,'#2a2417')); c.fill()
    ell(c,0,26,20,15,'#e6bd86'); ell(c,0,-14,23,30); lg(c,-20,-40,24,20,(0,'#f4d29c'),(1,'#c99459')); c.fill()
    for q in(-1,1):
        if occ and q==1: linea(c,[(5,-18),(14,-18)],2.4,'#33231a'); continue
        ell(c,q*9,-18,5,3.4,'#fff6e0'); ell(c,q*9+1,-18,2.6,3,'#33231a')
    linea(c,[(0,-14),(2,-5),(-2,-4)],1.6,'#a8703c'); linea(c,[(-8,3),(-3,6*sm),(4,6*sm),(10,1)],2.4,'#8a3f2a'); ell(c,0,70,30,9,'#e6bd86'); c.restore()
def scena_lisa(c,t):
    e=t-B[1]; sala(c,t); z=1+.05*ease(e/2.4); c.save(); c.translate(540,820); c.scale(z,z); c.translate(-540,-820)
    c.save(); c.translate(540,860); rg(c,0,0,430,(0,'#ffe9b066'),(1,'#ffe9b000')); c.arc(0,0,430,0,7); c.fill(); c.restore()
    x,y,s=540,850,1.55; w,h=60*s,84*s
    for d,k in((26,'#8a6126'),(18,'#f0c866'),(6,'#6b4a1c')): c.rectangle(x-w-d,y-h-d,2*(w+d),2*(h+d)); col(c,k); c.fill()
    lisa(c,x,y,s,t,1,1.35<e<1.75); c.restore()
    for n,(X,Y,S,k) in enumerate(FOLLA): turista(c,1080-X,Y-10,S,k,t,False)
    for n,(X,Y,S,k) in enumerate(FOLLA):
        X=1080-X; px,py=X+(80 if n%2 else -80),Y-150; linea(c,[(X+(70 if n%2 else -70),Y+170),(px+(20 if n%2 else -20),py+60)],40*S,_sc(VK[k],1.25))
        telefono(c,px,py,S*.95,(.06 if n%2 else -.06),False,0,lambda: lisa(c,0,0,1.15,t))
        f=(t*1.5+n*.41)%1.7
        if f<.13: c.save(); c.translate(px,py-90); rg(c,0,0,240,(0,'#ffffffcc'),(1,'#ffffff00')); c.arc(0,0,240,0,7); c.fill(); c.restore()
def draw(c,t,W,H):
    i=max(j for j,s in enumerate(B) if t>=s-1e-6); e=t-B[i]
    c.save(); sw=0
    for b in(B[1],B[2]): sw+= math.exp(-((t-b)/.07)**2)*160
    c.translate(sw,0)
    if i==5: z=1+.10*ease(e/2.6); c.translate(540,1150); c.scale(z,z); c.translate(-540,-1150)
    if i==6 and e<1.3: c.translate(540,1150); c.scale(1.10,1.10); c.translate(-540,-1150)
    (scena_lisa if i==1 else scena_quadro)(c,t)
    if i>=5: signora(c,t,i,e)
    c.restore()
    if sw>4: col(c,'#0b1220',min(.75,sw/190)); c.paint()
    firma(c,W,70,118); Y='#ffd23f'; p=back(e/.22); N=(300,870)
    if i==0: scritta(c,['NESSUNO','SI GIRA'],300,118,1,['#ffffff',Y]); fumetto(c,['EHI!','SIAMO QUI!'],690,560,(330,850),back((t+.3)/.25),66)
    if i==1: scritta(c,['GUARDANO','TUTTI LEI'],330,112,p,['#ffffff',Y])
    if i==2: fumetto(c,['Ma siamo il quadro','PIÙ GRANDE','del Louvre!'],560,378,(330,860),p,64,ks=[INK,'#c3172d',INK])
    if i==3: fumetto(c,['Siamo in 130!','Facciamo la OLA!'],560,370,(330,860),p,68,ks=['#c3172d',INK])
    if i==4: fumetto(c,['MUSICA!','Più forte!'],540,370,(330,860),p,76,ks=['#c3172d',INK]); 
    if i==4 and e>1.45: fumetto(c,['Shhh!'],800,1350,(720,1452),back((e-1.45)/.2),60)
    if i==5 and e>.5: fumetto(c,['Si è girata…','Fermi. Sorridete.'],560,360,(330,820),back((e-.5)/.25),66)
    if i==6: 
        if e>.25: fumetto(c,['Scusate…','IL BAGNO?'],700,1370,(600,1530),back((e-.25)/.22),72,ks=[INK,'#c3172d'])
    if i==7:
        fumetto(c,['In fondo a destra.'],560,390,(330,860),p,66)
        if e>1.5: scritta(c,['«Le nozze di Cana»: è di fronte','alla Gioconda. Giratevi!'],1376,56,back((e-1.5)/.25),['#ffffff',Y],x=505)
def vol(t):
    v=np.ones_like(t); v[(t>B[4])&(t<B[5])]=1.9; v[(t>=B[5])&(t<B[7]+.2)]=0.; v[t>=B[7]+.2]=.8; return v
eff=[(0,'oh'),(.35,'scatto'),(.8,'scatto'),(1.3,'scatto'),(1.9,'scatto'),(B[1]-.12,'whoosh')]+[(B[1]+.3+k*.31,'scatto') for k in range(7)]+[(B[1]+1.35,'ding'),(B[2]-.12,'whoosh'),(B[2],'pop'),(B[3],'pop'),(B[3]+.45,'whoosh'),(B[3]+1.45,'whoosh'),(B[3]+.6,'oh'),(B[4],'tromba'),(B[4]+.9,'tromba'),(B[4]+1.45,'tick'),(B[5],'thud'),(B[5]+.5,'pop'),(B[6]+.25,'pop'),(B[6]+1.3,'triste'),(B[7],'pop'),(B[7]+1.5,'ding')]
if __name__=='__main__': fai('cana',draw,DUR,eff,'Little Samba.mp3',8,[0,3.8,6.5,9.4,12.7,15.5,18,19,22.3],vol)
