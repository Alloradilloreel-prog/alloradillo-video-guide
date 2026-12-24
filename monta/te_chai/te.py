from base import *
import json, cv2
from te_k import RIGHE
from serie import Racconto
import os
vo=Racconto(RIGHE,v=1.10,gap=.20,coda=1.1); S=vo.seg; G=vo.gruppi()
SEA,LAND,BORD,TE,CH,INK='#10213f','#33486e','#10213f','#f28c3a','#35b98a','#0b1426'
# ---- mappa (Robinson semplificata -> equirettangolare compressa)
A=json.load(open(os.environ['ATLANTE'])); sx,sy=A['transform']['scale']; tx,ty=A['transform']['translate']; ARC=[]
for a in A['arcs']:
    x=y=0; r=[]
    for d in a: x+=d[0]; y+=d[1]; r.append((x*sx+tx,y*sy+ty))
    ARC.append(r)
def pr(lo,la):   # Miller, 1 unita = 1 grado
    la=max(-60,min(84,la)); return lo,-math.degrees(1.25*math.log(math.tan(math.pi/4+.4*math.radians(la))))
def ring(ids):
    r=[]
    for i in ids:
        q=ARC[i] if i>=0 else ARC[~i][::-1]; r+=q[1:] if r else q
    return r
PA={}
for g in A['objects']['countries']['geometries']:
    n=g['properties']['name']; P=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]
    for poly in P:
        r=ring(poly[0])
        if n=='Russia': r=[(x+360 if x<-100 else x,y) for x,y in r]      # oltre l'antimeridiano: senza questo la Russia spariva
        pts=[pr(*p) for p in r]; xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
        if max(xs)-min(xs)>300: continue
        ar=(max(xs)-min(xs))*(max(ys)-min(ys))
        if ar<.12 or n=='Antarctica' or (n!='Greenland' and min(p[1] for p in r)>70.4): continue
        o=[pts[0]]; tol=.05 if ar<900 else .1
        for p in pts[1:]:
            if abs(p[0]-o[-1][0])+abs(p[1]-o[-1][1])>tol: o.append(p)
        lon=sum(xs)/len(xs); nn=n
        if n=='France' and lon<-20: nn='Fr'
        PA.setdefault(nn,[]).append((o,min(xs),min(ys),max(xs),max(ys)))
te="Italy France Spain Germany Netherlands Belgium Luxembourg Switzerland Austria|United Kingdom|Ireland Denmark Sweden Norway Finland Iceland Hungary Estonia Latvia|United States of America|Canada Mexico Guatemala Honduras Nicaragua|Costa Rica|Panama Cuba|Dominican Rep.|El Salvador|Puerto Rico|Jamaica Colombia Venezuela Ecuador Peru Bolivia Chile Argentina Paraguay Uruguay Guyana Suriname Australia|New Zealand|South Africa|Indonesia Malaysia|Sri Lanka|Israel Armenia Greenland"
ch="Portugal Brazil China Russia Ukraine Turkey Iran Iraq Syria Jordan|Saudi Arabia|Yemen Oman|United Arab Emirates|Egypt Libya Sudan Qatar Kuwait Lebanon Afghanistan Pakistan India Nepal Bhutan Bangladesh Kazakhstan Uzbekistan Turkmenistan Kyrgyzstan Tajikistan Mongolia Japan|South Korea|North Korea|Vietnam Thailand Laos Greece Albania Macedonia Bulgaria Romania Moldova Serbia Kosovo Montenegro|Bosnia and Herz.|Croatia Slovenia Slovakia Czechia Georgia Azerbaijan Ethiopia Eritrea Somalia Somaliland Kenya Tanzania Taiwan Philippines"
def li(s):
    r=[]
    for k in s.split('|'): r+= [k] if k in PA else k.split(' ')
    return r
GR={}
for l,v in((li(te),'t'),(li(ch),'c')):
    for k in l:
        if k in PA: GR[k]=v
        else: print('manca',k)
