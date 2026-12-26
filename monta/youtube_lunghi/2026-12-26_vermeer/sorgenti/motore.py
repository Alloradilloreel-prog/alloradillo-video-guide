import cv2,numpy as np,json,math,functools,cairo
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
W,H,FPS=1920,1080,25;OX,OY=1640,290
M={k:(np.load(f'cache/{k}0.npy',mmap_mode='r'),np.load(f'cache/{k}1.npy',mmap_mode='r')) for k in 'PDWX'}
mC=np.load('cache/mC.npy');F=np.load('cache/F.npy')
mCh,Fh=cv2.resize(mC,None,fx=.5,fy=.5),cv2.resize(F,None,fx=.5,fy=.5)
FR='/home/claude/alloradillo-video-guide/fonts/fraunces/Fraunces-Variable.ttf';CI='/home/claude/alloradillo-video-guide/fonts/crimsontext/CrimsonText-Italic.ttf';CS='/home/claude/alloradillo-video-guide/fonts/crimsontext/CrimsonText-SemiBold.ttf'
ORO=(236,190,104);PAN=(250,243,228);ROS=(214,82,58)
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def mat(cam,l):
    cx,cy,w=cam;s=W/w;f=2 if l else 1
    return np.array([[s*f,0,W/2-s*(cx+OX)],[0,s*f,H/2-s*(cy+OY)]],np.float32)
def lim(cam):
    cx,cy,w=cam;w=min(w,4900);h=w*9/16
    return (min(max(cx,w/2-OX),5200-OX-w/2),min(max(cy,h/2-OY),3060-OY-h/2),w)
