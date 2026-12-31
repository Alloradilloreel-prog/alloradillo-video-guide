"""Montaggio di un diorama: fermi con profondita' (parallasse), animazioni a 12 al secondo, televisore, fumo, orologio, scritte."""
import cv2,json,numpy as np,math,glob,os,functools
from PIL import Image,ImageDraw,ImageFont,ImageFilter
cv2.setNumThreads(1); W,H=1920,1080; RES='resa/'; FR='/home/claude/alloradillo-video-guide/fonts/fraunces/Fraunces-Variable.ttf'
J=json.load(open('tempi.json')); R={r['id']:r for r in J['righe']}; FINE=J['fine']
import re,unicodedata
nz=lambda t:re.findall(r"[a-z0-9]+",unicodedata.normalize('NFD',t.lower().replace("'",' ')).encode('ascii','ignore').decode())
def a(k,w=None,n=0,d=0.):
    if w is None: return R[k]['t0']+d
    L=[t for q,t in R[k]['parole'] if q.startswith(nz(w)[-1])]
    if len(L)<=n: raise SystemExit(f'parola {w} non trovata in {k}: '+' '.join(q for q,_ in R[k]['parole']))
    return L[n]+d
z=lambda k,d=0.:R[k]['t1']+d
cl=lambda x,p=0,q=1:max(p,min(q,x)); ease=lambda x:cl(x)*cl(x)*(3-2*cl(x))
def out(x,s=1.5): x=cl(x)-1; return x*x*((s+1)*x+s)+1
# ---------- sorgenti
@functools.lru_cache(8)
def fermo(n):
    f=('b3/' if os.path.exists(f'b3/{n}.png') else RES)+n; im=cv2.imread(f+'.png')[:,:,:3]; im=cv2.addWeighted(im,1.18,cv2.GaussianBlur(im,(0,0),1.6),-.18,0)
    d=np.load(f+'.npy').astype(np.float32); q=1/np.clip(d,.3,60); lo,hi=np.percentile(q,2),np.percentile(q,98); q=np.clip((q-lo)/(hi-lo+1e-6),0,1); q=cv2.dilate(q,np.ones((9,9))); q=cv2.GaussianBlur(q,(0,0),7); return im,q