def cen(k): 
    b=max(PA[k],key=lambda q:(q[3]-q[1])*(q[4]-q[2])); return (b[1]+b[3])/2,(b[2]+b[4])/2
CEN={k:cen(k) for k in PA}
CT=pr(108,34); XM=pr(118.1,24.5); MA=pr(113.5,22.2)
def curva(ps,n=26):
    q=[pr(*p) for p in ps]; q=[q[0]]+q+[q[-1]]; r=[]
    for i in range(1,len(q)-2):
        for j in range(n):
            u=j/n; a,b,d,e=q[i-1:i+3]; r.append(tuple(.5*(2*b[k]+(d[k]-a[k])*u+(2*a[k]-5*b[k]+4*d[k]-e[k])*u*u+(3*b[k]-a[k]-3*d[k]+e[k])*u**3) for k in(0,1)))
    r.append(q[-1]); return r
TERRA1=curva([(108.9,34.3),(94,40),(76,39.5),(65,38),(51.4,35.7)]); TERRA2=curva([(51.4,35.7),(41,39),(29,41)]); TERRA3=curva([(108.9,34.3),(106,48),(85,54),(60,56),(37.6,55.7)])
_m=[(98,4),(88,3),(70,-8),(50,-24),(32,-35),(18,-36.5),(5,-25),(-12,-5),(-21,12),(-18,30)]
MARE=curva([(118.1,24.5),(113,14),(107,2),(106.8,-5.5),(98,-9),(80,-14)]+_m[3:]+[(-11,44),(-5,49),(2,51.3),(4.6,52.6)])
PORT=curva([(113.5,22.2),(110,12),(104.5,1.5),(96,5),(80,3),(62,-8)]+_m[3:]+[(-13,37),(-9.4,38.6)])
def acceso(k,t):
    """0..1 quanto il paese è colorato al tempo t"""
    g=GR.get(k)
    if not g: return 0
    x,y=CEN[k]; i=max(j for j,s in enumerate(S) if t>=s[0]); e=t-S[i][0]; d=(S[i+1][0] if i<len(S)-1 else vo.dur)-S[i][0]
    r=math.hypot(x-CT[0],y-CT[1])
    if i==0: return 1
    if i==1: return 1
    if i==2: return 1-ease(e/.4) if k!='China' else 1
    if i==3:
        if k=='China': return 1
        if g=='t': return 0
        if k in('Portugal','Brazil'): return 0
        return ease((e-d*.42-(r/75)*d*.45)/.3)
    if i==4:
        if g=='c': return 0 if k in('Portugal','Brazil') else 1
        ord={'Netherlands':.70,'Belgium':.74,'United Kingdom':.76,'France':.79,'Germany':.80,'Spain':.86,'Switzerland':.88,'Italy':.9}
        if k in('Indonesia','Malaysia'): return ease((e-d*.38)/.3)
        return ease((e-d*ord.get(k,.93))/.25)
    if i==5: return ease((e-d*.47)/.25) if k in('Portugal','Brazil') else 1
    return 1
def camera(t,H_):
    i=max(j for j,s in enumerate(S) if t>=s[0]); e=t-S[i][0]; d=(S[i+1][0] if i<len(S)-1 else vo.dur)-S[i][0]
    M=(48,-30,9.0*KZ) ; EU=(60,-37,9.3*KZ)
    CI=(107,-34,24*KZ); FU=(116,-24,38*KZ); NL_=(8,-49,27*KZ); IB=(-2,-41,34*KZ); MO=(28,-8,5.6*KZ)
    def L(a,b,q): q=ease(q); z=math.exp(lerp(math.log(a[2]),math.log(b[2]),q)); return lerp(a[0],b[0],q),lerp(a[1],b[1],q),z
    if i==0: return L(MO,(35,-22,6.8*KZ),e/d)
    if i==1: return L((35,-22,6.8*KZ),EU,e/d)
    if i==2: return L(EU,CI,e/.9)
    if i==3: return L(CI,(64,-43,11.0*KZ),(e-d*.38)/(d*.3))
    if i==4:
        if e<d*.36: return L((64,-43,11.0*KZ),FU,e/.7)
        return L(FU,(44,-12,7.0*KZ),(e-d*.36)/.7) if e<d*.62 else L((44,-12,7.0*KZ),NL_,(e-d*.62)/.7)
    if i==5: return L(NL_,IB,e/.6) if e<d*.70 else L(IB,(44,-10,6.8*KZ),(e-d*.70)/.7) 
    if i==6: return L((44,-10,6.8*KZ),(50,-18,6.6*KZ),e/d)
    return L((50,-18,6.6*KZ),MO,e/d)