def vista(k,cam):
    cam=lim(cam);l=1 if cam[2]>3300 else 0
    return cv2.warpAffine(M[k][l],mat(cam,l),(W,H),flags=cv2.INTER_LINEAR if cam[2]>1920 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def campo(a,cam):
    """a: maschera/campo a mezza risoluzione del mondo"""
    return cv2.warpAffine(a,mat(lim(cam),1),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def mix(A,B,m):
    if np.isscalar(m):
        if m<=0:return A
        if m>=1:return B
        return cv2.addWeighted(A,1-m,B,m,0)
    m3=cv2.merge([m,m,m]).astype(np.float32);return cv2.convertScaleAbs(A.astype(np.float32)*(1-m3)+B.astype(np.float32)*m3)
YH,XH=np.mgrid[0:F.shape[0]//2,0:F.shape[1]//2].astype(np.float32);XQ=XH*2-OX;YQ=YH*2-OY
def raschia(cam,p,x0=745,x1=1480,solo=True,giu=.25,morb=.05):
    """fronte irregolare che avanza da sinistra a destra (p 0..1)"""
    s=(x1-x0);f=(campo(XQ,cam)-x0)/s*(1-giu)+campo(YQ,cam)/1300*giu+campo(Fh,cam)*.14
    m=np.clip((p*1.55-.28-f)/morb+.5,0,1)
    if solo:m=m*(campo(mCh,cam)/255.)
    return m.astype(np.float32)
def pw(p,cam):
    """punto del quadro -> schermo"""
    cx,cy,w=lim(cam);s=W/w;return (W/2+s*(p[0]-cx),H/2+s*(p[1]-cy))
def inter(c0,c1,u,ease=.5):
    v=(1-ease)*u+ease*ss(u)
    return tuple(c0[i]+(c1[i]-c0[i])*v for i in (0,1))+(math.exp(math.log(c0[2])+(math.log(c1[2])-math.log(c0[2]))*v),)
@functools.lru_cache(400)
def font(f,sz,wg=600):
    q=ImageFont.truetype(f,sz)
    if f==FR:
        ax=q.get_variation_axes();v=[]
        for a in ax:
            n=a['name'];n=n.decode() if isinstance(n,bytes) else n
            v.append(wg if 'eight' in n else (min(48,max(9,sz)) if 'ptical' in n else a['default'] if 'default' in a else 0))
        q.set_variation_by_axes(v)
    return q
@functools.lru_cache(300)
def testo(t,sz,f=FR,wg=600,col=PAN,lar=1500,al='l',ombra=1.):
    """sprite RGBA premoltiplicato (float32) con ombra morbida"""
    q=font(f,sz,wg);righe=[]
    for par in t.split('\n'):
        r=''
        for p in par.split(' '):
            z=(r+' '+p).strip()
            if q.getlength(z)>lar and r: righe.append(r);r=p
            else:r=z
        righe.append(r)
    lh=int(sz*1.16);w=int(max(q.getlength(r) for r in righe))+80;h=lh*len(righe)+80
    a=Image.new('L',(w,h),0);d=ImageDraw.Draw(a)
    for i,r in enumerate(righe):
        x=40 if al=='l' else (w-q.getlength(r))/2
        d.text((x,34+i*lh),r,font=q,fill=255)
    a=np.asarray(a,np.float32)/255;o=np.clip(cv2.GaussianBlur(a,(0,0),max(4,sz/9))*1.5*ombra,0,.85)
    A=a+o*(1-a);rgb=np.stack([a*col[2],a*col[1],a*col[0]],-1)
    return rgb,A
def posa(fr,spr,x,y,op=1.,centro=False):
    if op<=0:return
    rgb,A=spr;h,w=A.shape;x=int(round(x-(w/2 if centro else 40)));y=int(round(y-(h/2 if centro else 34)))
    X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0:return
    a=A[Y0-y:Y1-y,X0-x:X1-x,None]*op;c=rgb[Y0-y:Y1-y,X0-x:X1-x]*op
    fr[Y0:Y1,X0:X1]=np.clip(fr[Y0:Y1,X0:X1]*(1-a)+c,0,255)
class Tela:
    """disegno cairo sovrapposto"""
    def __init__(s):
        s.b=np.zeros((H,W,4),np.uint8);s.c=cairo.Context(cairo.ImageSurface.create_for_data(s.b,cairo.FORMAT_ARGB32,W,H));s.c.set_line_cap(cairo.LINE_CAP_ROUND);s.c.set_line_join(cairo.LINE_JOIN_ROUND)
    def su(s,fr,op=1.):
        ys=np.where(s.b[...,3].any(1))[0]
        if len(ys)==0:return
        y0,y1=ys[0],ys[-1]+1;a=s.b[y0:y1,:,3:4].astype(np.float32)/255*op
        fr[y0:y1]=np.clip(fr[y0:y1]*(1-a)+s.b[y0:y1,:,:3]*op,0,255)
def col(c,rgb,a=1.):c.set_source_rgba(rgb[0]/255,rgb[1]/255,rgb[2]/255,a)
def ellisse(fr,x,y,rx,ry,u,op=1.,rgb=ORO,sp=7):
    """cerchio tracciato a mano, u 0..1"""
    if u<=0:return
    T=Tela();c=T.c
    for lw,cc,al in ((sp+7,(0,0,0),.45),(sp,rgb,1)):
        c.set_line_width(lw);col(c,cc,al);n=int(90*ss(u))+2
        for i in range(n):
            a=-2.2+i/90*6.6;r=1+.035*math.sin(a*1.7)+.03*i/90;p=(x+rx*r*math.cos(a),y+ry*r*math.sin(a))
            c.line_to(*p) if i else c.move_to(*p)
        c.stroke()
    T.su(fr,op)
def freccia(fr,p,q,u,op=1.,rgb=ORO,sp=8,curva=.18):
    if u<=0:return
    T=Tela();c=T.c;mx,my=(p[0]+q[0])/2-(q[1]-p[1])*curva,(p[1]+q[1])/2+(q[0]-p[0])*curva;n=max(2,int(40*ss(u)))
    P=[((1-t)**2*p[0]+2*t*(1-t)*mx+t*t*q[0],(1-t)**2*p[1]+2*t*(1-t)*my+t*t*q[1]) for t in [i/40 for i in range(n+1)]]
    a=math.atan2(P[-1][1]-P[-2][1],P[-1][0]-P[-2][0])
    for lw,cc,al in ((sp+7,(0,0,0),.45),(sp,rgb,1)):
        c.set_line_width(lw);col(c,cc,al);c.move_to(*P[0])
        for z in P[1:]:c.line_to(*z)
        c.stroke()
        for d in (2.55,-2.55):c.move_to(*P[-1]);c.line_to(P[-1][0]+34*math.cos(a+d),P[-1][1]+34*math.sin(a+d))
        c.stroke()
    T.su(fr,op)
def velo(fr,k):  # scurisce tutto
    return cv2.convertScaleAbs(fr,alpha=1-k)
_g=np.clip((np.arange(H)-640)/440,0,1)**1.3*.82;_g=(1-_g)[:,None,None].astype(np.float32)
def sfuma_basso(fr,op):
    k=1-(1-_g)*op;y=640;fr[y:]=(fr[y:]*k[y:]).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
VIG=(1-.34*np.clip(((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.66))**2-.35,0,1))
VIG3=cv2.merge([VIG]*3)
FONDO=np.load('cache/P1.npy')[60:60+540,20:20+300];FONDO=cv2.GaussianBlur(cv2.resize(FONDO,(W,H)),(0,0),30)
g=np.exp(-(((xx-W/2)/1000)**2+((yy-H*.45)/700)**2))[...,None]
SCURO=np.clip(np.array([30,33,33.])*(.45+.9*g)+np.random.default_rng(1).normal(0,1.2,(H,W,1)),0,255).astype(np.uint8)
