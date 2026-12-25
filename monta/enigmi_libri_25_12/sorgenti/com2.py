from base import *
import cv2
R='/home/claude/agenti-gemini/'; COP=R+'libri/delitti_arte/immagini/coppie/'; BR='/home/claude/reel-alloradillo/brani_yt/'
INK='#1b1a22'; GI='#ffd21f'; W,H=1080,1920
def surf(a):
    a=cv2.cvtColor(a,cv2.COLOR_BGR2BGRA) if a.shape[2]==3 else a
    a=np.ascontiguousarray(a); s=C.ImageSurface(C.FORMAT_ARGB32,a.shape[1],a.shape[0]); st=s.get_stride()
    b=np.zeros((a.shape[0],st//4,4),np.uint8); b[:,:a.shape[1]]=a; s.get_data()[:]=b.tobytes(); s.mark_dirty(); return s
def img(p,crop=None,w=1080):
    a=cv2.imread(p)
    if crop: x0,y0,x1,y1=crop; a=a[y0:y1,x0:x1]
    return surf(cv2.resize(a,(w,round(a.shape[0]*w/a.shape[1])),interpolation=cv2.INTER_AREA))
def fondo(p,dark=.55):
    a=cv2.imread(p); h=a.shape[0]; w=int(h*9/16); x=(a.shape[1]-w)//2; a=cv2.resize(a[:,x:x+w],(135,240),interpolation=cv2.INTER_AREA)
    a=cv2.GaussianBlur(a,(0,0),9); a=cv2.convertScaleAbs(a,alpha=dark); return surf(cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC))
def put(c,s,x,y,a=1): c.set_source_surface(s,x,y); c.paint_with_alpha(a)
def fascia(c,righe,y,s=112,p=1.,bg=GI,fg=INK,maxw=980):
    "righe di titolo su strisce gialle (Quadrato Giallo)"
    c.save(); c.translate(540,y); c.scale(p,p)
    for i,l in enumerate(righe):
        q=s; font(c,'Anton',q,False)
        while wid(c,l)>maxw-50: q-=2; font(c,'Anton',q,False)
        ww=wid(c,l); yy=i*(s*1.3)
        rr(c,-ww/2-26,yy,ww+52,s*1.2,8); col(c,bg if i%2==0 else INK); c.fill()
        txt(c,l,0,yy+s*.6+q*.42,q,fg if i%2==0 else '#ffffff',f='Anton',b=False)
    c.restore()
def scritta(c,t,y,s=60,h='#ffffff',x=540,maxw=980,st=INK,f='Inter ExtraBold',b=True):
    font(c,f,s,b)
    while wid(c,t)>maxw: s-=1; font(c,f,s,b)
    txt(c,t,x,y,s,h,f=f,st=st,sw=s*.24 if st else 0,b=b)
def conto(c,t,t0,n,x=540,y=1440,r=88):
    if not t0<=t<t0+n: return
    q=t-t0; k=n-int(q); c.new_sub_path(); c.arc(x,y,r,0,7); col(c,INK,.92); c.fill()
    c.new_sub_path(); c.arc(x,y,r-11,-math.pi/2,-math.pi/2+2*math.pi*(1-q/n)); c.set_line_width(13); col(c,GI); c.stroke()
    p=1+.18*(1-out((q%1)/.25)); txt(c,str(k),x,y+r*.42,r*1.15*p,'#ffffff',f='Anton',b=False)
def cerchio(c,x,y,r,t,t0,h='#e3262e'):
    if t<t0: return
    q=out((t-t0)/.35); c.save(); c.new_sub_path(); c.arc(x,y,r*(1.35-.35*q),-1.9,-1.9+2*math.pi*q); c.set_line_cap(C.LINE_CAP_ROUND)
    c.set_line_width(20); col(c,'#ffffff',.9); c.stroke_preserve(); c.set_line_width(12); col(c,h); c.stroke(); c.restore()
_cop=None
def copertina(p,w): return img(p,None,w)
CT=copertina(R+'libri/delitti_arte/copertina/uscite/copertina_ebook.jpg',660)
CC=copertina(R+'regia/galassia/anteprima_sito/img/cop_cruciverba.jpg',640)
def libro(c,s,t,y,ang=-.05):
    if t<0: return
    q=back(t/.45); w,h=s.get_width(),s.get_height(); c.save(); c.translate(540,y+h/2); c.rotate(ang*(1+.25*math.sin(t*1.6))); c.scale(q,q)
    for k in range(6): rr(c,-w/2-6*k+10,-h/2-4*k+22,w+12*k,h+8*k,16); col(c,'#000000',.055); c.fill()
    col(c,'#f7f1e3'); c.rectangle(-w/2+10,-h/2+8,w,h); c.fill(); put(c,s,-w/2,-h/2); c.restore()
class Muto:
    def __init__(s,d): s.dur=d; s.buf=np.zeros(int(d*SR),np.float32)
    def audio(s,o): return s.buf
def fai(nome,draw,dur,eff,brano,ss,tempi):
    if sys.argv[-1]=='s': stills(draw,tempi,W,H,'/tmp/lk/'+nome+'.jpg',.26)
    else:
        mix(Muto(dur),eff,BR+brano,ss,nome+'.wav',.33); render(draw,dur,W,H,nome+'.mp4',nome+'.wav'); os.remove(nome+'.wav')
def ticks(t0,n): return [(t0+i,'tick') for i in range(n)]+[(t0+n,'ding')]
def fine_tobia(c,t,bg):
    put(c,bg,0,0); fascia(c,['60 GIALLI COSÌ,','DA RISOLVERE A MENTE'],170,100,back(t/.35))
    libro(c,CT,t-.1,480)
# ---- finale «gioca gratis» e colonna sonora nostra (25/12/2026) ----
def finale(c,t,sito,righe,s,sfondo):
    sfondo(); fascia(c,['GIOCA GRATIS'],150,150,back(t/.35))
    q=back((t-.25)/.35) if t>.25 else 0
    if q:
        c.save(); c.translate(540,420); c.scale(q,q); font(c,'Inter ExtraBold',66)
        z=66
        while wid(c,sito)>900: z-=1; font(c,'Inter ExtraBold',z)
        w=wid(c,sito); rr(c,-w/2-36,-62,w+72,124,62); col(c,'#ffffff'); c.fill(); txt(c,sito,0,z*.35,z,INK); c.restore()
    c.save(); k=.80; c.translate(540,1010); c.scale(k,k); c.translate(-540,-1010); libro(c,s,t-.45,1010-s.get_height()/2,-.04); c.restore()
    if t>.9: scritta(c,righe,1010+s.get_height()*.4+96,46,'#ffffff',x=500,maxw=860)
def fine_tobia(c,t,bg): finale(c,t,'alloradillo.com/giochi','Nel libro: 60 gialli da risolvere',CT,lambda: put(c,bg,0,0))
def motivo(dur,seme,minore):
    r=np.random.default_rng(seme); sr=SR; n=int(dur*sr); y=np.zeros((n+sr*2,2),np.float32); bpm=104+seme%4*6; b=60/bpm
    sc=[0,3,5,7,10,12,15] if minore else [0,2,4,7,9,12,14]; base=57+seme%5; acc=[0,5,3,-2] if minore else [0,-3,5,7]
    def nota(t0,m,g,dec,pan,bas=False):
        f=440*2**((m-69)/12); t=np.arange(int(dec*3*sr))/sr
        x=np.sin(2*np.pi*f*t)*np.exp(-t/dec)+(.0 if bas else .32)*np.sin(2*np.pi*f*3.93*t)*np.exp(-t/(dec*.25))+(.3 if bas else .08)*np.sin(2*np.pi*f*2*t)*np.exp(-t/(dec*.5))
        x*=np.minimum(1,t/.004)*g; i=int(t0*sr); m_=min(len(x),len(y)-i)
        if m_>0: y[i:i+m_,0]+=x[:m_]*(1-pan); y[i:i+m_,1]+=x[:m_]*pan
    fr=[int(r.integers(0,len(sc))) if r.random()<.72 else None for _ in range(16)]
    k=0; t0=0
    while t0<dur:
        bar=k//8; a=acc[bar%4]
        if k%8 in (0,3,6): nota(t0,base-24+a,.5,.32,.5,True)
        j=fr[(k+(4 if bar%4==3 else 0))%16]
        if j is not None: nota(t0,base+12+a+sc[j],.30,.20,.32+.36*(k%2))
        if k%2: # spazzola leggera
            q=r.normal(size=int(.04*sr))*np.exp(-np.arange(int(.04*sr))/sr*90)*.035; i=int(t0*sr); y[i:i+len(q)]+=q[:len(y)-i,None]
        t0+=b/2; k+=1
    y=y[:n]; f=int(.7*sr); y[-f:]*=np.linspace(1,0,f)[:,None]; return y
def fai(nome,draw,dur,eff,brano,ss,tempi):
    if sys.argv[-1]=='s': return stills(draw,tempi,W,H,'/tmp/lk/'+nome+'.jpg',.26)
    mix(Muto(dur),eff,BR+brano,ss,nome+'.wav',.33); render(draw,dur,W,H,nome+'.mp4',nome+'.wav'); os.remove(nome+'.wav')
    y=motivo(dur,sum(map(ord,nome))%97,nome.startswith('tobia')); y*=.075/np.sqrt(np.mean(y**2))
    for t,k in eff:
        x=sfx(k)*1.25; i=int(t*SR); m=min(len(x),len(y)-i)
        if m>0: y[i:i+m]+=x[:m,None]
    y.astype(np.float32).tofile(nome+'.raw')
    subprocess.run(['ffmpeg','-v','error','-y','-i',nome+'.mp4','-f','f32le','-ar',str(SR),'-ac','2','-i',nome+'.raw','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',nome+'_suoni_nostri.mp4'],check=True); os.remove(nome+'.raw')