@functools.lru_cache(40)
def anf(n,i): return cv2.imread(f'{RES}an_{n}_{i:02d}.jpg')
NA={n:len(glob.glob(f'{RES}an_{n}_*.jpg')) for n in('carrozza','case','corso','frenata','manopola','moto','sale','saluto','traffico','tramonto','vicina')}
XX,YY=np.meshgrid(np.linspace(0,W-1,480,dtype=np.float32),np.linspace(0,H-1,270,dtype=np.float32))
def ripresa(im,q,cx,cy,zo,par,py=0):
    hw,hh=W/zo/2,H/zo/2; m=abs(par)+2 if q is not None else 0
    cx=cl(cx*W,hw+m,W-hw-m) if W-2*(hw+m)>0 else W/2; cy=cl(cy*H,hh+abs(py),H-hh-abs(py)) if H-2*(hh+abs(py))>0 else H/2
    mx=cx+(XX-W/2)/zo; my=cy+(YY-H/2)/zo
    if q is not None and (par or py):
        s=cv2.remap(q,mx*479/(W-1),my*269/(H-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)-.45; mx=mx+par*s; my=my+py*s
    return cv2.remap(im,cv2.resize(mx,(W,H),interpolation=cv2.INTER_LINEAR),cv2.resize(my,(W,H),interpolation=cv2.INTER_LINEAR),cv2.INTER_CUBIC if zo>1.25 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# ---------- scritte (sprite RGBA)
CREMA='#fff3dc';ROSSO='#d8402b';GIALLO='#ffc93c';NERO='#24160f';VERDE='#1f6f63'
@functools.lru_cache(300)
def font(s,wt=900): f=ImageFont.truetype(FR,s); ax=f.get_variation_axes(); v=[]
@functools.lru_cache(300)
def font(s,wt=900):
    f=ImageFont.truetype(FR,s); v=[]
    for x in f.get_variation_axes():
        n=(x['name'].decode() if isinstance(x['name'],bytes) else x['name']).lower(); v.append(min(x['maximum'],max(x['minimum'],s)) if 'opt' in n else wt if 'weight' in n or n=='wght' else x['maximum'])
    f.set_variation_by_axes(v); return f
def _np(im): x=np.asarray(im).astype(np.float32); return x[:,:,2::-1].copy(),x[:,:,3:]/255
def _ombra(im,r=16,al=.75,dy=6):
    al_=im.split()[3]; s=Image.new('RGBA',im.size,(20,10,5,0)); s.putalpha(Image.fromarray((np.clip(np.asarray(al_.filter(ImageFilter.GaussianBlur(r))).astype(np.float32)*1.5,0,255)*al).astype(np.uint8))); o=Image.new('RGBA',im.size); o.alpha_composite(s,(0,dy)); o.alpha_composite(im); return o
@functools.lru_cache(200)
def sp_testo(t,s,k=CREMA,al='l',st=True):
    f=font(s); L=t.split('\n'); w=int(max(f.getlength(l) for l in L))+90; h=int(s*1.12*len(L))+90; im=Image.new('RGBA',(w,h)); d=ImageDraw.Draw(im)
    for i,l in enumerate(L):
        x=45 if al=='l' else w/2; d.text((x,45+s*.55+i*s*1.12),l,font=f,fill=k,anchor='lm' if al=='l' else 'mm',stroke_width=max(2,s//22) if st else 0,stroke_fill=NERO)
    return _np(_ombra(im))
@functools.lru_cache(100)
def sp_foglio(n):
    """foglio di calendario a strappo con il numero"""
    im=Image.new('RGBA',(380,460)); d=ImageDraw.Draw(im); d.rounded_rectangle((40,40,340,420),14,fill='#fbf3e0'); d.rounded_rectangle((40,40,340,120),14,fill=ROSSO); d.rectangle((40,100,340,120),fill=ROSSO)
    for x in(110,270): d.ellipse((x-13,62,x+13,88),fill='#5a1a10')
    d.text((190,80),'1973',font=font(46),fill=CREMA,anchor='mm'); d.text((190,268),str(n),font=font(250 if n<10 else 200),fill=NERO,anchor='mm'); return _np(_ombra(im,18,.8,10))
@functools.lru_cache(100)
def sp_cart(t,s=54,k=ROSSO,kt=CREMA):
    f=font(s); w=int(f.getlength(t)); im=Image.new('RGBA',(w+150,s*2+90)); d=ImageDraw.Draw(im); d.rounded_rectangle((40,40,w+110,s*2+44),(s*2+4)//2,fill=k,outline=CREMA,width=5); d.text((w/2+75,s+41),t,font=f,fill=kt,anchor='mm'); return _np(_ombra(im,14,.7))
def metti(F,sp,x,y,sc=1.,al=1.,rot=0.):
    """sprite con il centro in x,y"""
    if al<=.01 or sc<=.01: return
    c,m=sp; h,w=m.shape[:2]
    if abs(sc-1)>.002 or rot:
        M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc); c=cv2.warpAffine(c,M,(w,h),flags=cv2.INTER_LINEAR); m=cv2.warpAffine(m,M,(w,h),flags=cv2.INTER_LINEAR)
        if m.ndim==2: m=m[:,:,None]
    x0,y0=int(round(x-w/2)),int(round(y-h/2)); X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if X1<=X0 or Y1<=Y0: return
    c=c[Y0-y0:Y1-y0,X0-x0:X1-x0]; m=m[Y0-y0:Y1-y0,X0-x0:X1-x0]*al; r=F[Y0:Y1,X0:X1]; F[Y0:Y1,X0:X1]=(r*(1-m)+c*m).astype(np.uint8)
SCR=[]   # (t0,t1,funzione(F,t)) scritte sopra tutto
def scritta(t0,t1,t,x,y,s=80,k=CREMA,al='l'):
    s=int(s*1.15) if s<130 else s
    sp=sp_testo(t,s,k,al); w=sp[1].shape[1]; X=x+(w/2-45 if al=='l' else 0)
    SCR.append((t0,t1,lambda F,q:metti(F,sp,X,y+26*(1-out((q-t0)/.3)),.9+.1*out((q-t0)/.3),min(cl((q-t0)/.14),cl((t1-q)/.18)))));SUONI.append((t0,'pop'))
def cart(t0,t1,t,x=960,y=940,s=54,k=ROSSO,kt=CREMA):
    s=int(s*1.2)
    sp=sp_cart(t,s,k,kt); SCR.append((t0,t1,lambda F,q:metti(F,sp,x,y,.7+.3*out((q-t0)/.28,2.2),min(cl((q-t0)/.1),cl((t1-q)/.18)),-1.2)));SUONI.append((t0,'timbro'))
def numero(n,t0,t1,tit,x=250,y=250,s=104,sobrio=0):
    f=sp_foglio(n); t=sp_testo(tit,s); w=t[1].shape[1]
    def g(F,q):
        u=q-t0; e=min(1,cl((t1-q)/.22)); v=out(u/.42,1.3 if not sobrio else 0); metti(F,f,x,y-(1-v)*420,1,e,-4+(1-v)*18+.8*math.sin(u*2)); metti(F,t,x+155+w/2-(1-out((u-.3)/.35,1))*50,y+20,1,e*cl((u-.3)/.2))
    SCR.append((t0,t1,g));SUONI.append((t0+.1,'foglio' if not sobrio else 'zitto'))
SUONI=[]
def etichetta(t0,t1,t,x,y,s=50): scritta(t0,t1,t,x,y,s,GIALLO,'c')
# ---------- fumo
_r=np.random.default_rng(5); _N=np.zeros((512,960),np.float32)
for o,g in((40,1.),(18,.55),(8,.28)): b=cv2.GaussianBlur(np.tile(_r.normal(0,1,(512,960)).astype(np.float32),(3,3)),(0,0),o)[512:1024,960:1920]; _N+=g*b/b.std()
_N=np.clip((_N-_N.min())/(_N.max()-_N.min()),0,1)
def nebbia(F,t,forza=.3,k=(214,222,226),masc=None):
    s1=np.roll(_N,(int(-t*9)%512,int(t*13)%960),(0,1))[:270,:480]; s2=np.roll(_N,(int(-t*5)%512,int(-t*8)%960),(0,1))[200:470,300:780]; m=np.clip((s1*.55+s2*.55-.36)*2.0,0,1)*forza
    if masc is not None: m=m*masc
    m=cv2.resize(m,(W,H))[:,:,None]; return (F*(1-m)+np.array(k,np.float32)*m).astype(np.uint8)
def filo(x,y,s=1.,al=.5,k=(225,230,235)):
    """filo di fumo che sale da x,y (coordinate della foto 1920x1080)"""
    def g(F,t):
        B=np.zeros((270,480),np.float32)
        for i in range(70):
            e=(t*.22+i/70)%1; xx=x+(26*math.sin(e*7-t*1.7)+15*math.sin(e*13-t*2.6+1))*e*s*1.6; yy=y-e*430*s; r=max(1,int((1.1+15*e)*s)); q=(1-e)**1.4*min(1,e*12)*.16
            T=np.zeros((2*r+1,2*r+1),np.float32); cv2.circle(T,(r,r),r,q,-1); X,Y=int(xx/4)-r,int(yy/4)-r
            a0,b0=max(0,X),max(0,Y); a1,b1=min(480,X+2*r+1),min(270,Y+2*r+1)
            if a1>a0 and b1>b0: B[b0:b1,a0:a1]+=T[b0-Y:b1-Y,a0-X:a1-X]
        B=cv2.GaussianBlur(B,(0,0),1.6)*al*1.6; m=np.clip(cv2.resize(B,(W,H),interpolation=cv2.INTER_CUBIC),0,.8)[:,:,None]; return (F*(1-m)+np.array(k,np.float32)*m).astype(np.uint8)
    return g
# ---------- schermi (tv, cinema)
@functools.lru_cache(20)
def quadro(n):
    im=anf(n[3:],0) if n.startswith('an:') else fermo(n)[0]; g=im.min(2); b=(g>212).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((9,9))); k,lab,st,_=cv2.connectedComponentsWithStats(b)
    lum=[(st[i,4],i) for i in range(1,k)]; i=max(lum)[1]
    if n=='tv_b' or n.startswith('an:'): i=min(range(1,k),key=lambda j:st[j,0]-st[j,4]*1e-3)
    m=(lab==i).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15))); c=max(cv2.findContours(m,0,1)[0],key=cv2.contourArea); h=cv2.convexHull(c)[:,0,:].astype(np.float32)
    s,d=h.sum(1),h[:,0]-h[:,1]; Q=np.array([h[s.argmin()],h[d.argmax()],h[s.argmax()],h[d.argmin()]],np.float32); soft=cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7))).astype(np.float32),(0,0),1.5); return Q,soft[:,:,None]