KZ=1.
def draw(c,t,W,H):
    global KZ
    wide=W>H; KZ=1.0 if not wide else .92
    i=max(j for j,s in enumerate(S) if t>=s[0]); a,b,_=S[i]; e=t-a; d=(S[i+1][0] if i<len(S)-1 else vo.dur)-a
    cx,cy,z=camera(t,H); ox,oy=(540,830) if not wide else (720,560)
    if wide: z*=1.15
    col(c,SEA); c.paint()
    X=lambda p:(ox+(p[0]-cx)*z,oy+(p[1]-cy)*z)
    # onde leggere
    col(c,'#1a3059'); c.set_line_width(3)
    for k in range(-90,90,15):
        y=oy+(k-cy)*z
        if 0<y<H: c.move_to(0,y); c.line_to(W,y)
    for k in range(-210,240,15):
        x=ox+(k-cx)*z
        if 0<x<W: c.move_to(x,0); c.line_to(x,H)
    c.stroke(); c.set_line_join(C.LINE_JOIN_ROUND)
    for k,ps in PA.items():
        p=acceso(k,t); g=GR.get(k); base=rgb(LAND); tg=rgb(TE if g=='t' else CH); q=tuple(lerp(base[j],tg[j],p) for j in range(3)); any_=False
        for o,x0,y0,x1,y1 in ps:
            if ox+(x1-cx)*z<0 or ox+(x0-cx)*z>W or oy+(y1-cy)*z<0 or oy+(y0-cy)*z>H: continue
            st=1 if z>9 else 2; c.move_to(*X(o[0])); any_=True
            for u in o[1::st]: c.line_to(ox+(u[0]-cx)*z,oy+(u[1]-cy)*z)
            c.close_path()
        if any_: col(c,q); c.fill_preserve(); col(c,BORD); c.set_line_width(cl(z*.12,1.2,4)); c.stroke()
    def rotta(ps,p,k,nave=None):
        if p<=0: return
        n=max(2,int(len(ps)*cl(p))); c.move_to(*X(ps[0])); [c.line_to(*X(q)) for q in ps[1:n]]
        c.set_line_cap(C.LINE_CAP_ROUND); col(c,'#ffffff'); c.set_line_width(15); c.stroke_preserve(); c.set_dash([26,20]); col(c,k); c.set_line_width(8); c.stroke(); c.set_dash([])
        x,y=X(ps[n-1]); 
        if nave=='n': barca(c,x,y,k,t)
        elif nave=='c': cammello(c,x,y,k,t)
    if i==3: rotta(TERRA1,(e-d*.42)/(d*.3),CH,'c' if e<d*.72 else None); rotta(TERRA2,(e-d*.72)/(d*.15),CH,'c' if e>=d*.72 else None); rotta(TERRA3,(e-d*.55)/(d*.35),CH,'c')
    if i==4: rotta(MARE,(e-d*.36)/(d*.34),TE,'n')
    if i==5 and e>d*.76: rotta(PORT,(e-d*.76)/(d*.2),CH,'n')
    if i==6:
        rotta(TERRA1,e/(d*.4),CH); rotta(TERRA2,(e-d*.3)/(d*.15),CH); rotta(TERRA3,e/(d*.45),CH,'c'); rotta(MARE,(e-d*.5)/(d*.4),TE,'n')
    def carta(x,y,s,k,p=1.,sz=60,sub=None):
        if p<=0: return
        c.save(); c.translate(x,y); c.scale(p,p); font(c,'Inter ExtraBold',sz); w=wid(c,s)+sz*.9
        col(c,'#ffffff'); rr(c,-w/2,-sz*.75,w,sz*1.4,sz*.35); c.fill_preserve(); col(c,k); c.set_line_width(sz*.13); c.stroke(); txt(c,s,0,sz*.32,sz,k); c.restore()
    ux,uy=(540,0) if not wide else (1500,40)
    if i==0:
        tazza(c,540,1190,t)
        txt(c,'COME CHIAMI',ux,190+uy,92 if not wide else 74,st=INK,sw=24); txt(c,'IL TÈ?',ux,345+uy,140 if not wide else 110,'#ffd98a',st=INK,sw=30)
    elif not wide: firma(c,W,60,180)
    else: firma(c,W,60,40)
    if i==1:
        N=[((12,43),'tè',TE),((-2,53),'tea',TE),((2,46),'thé',TE),((10,51),'Tee',TE),((37,56),'чай',CH),((33,39),'çay',CH),((54,33),'chāy',CH),((104,34),'chá',CH),((78,22),'chāy',CH),((117,-2),'teh',TE)]
        vis=[0,4,5,6,7,8,9] if 1 else range(10)
        for n,j in enumerate(vis): q=N[j]; x,y=X(pr(*q[0])); carta(cl(x,90,W-215),y,q[1],q[2],back((e-.25-n*.17)/.25),56)
    if i==2:
        p=back((e-.55)/.35)
        if p>0:
            x,y=(540,820) if not wide else (720,540); c.save(); c.translate(x,y); c.scale(p,p); col(c,'#fff7e6'); rr(c,-210,-230,420,440,40); c.fill_preserve(); col(c,'#c8313e'); c.set_line_width(16); c.stroke(); font(c,'Noto Serif CJK SC',330); w=wid(c,'茶'); txt(c,'茶',0,115,330,'#c8313e',f='Noto Serif CJK SC'); c.restore()
    if i==3 and e<d*.45: x,y=X(CT); carta(x,y-40,'chá',CH,back((e-.1)/.3),96)
    if i==3 and e>d*.42:
        for (lo,la,s,q) in((58,27,'Persia: chāy',.70),(36,47,'Turchia: çay',.83),(50,66,'Russia: чай',.90)):
            x,y=X(pr(lo,la)); carta(cl(x,250,W-250),y-(6 if 'P' in s else 0),s,CH,back((e-d*q)/.25),46)
    if i==4 and e<d*.36: x,y=X(XM); carta(x,y-90,'tê',TE,back((e-.5)/.3),96); c.arc(x,y,16+6*math.sin(t*9),0,7); col(c,'#ffffff'); c.fill_preserve(); col(c,TE); c.set_line_width(8); c.stroke(); (txt(c,'Fujian',x,y+88,50,st=INK,sw=14) if e>.6 else None)
    if i==4 and e>d*.66:
        for (lo,la,s,q) in((9.5,56.6,'thee',.70),(2,47,'thé',.79),(12.5,42.5,'tè',.9)): x,y=X(pr(lo,la)); carta(x,y,s,TE,back((e-d*q)/.22),68)
    if i==5:
        if e<d*.70: x,y=X(pr(-8.2,39.5)); carta(x-190,y,'?',INK,back((e-d*.18)/.3),92) if e<d*.47 else carta(x-190,y,'chá',CH,back((e-d*.47)/.25),92); (c.save(),c.translate(x,y),c.scale(1,1.45),c.arc(0,0,92+5*math.sin(t*8),0,7),c.restore(),col(c,'#ffffff'),c.set_line_width(12),c.stroke())
        elif e>d*.84: x,y=X(MA); carta(cl(x,200,750),y-80,'Macao: chá',CH,back((e-d*.86)/.25),54)
    if i==6:
        x,y=X(pr(85,62)); carta(700,y-40,'A PIEDI = CHAI',CH,back((e-.2)/.3),54); x,y=X(pr(55,-30)); carta(x,y+125,'IN NAVE = TÈ',TE,back((e-d*.5)/.3),54); (carta(x,y+225,'(Portogallo a parte!)',CH,back((e-d*.72)/.3),36), titolo2(c,back((e-d*.80)/.25)) if e>d*.80 else None)
    if i==7:
        carta(300 if not wide else 480,1260 if not wide else 960,'tè',TE,back(e/.25),84); carta(760 if not wide else 920,1260 if not wide else 960,'chai',CH,back((e-.15)/.25),84)
    if i==1: txt(c,'lingua più diffusa per Paese · in blu: altre parole o dati misti',520,1345,28,'#e6edfb',f='Inter',st=INK,sw=8)
    if wide: g=C.LinearGradient(1150,0,1400,0); g.add_color_stop_rgba(0,.04,.08,.15,0); g.add_color_stop_rgba(1,.04,.08,.15,.0); 
    captions(c,G,t,520 if not wide else 1540,1500 if not wide else 760,76 if not wide else 70,900 if not wide else 640,'#ffd98a',{'tè','chai','chá','cina','portogallo','macao','nave','piedi','fujian','olandesi'})
