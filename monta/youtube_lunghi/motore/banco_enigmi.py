"""Pezzi comuni delle scene: tempi, camera, cartelli, orologio, fumetti, quadri, oggetti."""
import json,re,unicodedata,math,random,numpy as np
import omini as O
from omini import *
nz=lambda t:[w for w in re.findall(r"[a-z0-9]+",unicodedata.normalize('NFD',t.lower().replace("'",' ')).encode('ascii','ignore').decode())]
_J=json.load(open('tempi.json')); FINE=_J['fine']; R={r['id']:r for r in _J['righe']}
def a(i,w=None,d=0.,n=1):
    r=R[i]
    if w is None: return r['t0']+d
    k=0
    for q,t in r['parole']:
        if q.startswith(w):
            k+=1
            if k==n: return t+d
    raise KeyError((i,w))
def z(i,d=0.): return R[i]['t1']+d
W,H=1920,1080
G='#f4c542'; NOTTE='#17162b'; CREMA='#fff6df'; ROS='#ff5a4f'; VER='#37b26c'
IB='Inter ExtraBold'; ID='Inter Display Black'
def cam(K,t):
    """K=[(istante,cx,cy,zoom,durata)] durata 0 = stacco"""
    s=K[0][1:4]
    for q,cx,cy,zz,d in K:
        if t<q: break
        u=1 if d<=0 else ease((t-q)/d); s=tuple(lerp(s[i],(cx,cy,zz)[i],u) for i in range(3))
    return s
def metti_cam(c,s):
    hx,hy=W/2/s[2],H/2/s[2]; s=(min(max(s[0],hx-236),2156-hx),min(max(s[1],hy-131),1211-hy),s[2]); c.translate(W/2,H/2); c.scale(s[2],s[2]); c.translate(-s[0],-s[1])
def grad(c,x0,y0,x1,y1,S):
    g=C.LinearGradient(x0,y0,x1,y1)
    for p,k in S: g.add_color_stop_rgba(p,*(rgb(k) if isinstance(k,str) else k[:3]),1 if isinstance(k,str) or len(k)<4 else k[3])
    c.set_source(g)
def alone(c,x,y,r,k,al):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*rgb(k),al); g.add_color_stop_rgba(1,*rgb(k),0); c.set_source(g); c.rectangle(x-r,y-r,2*r,2*r); c.fill()
def testo(c,T,x,y,s,k='#ffffff',al='c',f=IB,maxw=None,**kw):
    if maxw:
        font(c,f,s)
        while wid(c,T)>maxw: s-=2; font(c,f,s)
    return txt(c,T,x,y,s,k,f=f,al=al,**kw)
# ------------------------------------------------- stanza
def stanza(c,muro,pav,zocc=None,motivo=0,y=800):
    grad(c,0,0,0,y,[(0,scuro(muro,.22)),(.55,muro),(1,scuro(muro,.08))]); c.rectangle(-600,-400,3120,y+400); c.fill()
    if motivo==1:   # damasco leggero
        for j in range(-2,8):
            for i in range(-3,18):
                x=i*150+(75 if j%2 else 0); yy=j*130+20
                if yy<y-90: poly(c,[(x,yy-34),(x+26,yy,x+12,yy+26,x,yy+34),(x-12,yy+26,x-26,yy,x,yy-34)]); col(c,'#ffffff',.045); c.fill()
    if motivo==2:
        for i in range(-4,20): c.rectangle(i*120,-400,60,y+400); col(c,'#ffffff',.05); c.fill()
    if motivo==3:   # pannelli
        for i in range(-1,7): rr(c,i*330-60,330,290,y-400,8); col(c,'#000000',.10); c.set_line_width(10); c.stroke_preserve(); col(c,'#ffffff',.04); c.fill()
    k=zocc or scuro(muro,.45); c.rectangle(-600,y-34,3120,38); fs(c,k,8)
    grad(c,0,y,0,1300,[(0,scuro(pav,.18)),(.4,pav),(1,scuro(pav,.12))]); c.rectangle(-600,y+4,3120,700); c.fill()
    for i in range(-14,15): c.move_to(960+i*150,y+6); c.line_to(960+i*330,1400); st(c,4,scuro(pav,.28))
    for j,q in enumerate((60,140,250)): c.move_to(-600,y+q); c.line_to(2520,y+q); st(c,3,scuro(pav,.2))