def schermo(n,cont,lum=1.):
    Q,m=quadro(n); M=cv2.getPerspectiveTransform(np.array([(0,0),(640,0),(640,480),(0,480)],np.float32),Q); x0,y0=np.maximum(Q.min(0).astype(int)-12,0); x1,y1=np.minimum(Q.max(0).astype(int)+12,(W,H))
    def g(F,t):
        c=cont(t).astype(np.float32)*lum; w=cv2.warpPerspective(c,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[y0:y1,x0:x1]; F=F.copy(); r=F[y0:y1,x0:x1]; q=m[y0:y1,x0:x1]; F[y0:y1,x0:x1]=np.clip(r*(1-q)+w*q,0,255).astype(np.uint8); return F
    return g
_ri=(1-.16*(np.arange(480)%4<2))[:,None].astype(np.float32); _yy,_xx=np.mgrid[-1:1:480j,-1:1:640j]; _vi=np.clip(1.12-.42*(_xx**2+_yy**2),0,1).astype(np.float32)
def catodo(im,t,col=0.):
    """640x480 BGR -> bianco e nero da televisore; col 0..1 torna il colore"""
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); g=np.clip((g-28)*1.25,0,255); g3=np.stack([g*1.06,g,g*.95],2); x=g3*(1-col)+im.astype(np.float32)*1.12*col; b=1+.03*math.sin(t*31); y=int(t*170)%620-70; x=x*(_ri*_vi*b)[:,:,None]
    if y<480: x[max(0,y):max(0,y+60)]*=1.10
    return np.clip(x,0,255)