def titolo2(c,p):
    c.save(); c.translate(520,325); c.scale(p,p); txt(c,'E TU COME LO CHIAMI?',0,0,78,'#ffd98a',st=INK,sw=24); c.restore()
def tazza(c,x,y,t):
    """tazza grande: dal vapore escono i nomi del tè"""
    e2=ease((t-2.86)/.24); c.save(); c.translate(x,y+900*e2); s=1.18+.03*math.sin(t*3); 
    N=[('tè',TE,-235,-330),('chai',CH,235,-350),('tea',TE,-20,-500),('çay',CH,-300,-540),('Tee',TE,300,-570)]
    for q in(-1,0,1):
        c.move_to(q*95,-150)
        for k in range(1,15): c.line_to(q*95+34*math.sin(t*4+k*.62+q*2)*(k/14),-150-k*20)
        c.set_line_cap(C.LINE_CAP_ROUND); col(c,'#ffffff',.55); c.set_line_width(24); c.stroke()
    for n,(w,k,dx,dy) in enumerate(N):
        p=1 if n<2 else back((t-.35-(n-2)*.45)/.28)
        if p<=.03: continue
        c.save(); c.translate(dx,dy+12*math.sin(t*3+n)); c.rotate(.06*math.sin(t*2+n)); c.scale(p,p); font(c,'Inter ExtraBold',92); ww=wid(c,w)+76
        col(c,'#ffffff'); rr(c,-ww/2,-72,ww,136,34); c.fill_preserve(); col(c,k); c.set_line_width(13); c.stroke(); txt(c,w,0,30,92,k); c.restore()
    c.scale(s,s)
    c.save(); c.translate(0,150); c.scale(1,.2); c.arc(0,0,290,0,7); c.restore(); col(c,'#f4ead6'); c.fill_preserve(); col(c,INK); c.set_line_width(12); c.stroke()
    c.arc(205,-20,72,-1.5,1.7); col(c,INK); c.set_line_width(54); c.stroke(); c.arc(205,-20,72,-1.5,1.7); col(c,'#fff7e6'); c.set_line_width(30); c.stroke()
    c.move_to(-215,-120); c.curve_to(-205,40,-130,150,-70,155); c.line_to(70,155); c.curve_to(130,150,205,40,215,-120); c.close_path()
    g=C.LinearGradient(-215,0,215,0); g.add_color_stop_rgb(0,1,.98,.93); g.add_color_stop_rgb(.6,1,.95,.86); g.add_color_stop_rgb(1,.86,.77,.64); c.set_source(g); c.fill_preserve(); col(c,INK); c.set_line_width(13); c.stroke()
    txt(c,'茶',0,86,170,'#c8313e',f='Noto Serif CJK SC')
    c.save(); c.translate(0,-120); c.scale(1,.24); c.arc(0,0,215,0,7); c.restore(); col(c,'#fff7e6'); c.fill_preserve(); col(c,INK); c.set_line_width(12); c.stroke()
    c.save(); c.translate(0,-114); c.scale(1,.21); c.arc(0,0,186,0,7); c.restore(); col(c,'#b5602a'); c.fill(); c.restore()