def ombra_t(c,x,y,r): ell(c,x,y,r,r*.16); col(c,'#0b0820',.33); c.fill()
def targa(c,x,y,n,sc=1.,acceso=0):
    c.save(); c.translate(x,y); c.scale(sc,sc); rr(c,-50,-42,100,84,16); fs(c,G if not acceso else ROS,8); txt(c,str(n),0,25,70,INK if not acceso else '#ffffff',f=ID); c.restore()
def cornice(c,x,y,w,h,sp=26,k='#e0a92e',dentro=None):
    c.rectangle(x-w/2-sp+12,y-h/2-sp+16,w+2*sp,h+2*sp); col(c,'#0b0820',.30); c.fill()
    c.rectangle(x-w/2-sp,y-h/2-sp,w+2*sp,h+2*sp); fs(c,k,9)
    c.rectangle(x-w/2-sp*.5,y-h/2-sp*.5,w+sp,h+sp); st(c,5,scuro(k,.35))
    c.move_to(x-w/2-sp+6,y+h/2+sp-6); c.line_to(x-w/2-sp+6,y-h/2-sp+6); c.line_to(x+w/2+sp-6,y-h/2-sp+6); st(c,5,mix(k,'#ffffff',.5))
    c.rectangle(x-w/2,y-h/2,w,h)
    if dentro: col(c,dentro); c.fill_preserve()
    st(c,8)
def paesaggio(c,x,y,w,h,seme=1,K=None):
    r=random.Random(seme); K=K or r.choice([('#f3c98b','#c96f4a','#7a3f52'),('#a8d5e5','#5f9e86','#2f6f6a'),('#e9b7b0','#8d6aa8','#4a4a86')])
    c.save(); c.rectangle(x-w/2,y-h/2,w,h); c.clip(); c.translate(x-w/2,y-h/2); col(c,K[0]); c.paint(); ell(c,w*r.uniform(.25,.75),h*.3,h*.11,h*.11); col(c,'#fff3c4'); c.fill()
    for i in(1,2):
        q=h*(.38+.22*i); c.move_to(0,h); c.line_to(0,q)
        for s in range(5): c.curve_to(w*(s+.3)/5,q-h*r.uniform(-.05,.16),w*(s+.7)/5,q-h*r.uniform(-.05,.16),w*(s+1)/5,q+h*r.uniform(-.04,.04))
        c.line_to(w,h); c.close_path(); col(c,K[i]); c.fill()
    c.restore()
# ------------------------------------------------- scritte a schermo
def tag(c,n,t,t0):
    p=back((t-t0)/.3)
    c.save(); c.translate(44,40); c.scale(p,p); rr(c,0,0,232,84,18); col(c,NOTTE); c.fill(); txt(c,'CASO',22,56,36,'#ffffff',al='l'); txt(c,str(n),180,63,58,G,f=ID); c.restore()
    rr(c,44,130,232,24,12); col(c,NOTTE,.75); c.fill()
    for i in range(15):
        x=54+i*15.2; ell(c,x,142,5.4,5.4); col(c,G if i<n else '#ffffff',1 if i<n else .38); c.fill()
def striscia(c,T,t,t0,k=G,y=92,s=66,t1=None):
    """domanda in alto: fascia scura, testo giallo"""
    if t<t0 or(t1 and t>t1): return
    p=ease((t-t0)/.22); font(c,ID,s); w=wid(c,T)
    while w>1240: s-=2; font(c,ID,s); w=wid(c,T)
    c.save(); c.translate(960,y); c.scale(.7+.3*back((t-t0)/.28),.7+.3*back((t-t0)/.28)); rr(c,-w/2-44,-58,w+88,116,24); col(c,NOTTE,.94*p); c.fill_preserve(); st(c,5,mix(k,NOTTE,.35)); txt(c,T,0,s*.36,s,k,f=ID,a=p); c.restore()
def timer(c,t,p0,p1):
    if not(p0<=t<p1): return
    d=p1-p0; r=d-(t-p0); n=min(int(math.ceil(r-1e-6)),max(1,int(d+.15))); x,y=1776,128; u=1+.10*max(0,1-((t-p0)%1)/.22); c.save(); c.translate(x,y); q=back((t-p0)/.3)*u; c.scale(q,q)
    ell(c,0,0,92,92); col(c,NOTTE); c.fill(); c.arc(0,0,76,-PI/2,-PI/2+2*PI*r/d); st(c,15,G if r>3 else ROS); txt(c,str(n),0,33,92,'#ffffff',f=ID); c.restore()