def tv_foto(n,x=.5,y=.5,zo=1.2,v=.02,col=None):
    def g(t):
        im=anf(n[3:],int(t*12)%(2*NA[n[3:]]-2)) if n.startswith('an:') and int(t*12)%(2*NA[n[3:]]-2)<NA[n[3:]] else anf(n[3:],2*NA[n[3:]]-2-int(t*12)%(2*NA[n[3:]]-2)) if n.startswith('an:') else fermo(n)[0]
        h=H/zo; w=h*4/3; X=cl(x*W+math.sin(t*.6)*v*W,w/2,W-w/2); Y=cl(y*H,h/2,H-h/2); return catodo(cv2.resize(im[int(Y-h/2):int(Y+h/2),int(X-w/2):int(X+w/2)],(640,480),interpolation=cv2.INTER_AREA),t,col(t) if col else 0.)
    return g
def _tela(f):
    im=Image.new('RGB',(640,480),'#777'); d=ImageDraw.Draw(im); f(im,d); return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2BGR)
def tg(sotto='LA PRIMA DOMENICA A PIEDI'):
    """telegiornale di fantasia: servizio con il cavallo e striscia sotto"""
    f=tv_foto('an:corso',.42,.52,1.5)
    s=_tela(lambda im,d:(d.rectangle((0,0,640,480),fill='#000'),d.rectangle((0,392,640,452),fill='#e8e8e8'),d.text((320,422),sotto,font=font(36),fill='#111',anchor='mm'))).astype(np.float32); m=(s.max(2,keepdims=True)>0).astype(np.float32); m[392:452]=1
    return lambda t:f(t)*(1-m)+s*m
