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
SERA=('cants_a','cants_c','piedi_a','piedi_b','piedi_c','tram_a','corde','mar_a','mar_b','secchi','font_sera','trionfo_b','castel','base_v','zitti2')
FUSI=()   # la sfumatura fra due pose fa vedere l'obelisco doppio (giudice, 1/1): si tengono i passi netti
SERA_AN=('alzas','apre','grida','trionfo')
def tramonta(im,giu=1.):
    """il cielo grigio dei fotogrammi di sera diventa un tramonto: solo i pixel chiari e senza colore"""
    f=im.astype(np.float32); mx,mn=f.max(2),f.min(2); m=np.clip((26-(mx-mn))/12,0,1)*np.clip((mn-112)/22,0,1); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7))),(0,0),1.3)[:,:,None]
    m[int(im.shape[0]*giu):]=0
    y=np.linspace(0,1,im.shape[0],dtype=np.float32)[:,None,None]; c0,c1,c2=[np.array(c,np.float32) for c in((150,112,118),(96,140,236),(120,196,255))]   # BGR: viola, arancio, oro
    g=np.where(y<.42,c0+(c1-c0)*(y/.42),c1+(c2-c1)*np.clip((y-.42)/.38,0,1)); g=np.broadcast_to(g,f.shape); return np.clip(f*(1-m)+g*m,0,255).astype(np.uint8)
@functools.lru_cache(8)
def fermo(n):
    f=('b3/' if os.path.exists(f'b3/{n}.png') else RES)+n; im=cv2.imread(f+'.png')[:,:,:3]; im=tramonta(im,.38 if n=='secchi' else 1.) if n in SERA else im; im=cv2.addWeighted(im,1.18,cv2.GaussianBlur(im,(0,0),1.6),-.18,0)
    d=np.load(f+'.npy').astype(np.float32); q=1/np.clip(d,.3,60); lo,hi=np.percentile(q,2),np.percentile(q,98); q=np.clip((q-lo)/(hi-lo+1e-6),0,1); q=cv2.dilate(q,np.ones((9,9))); q=cv2.GaussianBlur(q,(0,0),7); return im,q
@functools.lru_cache(40)
def anf(n,i): im=cv2.imread(f'{RES}an_{n}_{i:02d}.jpg'); return tramonta(im) if n in SERA_AN else im
NA={n:len(glob.glob(f'{RES}an_{n}_*.jpg')) for n in('gira','girav','cgira','camp','tromba','mod','leva','sdraia','alza','alzas','apre','rulli','rullib','nave','grida','trionfo')}
NA={k:v or 20 for k,v in NA.items()}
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
# ---------- aggiunte obelisco
def sera_(F,t): return np.clip(tramonta(F,.5).astype(np.float32)*np.array((.74,.88,1.02),np.float32),0,255).astype(np.uint8)   # una scena di giorno dentro un pomeriggio che finisce
def calda_(F,t): return np.clip(F.astype(np.float32)*np.array((.74,.88,1.02),np.float32),0,255).astype(np.uint8)
def sbuffi(t0,P,d=2.2):
    """fumo dei cannoni: P=[(x,y,ritardo)] sulla foto"""
    def g(F,t):
        B=np.zeros((270,480),np.float32)
        for x,y,r in P:
            u=(t-t0-r)/d
            if 0<u<1:
                for j in range(9): a_=j*.7; R0=(8+34*out(u,0))*(.6+.4*math.sin(j*2.1)**2); cv2.circle(B,(int(x/4+math.cos(a_)*R0*.7),int(y/4+math.sin(a_)*R0*.45-16*u)),max(1,int(R0*.55)),float((1-u)**.8*.8),-1)
        B=np.clip(cv2.GaussianBlur(B,(0,0),4),0,.92); m=cv2.resize(B,(W,H))[:,:,None]; return (F*(1-m)+np.array((205,222,238),np.float32)*m).astype(np.uint8)
    return g
