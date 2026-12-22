"""Aiuti comuni ai due video del 23/12/2026: ombre morbide, fumetti, effetti nuovi, mix con volume della musica nel tempo e versione senza musica."""
import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../motore_short'))
import base
from base import *
INK='#14161f'
def lg(c,x0,y0,x1,y1,*st):
    g=C.LinearGradient(x0,y0,x1,y1)
    for p,h in st: g.add_color_stop_rgba(p,*(rgb(h[:7])),int(h[7:9],16)/255 if len(h)>7 else 1)
    c.set_source(g)
def rg(c,x,y,r,*st):
    g=C.RadialGradient(x,y,0,x,y,r)
    for p,h in st: g.add_color_stop_rgba(p,*(rgb(h[:7])),int(h[7:9],16)/255 if len(h)>7 else 1)
    c.set_source(g)
def ell(c,x,y,rx,ry,h=None,a=1.):
    c.new_path(); c.save(); c.translate(x,y); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore()
    if h: col(c,h,a); c.fill()
def ombra(c,x,y,rx,ry,a='66'):
    c.save(); c.translate(x,y); c.scale(rx,ry); rg(c,0,0,1,(0,'#000000'+a),(1,'#00000000')); c.arc(0,0,1,0,7); c.fill(); c.restore()
def linea(c,ps,w,h,a=1.):
    c.move_to(*ps[0])
    if len(ps)==4: c.curve_to(*ps[1],*ps[2],*ps[3])
    else: [c.line_to(*p) for p in ps[1:]]
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(w); col(c,h,a); c.stroke()
def fumetto(c,ls,x,y,coda,p=1.,s=58,k='#ffffff',ink=INK,ks=None):
    """fumetto centrato in (x,y) con punta verso coda"""
    if p<=0: return
    font(c,'Inter ExtraBold',s); w=max(wid(c,l) for l in ls)+s*1.3; h=len(ls)*s*1.15+s*.9
    c.save(); c.translate(coda[0],coda[1]); c.scale(p,p); c.translate(-coda[0],-coda[1])
    def forma(d):
        rr(c,x-w/2-d,y-h/2-d,w+2*d,h+2*d,s*.7+d); col(c,ink if d else k); c.fill()
        q=1 if coda[1]>y else -1; bx=cl(coda[0],x-w/2+70,x+w/2-70)
        c.move_to(bx-30-d,y+q*(h/2-4)); c.line_to(coda[0],coda[1]+q*d*1.6); c.line_to(bx+30+d,y+q*(h/2-4)); c.close_path(); c.fill()
    forma(8); forma(0)
    for i,l in enumerate(ls): txt(c,l,x,y+(i-(len(ls)-1)/2)*s*1.15+s*.35,s,(ks[i] if ks else ink))
    c.restore()
def scritta(c,ls,y,s,p=1.,ks=None,x=510,maxw=860):
    if p<=0: return
    c.save(); c.translate(x,y); c.scale(p,p)
    for i,l in enumerate(ls):
        q=s; font(c,'Inter ExtraBold',q)
        while wid(c,l)>maxw: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(i-(len(ls)-1)/2)*s*1.14+s*.35,q,(ks[i] if ks else '#ffffff'),st=INK,sw=q*.27)
    c.restore()
def _t(d): return np.arange(int(d*SR))/SR
def bip():
    t=_t(.16); return (.16*np.sign(np.sin(2*np.pi*1180*t))*np.minimum(1,(.16-t)/.02)).astype(np.float32)
def no():
    t=_t(.42); return (.20*np.sign(np.sin(2*np.pi*(150-60*t)*t))*np.exp(-t*4)).astype(np.float32)
def puzza():
    t=_t(.55); return (.26*np.sign(np.sin(2*np.pi*(88-30*t)*t))*(.6+.4*np.sin(2*np.pi*23*t))*np.exp(-t*4.5)).astype(np.float32)
def scatto():
    r=np.random.default_rng(5); t=_t(.09); return (.2*r.normal(size=len(t))*np.exp(-t*60)).astype(np.float32)
def tromba():
    out=[]
    for f,d in((392,.13),(392,.13),(523,.5)):
        t=_t(d); out.append(.13*sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05))
    return np.concatenate(out).astype(np.float32)
def triste():
    out=[]
    for f,d in((392,.3),(370,.3),(349,.3),(330,.9)):
        t=_t(d); out.append(.10*sum(np.sin(2*np.pi*(f+4*np.sin(2*np.pi*5.5*t)*(d>.5))*k*t)/k for k in range(1,6))*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.08))
    return np.concatenate(out).astype(np.float32)
def oh():
    t=_t(.8); return (.10*sum(np.sin(2*np.pi*f*(1+.25*t)*t) for f in(330,415,494))*np.sin(np.pi*t/.8)**.7).astype(np.float32)
_X=dict(bip=bip,no=no,puzza=puzza,scatto=scatto,tromba=tromba,triste=triste,oh=oh)
def suoni(dur,eff):
    n=int(dur*SR); v=np.zeros(n,np.float32)
    for t,k in eff:
        x=(_X[k]() if k in _X else sfx(k)); i=int(t*SR); m=min(len(x),n-i)
        if m>0: v[i:i+m]+=x[:m]
    return v
def scrivi(y,out,I):
    y.astype(np.float32).tofile(out+'.raw'); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',out+'.raw','-af',f'loudnorm=I={I}:TP=-1.5:LRA=9','-ar','48000',out],check=True); os.remove(out+'.raw')
def fai(nome,draw,dur,eff,brano,ss,tempi,vol=lambda t:np.ones_like(t),gm=1.0):
    if sys.argv[1]=='s':
        T=[float(x) for x in sys.argv[2:]] or tempi; stills(draw,T,1080,1920,nome+'.jpg',.34 if len(T)<6 else .27); return
    e=suoni(dur,eff); n=len(e); t=np.arange(n)/SR
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(dur),'-i',os.path.join(os.environ['BRANI'],brano),'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True)
    m=np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy(); m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n]; m*=.085/np.sqrt(np.mean(m**2))*gm
    g=np.interp(t,np.arange(0,dur+.05,.05),np.array(vol(np.arange(0,dur+.05,.05)))); g[-int(.4*SR):]*=np.linspace(1,.1,int(.4*SR))
    scrivi(e[:,None]+m*g[:,None],nome+'.wav',-14); scrivi(np.repeat(e[:,None],2,1),nome+'_nm.wav',-18)
    render(draw,dur,1080,1920,nome+'_verticale.mp4',nome+'.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i',nome+'_verticale.mp4','-i',nome+'_nm.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',nome+'_senza_musica.mp4'],check=True)