def petrolio(t0):
    def g(t):
        def f(im,d):
            d.rectangle((0,0,640,480),fill='#c8c8c8'); u=cl((t-t0)/1.8); d.text((320,62),'PETROLIO',font=font(78),fill='#111',anchor='mm')
            d.rounded_rectangle((70,190,230,420),18,fill='#333'); [d.rectangle((62,y,238,y+14),fill='#111') for y in(186,260,335,410)]; P=[(290,400),(360,385),(430,345),(500,250),(580,130)]; n=u*4; L=P[:int(n)+1]
            if int(n)<4: q=n-int(n); A,B=P[int(n)],P[int(n)+1]; L.append((A[0]+(B[0]-A[0])*q,A[1]+(B[1]-A[1])*q))
            d.line(L,fill='#111',width=16,joint='curve'); x,y=L[-1]; d.ellipse((x-18,y-18,x+18,y+18),fill='#111')
        return catodo(_tela(f),t)
    return g
def sipario(t0,durata=1.6):
    """teatrino con sipario che si apre, disegno nostro"""
    def g(t):
        def f(im,d):
            u=ease((t-t0)/durata); d.rectangle((0,0,640,480),fill='#e4e0d8'); d.ellipse((190,330,450,420),fill='#aaa'); d.text((320,215),'pubblicità!',font=font(74),fill='#222',anchor='mm')
            for q in(0,1):
                w=320-225*u
                for i in range(10):
                    x0=i*w/10; x1=(i+1)*w/10; k=70+int(75*abs(math.sin((i+.5)*1.9))); 
                    d.rectangle((x0,0,x1+1,480) if q==0 else (640-x1-1,0,640-x0,480),fill=(k,k,k))
            d.rectangle((0,0,640,58),fill='#555'); [d.pieslice((i*80-10,20,i*80+90,98),0,180,fill='#8a8a8a',outline='#444',width=3) for i in range(8)]; d.rectangle((0,440,640,480),fill='#444')
        return catodo(_tela(f),t)
    return g
def cartello(t,sotto=''):
    im=_tela(lambda im,d:(d.rectangle((0,0,640,480),fill='#2c2c2c'),d.rounded_rectangle((40,40,600,440),30,outline='#ddd',width=6),[d.text((320,200+i*78-39*(len(t.split('\n'))-1)),l,font=font(66),fill='#eee',anchor='mm') for i,l in enumerate(t.split('\n'))],d.text((320,372),sotto,font=font(38),fill='#bbb',anchor='mm')))
    return lambda q:catodo(im,q)
def neve(): return lambda t:np.repeat((np.random.default_rng(int(t*25)).integers(20,190,(240,320)).astype(np.float32)).repeat(2,0).repeat(2,1)[:,:,None],3,2)
def cambia(*L):
    """L=[(t,contenuto)...] con mezzo secondo di neve fra un canale e l'altro"""
    nv=neve()
    def g(t):
        c=L[0][1]
        for q,x in L:
            if t>=q: c=x if t-q>.22 or q==L[0][0] else nv
        return c(t)
    return g
def bagliore(n,forza=.10):
    """la luce del televisore trema sulla stanza"""
    return lambda F,t:np.clip(F*(1+forza*(math.sin(t*9)*.4+math.sin(t*23)*.35+math.sin(t*5.3)*.25)),0,255).astype(np.uint8)
# ---------- orologio
def lancette(h0,h1=None,t0=0,d=1.):
    def g(F,t):
        F=F.copy(); h=h0+(0 if h1 is None else (h1-h0)*ease((t-t0)/d)); sv=F.copy(); C=(960,548)
        for dd,kk in(((9,14),(60,95,120)),((0,0),(24,22,30))):
            for ang,l,w in((h/12*2*math.pi,205,26),((h%1)*2*math.pi,318,17)):
                c=(C[0]+dd[0],C[1]+dd[1]); x,y=c[0]+l*math.sin(ang),c[1]-l*math.cos(ang); b=(c[0]-46*math.sin(ang),c[1]+46*math.cos(ang)); cv2.line(F if dd==(0,0) else sv,(int(b[0]*8),int(b[1]*8)),(int(x*8),int(y*8)),kk,w,cv2.LINE_AA,3)
            if dd!=(0,0): F=cv2.addWeighted(F,.55,cv2.GaussianBlur(sv,(0,0),4),.45,0)
        s=(t%60)/60*2*math.pi; s=(int(t*1)+out(cl((t%1)*7),2))/60*2*math.pi; cv2.line(F,(C[0],C[1]),(int(C[0]+330*math.sin(s)),int(C[1]-330*math.cos(s))),(40,50,205),6,cv2.LINE_AA); cv2.circle(F,C,20,(40,50,205),-1,cv2.LINE_AA); return F
    return g