def barca(c,x,y,k,t):
    c.save(); c.translate(x,y+math.sin(t*6)*4); c.scale(1.25,1.25); c.move_to(-46,4); c.line_to(46,4); c.line_to(30,30); c.line_to(-32,30); c.close_path(); col(c,'#7a4a2b'); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke()
    c.move_to(0,2); c.line_to(0,-62); c.stroke(); c.move_to(5,-58); c.curve_to(48,-40,46,-18,5,-8); c.close_path(); col(c,'#fff7e6'); c.fill_preserve(); col(c,INK); c.stroke(); c.move_to(-5,-52); c.curve_to(-36,-36,-34,-18,-5,-10); c.close_path(); col(c,k); c.fill_preserve(); col(c,INK); c.stroke(); c.restore()
def cammello(c,x,y,k,t):
    c.save(); c.translate(x,y-16); c.scale(-1.15,1.15); col(c,'#e0b063')
    def via():
        c.move_to(-40,10); c.curve_to(-38,-14,-30,-34,-20,-34); c.curve_to(-10,-34,-8,-16,0,-16); c.curve_to(6,-16,8,-34,18,-34); c.curve_to(28,-34,32,-14,38,-10); c.curve_to(48,-8,50,-30,52,-44); c.line_to(72,-44); c.line_to(72,-32); c.line_to(62,-30); c.curve_to(60,0,52,12,36,12); c.close_path()
    for j,lx in enumerate((-32,-18,18,32)):
        s=math.sin(t*11+j*1.7)*7; c.move_to(lx,4); c.line_to(lx+s,36); col(c,INK); c.set_line_width(13); c.stroke_preserve(); col(c,'#e0b063'); c.set_line_width(7); c.stroke()
    via(); col(c,'#e0b063'); c.fill_preserve(); col(c,INK); c.set_line_width(5); c.stroke(); col(c,k); rr(c,-9,-24,18,24,4); c.fill_preserve(); col(c,INK); c.set_line_width(4); c.stroke(); c.restore()