def trema(t0,d=1.2,amp=9):
    def g(F,t):
        u=(t-t0)/d
        if not 0<=u<1: return F
        k=amp*(1-u)**1.3; M=np.float32([[1,0,k*math.sin(t*71)],[0,1,k*math.sin(t*93+1)]]); return cv2.warpAffine(F,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
    return g
@functools.lru_cache(200)
def sp_num(n,lab='tirate'):
    im=Image.new('RGBA',(430,400)); d=ImageDraw.Draw(im); d.rounded_rectangle((40,40,390,360),26,fill='#8a5a30',outline='#4a2c14',width=8); d.rounded_rectangle((62,62,368,338),16,outline='#c9955a',width=4); d.text((215,178),str(n),font=font(190),fill=CREMA,anchor='mm',stroke_width=6,stroke_fill='#3a2010'); d.text((215,302),lab,font=font(50),fill=GIALLO,anchor='mm'); return _np(_ombra(im,18,.8,10))
def conta(L,t1,x=1690,y=230,lab='tirate'):
    """L=[(t,numero)]: tabella di legno che cambia numero"""
    for i,(t,n) in enumerate(L):
        e=L[i+1][0] if i+1<len(L) else t1
        def g(F,q,t=t,n=n,i=i,e=e): u=out((q-t)/.25,2); metti(F,sp_num(n,lab if n!=1 or lab!='tirate' else 'tirata'),x,y-(0 if i else (1-u)*300),1+.10*(1-cl((q-t)/.25)),min(1,cl((t1-q)/.2)) if i==len(L)-1 else 1)
        SCR.append((t,e,g)); SUONI.append((t,'legno'))
def barra(t0,ta,tb,t1,y=900):
    """quanto peso alzano: 40 argani = tre quarti, 5 leve = l'ultimo quarto"""
    w=1400;x0=260;h=92; L1=sp_testo('40 argani',58,CREMA,'c'); L2=sp_testo('?',84,GIALLO,'c'); L3=sp_testo('5 leve',52,NERO,'c',False); T=sp_testo('il peso da alzare',54,CREMA)
    def g(F,q):
        e=min(cl((q-t0)/.2),cl((t1-q)/.2)); o=F.copy(); cv2.rectangle(o,(x0-14,y-14),(x0+w+14,y+h+14),(20,32,58),-1,cv2.LINE_AA); cv2.rectangle(o,(x0,y),(x0+w,y+h),(120,150,180),-1)
        u=ease((q-t0-.3)/1.3); cv2.rectangle(o,(x0,y),(x0+int(w*.75*u),y+h),(64,94,168),-1)
        if q>tb: v=ease((q-tb)/.6); cv2.rectangle(o,(x0+int(w*.75),y),(x0+int(w*(.75+.25*v)),y+h),(60,201,255),-1)
        F[:]=cv2.addWeighted(o,.94*e,F,1-.94*e,0); metti(F,T,x0+T[1].shape[1]/2-45,y-52,1,e)
        if u>.5: metti(F,L1,x0+w*.375,y+h/2-4,1,e*cl((u-.5)*4))
        if ta<q<tb: metti(F,L2,x0+w*.875,y+h/2-4,1+.08*math.sin(q*7),e)
        if q>tb+.4: metti(F,L3,x0+w*.875,y+h/2-2,1,e*cl((q-tb-.4)*5))
    SCR.append((t0,t1,g)); SUONI.append((t0,'pop')); SUONI.append((tb,'timbro'))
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
        k=max(0,min(k,N-1)) if s['mod']=='uno' else (k%(2*N-2) if k%(2*N-2)<N else 2*N-2-k%(2*N-2)); im,q=anf(n,k),None
        x=(t-s['t'])*s['vel']; r_=abs(x)-int(abs(x)); k2=k+(1 if s['vel']>0 else -1)
        if n in FUSI and s['mod']=='uno' and .3<abs(s['vel']) and 0<=k2<N and r_>.02: im=cv2.addWeighted(im,1-r_,anf(n,k2),r_,0)   # movimenti lenti: niente scatti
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