# ---------- bocche
VO=None
def voce_att(t):
    global VO
    if VO is None:
        import soundfile as sf; v,_=sf.read('voce.wav'); n=len(v)//1920; VO=np.sqrt((v[:n*1920].reshape(n,1920)**2).mean(1))
    i=int(t*25); return i<len(VO) and VO[i]>.03
@functools.lru_cache(4)
def _boc(n): im=cv2.imread(RES+n+'.png'); return im[:,:,:3],(cv2.erode((im[:,:,:3].max(2)>2).astype(np.uint8),np.ones((9,9)))>0)
def parla(n,k): 
    def g(F,t):
        if not(R[k]['t0']<=t<=R[k]['t1'] and voce_att(t) and int(t*11)%5 not in(1,4)): return F
        b,m=_boc(n); ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); F=F.copy(); F[y0:y1,x0:x1]=b[y0:y1,x0:x1]; return F
    return g
# ---------- inquadrature
SH=[]
_seq=[0]
def sc(t,n,da=None,a_=None,par=None,pre=(),post=(),vel=12,i0=0,mod='pp',buio=0,fps=None):
    """da, a_ = (cx,cy,zoom)"""
    _seq[0]+=1; k=_seq[0]; anim=n.startswith('an:')
    if da is None: da=(.5,.5,1.04 if not anim else 1.0); a_=a_ or ((.5,.5,1.12) if not anim else (.5,.5,1.05))
    if a_ is None: a_=(da[0],da[1],da[2]*(1.07 if k%2 else .95)); a_=(a_[0],a_[1],max(1.02,a_[2]))
    par=(0 if anim else 34*(1 if k%2 else -1)) if par is None else par
    SH.append(dict(t=t,n=n,da=da,a=a_,par=par,pre=pre if isinstance(pre,(tuple,list)) else (pre,),post=post if isinstance(post,(tuple,list)) else (post,),vel=vel,i0=i0,mod=mod,buio=buio))
VIG=None
def prepara():
    global VIG
    SH.sort(key=lambda s:s['t']); y,x=np.mgrid[-1:1:1080j,-1:1:1920j]; VIG=np.clip(1.04-.20*np.clip(x**2+y**2-.45,0,9),0,1).astype(np.float32)[:,:,None]
    for i,s in enumerate(SH): s['t1']=SH[i+1]['t'] if i+1<len(SH) else FINE
import bisect
def fotogramma(i):
    t=i/25; T=[s['t'] for s in SH]; s=SH[max(0,bisect.bisect_right(T,t+1e-6)-1)]; u=cl((t-s['t'])/max(.1,s['t1']-s['t'])); da,a_=s['da'],s['a']; e=u*.75+ease(u)*.25; cx,cy=[da[j]+(a_[j]-da[j])*e for j in(0,1)]; zo=da[2]*(a_[2]/da[2])**e
    if s['n'].startswith('an:'):
        n=s['n'][3:]; N=NA[n]; k=int((t-s['t'])*s['vel'])+s['i0']
        k=min(k,N-1) if s['mod']=='uno' else (k%(2*N-2) if k%(2*N-2)<N else 2*N-2-k%(2*N-2)); im,q=anf(n,k),None
    else: im,q=fermo(s['n'])
    for f in s['pre']: im=f(im,t)
    F=ripresa(im,q,cx,cy,zo,s['par']*(e-.5)*2)
    for f in s['post']: F=f(F,t)
    F=(F*VIG).astype(np.uint8)
    b=s['buio']
    if b:
        if t-s['t']<b: F=(F*ease((t-s['t'])/b)).astype(np.uint8)
    for f in NEBBIE:
        if f[0]<=t<f[1]: F=(F*(1-ease((t-f[0])/(f[1]-f[0])))).astype(np.uint8)
    for t0,t1,g in SCR:
        if t0<=t<t1: g(F,t)
    return F
NEBBIE=[]   # sfumate a nero (t0,t1)