Q=lambda j,x:S[j][0]+x*((S[j+1][0] if j<len(S)-1 else vo.dur)-S[j][0])
eff=[(0,'thud'),(S[1][0],'whoosh')]+[(S[1][0]+.25+n*.17,'pop') for n in range(7)]+[(S[2][0],'whoosh'),(S[2][0]+.55,'ding'),(Q(3,.4),'whoosh'),(Q(3,.7),'pop'),(Q(3,.83),'pop'),(Q(3,.9),'pop'),(S[4][0],'whoosh'),(Q(4,.36),'whoosh'),(Q(4,.62),'whoosh'),(Q(4,.7),'pop'),(Q(4,.79),'pop'),(Q(4,.9),'pop'),(S[5][0],'whoosh'),(Q(5,.1),'thud'),(Q(5,.70),'whoosh'),(S[6][0],'pop'),(Q(6,.5),'pop')]
BR=('/home/claude/reel-alloradillo/brani_yt/Running Errands.mp3',8)
if __name__=='__main__':
    print(vo.dur,[round(s[0],1) for s in S])
    if sys.argv[1]=='s':
        T=[float(x) for x in sys.argv[2:]] or [.0,.8,Q(1,.7),Q(2,.8),Q(3,.3),Q(3,.97),Q(4,.25),Q(4,.58),Q(4,.97),Q(5,.35),Q(5,.9),Q(6,.95)]
        for n in range(0,len(T),6): stills(draw,T[n:n+6],1080,1920,f'te_{n//6}.jpg',.3)
    else:
        mix(vo,eff,*BR,'te.wav'); render(draw,vo.dur,1080,1920,'te_v.mp4','te.wav'); mix(vo,eff,*BR,'te_sm.wav',0.)
        subprocess.run(['ffmpeg','-v','error','-y','-i','te_v.mp4','-i','te_sm.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','te_senza_musica.mp4'],check=True)