def scritta(c,T,x,y,s,t,t0,t1=1e9,k='#ffffff',kf=None,al='c'):
    if not(t0<=t<t1): return
    p=.75+.25*back((t-t0)/.24); c.save(); c.translate(x,y); c.scale(p,p)
    if kf:
        font(c,ID,s); w=wid(c,T); x0={'c':-w/2,'l':0,'r':-w}[al]; rr(c,x0-28,-s*.92,w+56,s*1.32,18); col(c,kf); c.fill()
        txt(c,T,0,0,s,k,f=ID,al=al)
    else: txt(c,T,0,0,s,k,f=ID,al=al,st=NOTTE,sw=s*.24)
    c.restore()
def fumetto(c,T,x,y,px,py,t,t0,t1,s=44,maxw=420,k=CREMA):
    if not(t0<=t<t1): return
    L=wrap(c,T,s,maxw); font(c,IB,s); w=max(wid(c,l) for l in L)+56; h=len(L)*s*1.2+40
    p=back((t-t0)/.22); c.save(); c.translate(px,py); c.scale(p,p); c.translate(-px,-py)
    m=max(x-w/2+40,min(x+w/2-40,px))
    c.new_path(); r=26; x0,y0,x1,y1=x-w/2,y-h/2,x+w/2,y+h/2
    c.move_to(x0+r,y0); c.line_to(x1-r,y0); c.arc(x1-r,y0+r,r,-PI/2,0); c.line_to(x1,y1-r); c.arc(x1-r,y1-r,r,0,PI/2); c.line_to(m+22,y1); c.line_to(px,py); c.line_to(m-22,y1); c.line_to(x0+r,y1); c.arc(x0+r,y1-r,r,PI/2,PI); c.line_to(x0,y0+r); c.arc(x0+r,y0+r,r,PI,1.5*PI); c.close_path(); fs(c,k,7)
    for i,l in enumerate(L): txt(c,l,x,y0+20+s*.98+i*s*1.2,s,INK,f=IB)
    c.restore()
def buio(c,F,al):
    """scurisce tutto tranne i cerchi F=[(x,y,r)]"""
    if al<=0: return
    c.save(); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-900,-700,3800,2600)
    for f in F: ell(c,f[0],f[1],f[2],f[3] if len(f)>3 else f[2])
    col(c,'#0b0820',al); c.fill(); c.restore()
def cerchio(c,x,y,r,t,t0,k=ROS,r2=None,w=14):
    if t<t0: return
    p=ease((t-t0)/.35); r2=r2 or r; c.save(); c.translate(x,y); c.scale(1,r2/r); c.new_sub_path(); c.arc(0,0,r*(1+.03*math.sin(t*6)),-PI*.6,-PI*.6+2*PI*p); c.restore(); st(c,w+9,NOTTE)
    c.save(); c.translate(x,y); c.scale(1,r2/r); c.new_sub_path(); c.arc(0,0,r*(1+.03*math.sin(t*6)),-PI*.6,-PI*.6+2*PI*p); c.restore(); st(c,w,k)
def numero_giusto(c,n,t,t0,t1):
    if t0<=t<t1:
        p=back((t-t0)/.28); c.save(); c.translate(960,92); c.scale(p,p); T=f'NUMERO {n}' if isinstance(n,int) else n; font(c,ID,74); w=wid(c,T); rr(c,-w/2-46,-62,w+92,124,26); fs(c,VER,8,NOTTE); txt(c,T,0,27,74,'#ffffff',f=ID); c.restore()
def parla(t,i,P=None):
    """apertura della bocca mentre la riga i è detta"""
    r=R[i]
    return .25+.6*abs(math.sin(t*13))*(.6+.4*math.sin(t*5.3)) if r['t0']<=t<r['t1'] else 0
# il capo della banda: un solo aspetto, sempre
CAPO=dict(cap='corti',capk='#d2622a',vest='cappotto',vk='#2f9a58',v2='#fff6df',baffi='su',cappello='bombetta',ck='#2f9a58',cf='#f4c542',viso=(72,106),w=72,gambe=195,busto=250,naso='l',pk='#23324f',papillon='#f4c542',mento=.7)
def capo(c,x,y,s,t,verso=-1,passo=1,**k):
    b=abs(math.sin(t*6))*10 if passo else 0; c.save(); c.translate(x,y-b*s); c.rotate(math.sin(t*6)*.03*passo); c.scale(s,s); pers(c,CAPO,t,mani=((-70+(30*math.sin(t*6) if passo else 0),-190),(70+(30*math.sin(t*6) if passo else 0),-190)),gx=k.pop('gx',verso),**k); c.restore()
