import cairocffi as C, math, subprocess, os, re, numpy as np, wave, sys
FPS=30
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ease(x): x=cl(x); return x*x*(3-2*x)
def out(x): x=cl(x); return 1-(1-x)**3
def back(x):
    x=cl(x); c=1.9; return max(.02,1+(c+1)*(x-1)**3+c*(x-1)**2)
def lerp(a,b,t): return a+(b-a)*t
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def col(c,h,a=1.): c.set_source_rgba(*(rgb(h) if isinstance(h,str) else h),a)
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def font(c,f,s,b=True,i=False): c.select_font_face(f,C.FONT_SLANT_ITALIC if i else C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b else C.FONT_WEIGHT_NORMAL); c.set_font_size(s)
def wid(c,t): return c.text_extents(t)[4]
def txt(c,t,x,y,s,h='#ffffff',f='Inter ExtraBold',al='c',st=None,sw=0,a=1.,b=True,i=False):
    font(c,f,s,b,i); w=wid(c,t); x0=x-(w/2 if al=='c' else w if al=='r' else 0)
    c.move_to(x0,y); c.text_path(t)
    if st: c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(sw); col(c,st,a); c.stroke_preserve()
    col(c,h,a); c.fill(); return w
def wrap(c,t,s,maxw,f='Inter ExtraBold'):
    font(c,f,s); r=[];l=''
    for p in t.split():
        if l and wid(c,l+' '+p)>maxw: r.append(l); l=p
        else: l=(l+' '+p).strip()
    return r+[l]
class Voce:
    """pezzi: lista (file, inizio, fine, testo a schermo, pausa dopo, velocita)"""
    def __init__(s,pezzi,coda=.35):
        s.seg=[];t=.0;s.p=pezzi
        for f,a,b,tx,gap,v in pezzi:
            d=(b-a)/v; s.seg.append((t,t+d,tx)); t+=d+gap
        s.dur=t+coda
    def gruppi(s):
        g=[]
        for a,b,tx in s.seg:
            ps=tx.split(); gr=[];cur=[]
            for w in ps:
                cur.append(w)
                if len(' '.join(cur))>=15 or w[-1] in '.,?!:;…' : gr.append(' '.join(cur)); cur=[]
            if cur: gr.append(' '.join(cur))
            pes=[len(x)+(5 if x[-1] in '.,?!:…' else 1) for x in gr]; k=a
            for x,q in zip(gr,pes):
                e=k+(b-a)*q/sum(pes); g.append((k,e,x)); k=e
        return g
    def audio(s,out):
        sr=48000; buf=np.zeros(int(s.dur*sr)+sr,np.float32)
        for (f,a,b,tx,gap,v),(t0,t1,_) in zip(s.p,s.seg):
            r=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,a-.03)),'-t',str(b-a+.09),'-i',f,'-af',f'atempo={v},afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse','-ar',str(sr),'-ac','1','-f','f32le','-'],capture_output=True,check=True)
            x=np.frombuffer(r.stdout,np.float32); m_=x[np.abs(x)>.01]; x=x*(.13/np.sqrt(np.mean(m_**2)) if len(m_) else 0); i=int(t0*sr); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]
        s.buf=buf[:int(s.dur*sr)]; return s.buf
SR=48000
def sfx(kind):
    r=np.random.default_rng(3)
    if kind=='whoosh':
        n=int(.45*SR); x=np.cumsum(r.normal(size=n)); x-=np.convolve(x,np.ones(400)/400,'same'); x/=np.abs(x).max(); return (x*np.sin(np.linspace(0,np.pi,n))**2*.16).astype(np.float32)
    if kind=='pop':
        t=np.arange(int(.12*SR))/SR; return (.22*np.sin(2*np.pi*(420+900*t/.12)*t)*np.exp(-t*32)).astype(np.float32)
    if kind=='tick':
        t=np.arange(int(.07*SR))/SR; return (.28*np.sin(2*np.pi*1500*t)*np.exp(-t*75)).astype(np.float32)
    if kind=='thud':
        t=np.arange(int(.35*SR))/SR; return (.5*np.sin(2*np.pi*(95-90*t)*t)*np.exp(-t*13)).astype(np.float32)
    if kind=='ding':
        t=np.arange(int(1.1*SR))/SR; return (.13*(np.sin(2*np.pi*1046*t)+.5*np.sin(2*np.pi*1568*t))*np.exp(-t*5)).astype(np.float32)
def mix(voce,eff,brano,ss,out,gmus=.22):
    v=voce.audio(None).copy(); n=len(v)
    for t,k in eff:
        x=sfx(k); i=int(t*SR); m=min(len(x),n-i)
        if m>0: v[i:i+m]+=x[:m]
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(voce.dur),'-i',brano,'-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True,check=True)
    m=np.frombuffer(r.stdout,np.float32).reshape(-1,2).copy(); m=np.pad(m,((0,max(0,n-len(m))),(0,0)))[:n]
    m*=.13/np.sqrt(np.mean(m**2)); env=np.abs(voce.buf); k=int(.18*SR); cs=np.cumsum(np.pad(env,(k,0))); env=(cs[k:]-cs[:-k])/k
    g=1-.55*np.clip(env/.04,0,1); f=int(.5*SR); g[-f:]*=np.linspace(1,.15,f)
    y=v[:,None]+m*gmus*3*g[:,None]*.75
    (np.clip(y,-3,3)).astype(np.float32).tofile(out+'.raw')
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',out+'.raw','-af','loudnorm=I=-14:TP=-1.5:LRA=9','-ar','48000',out],check=True); os.remove(out+'.raw')
def captions(c,G,t,x,y,s,maxw,acc,keys=()):
    for a,b,tx in G:
        if a<=t<b:
            L=wrap(c,tx,s,maxw); p=back((t-a)/.13)*.12+.88
            c.save(); c.translate(x,y); c.scale(p,p)
            for j,l in enumerate(L):
                yy=(j-(len(L)-1)/2)*s*1.12+s*.35
                font(c,'Inter ExtraBold',s); xx=-wid(c,l)/2
                for w in l.split(' '):
                    k=re.sub(r'[^\wàèéìòùáÀÈ]','',w.lower()) in keys
                    txt(c,w,xx,yy,s,acc if k else '#ffffff',al='l',st='#14161f',sw=s*.24); font(c,'Inter ExtraBold',s); xx+=wid(c,w+' ')
            c.restore(); return
def render(draw,dur,W,H,path,audio):
    n=int(dur*FPS); tmp=path[:-4]+'_tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',audio,'-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H)
    for i in range(n):
        c=C.Context(sf); draw(c,i/FPS,W,H); sf.flush(); p.stdin.write(bytes(sf.get_data()))
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,path)
def stills(draw,times,W,H,path,scale=.33):
    ims=[]
    import cv2
    for t in times:
        sf=C.ImageSurface(C.FORMAT_RGB24,W,H); draw(C.Context(sf),t,W,H); sf.flush()
        a=np.frombuffer(bytes(sf.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]; ims.append(cv2.resize(a,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA))
    cv2.imwrite(path,np.hstack(ims))
def firma(c,W,x,y,a=1):
    c.save(); global _lab
    try: _lab
    except NameError: _lab=C.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)),'labbra.png'))
    k=46/_lab.get_width(); c.translate(x,y); c.scale(k,k); c.set_source_surface(_lab,0,0); c.paint_with_alpha(a); c.restore()
    txt(c,'Allora dillo',x+58,y+32,26,'#ffffff',f='Fraunces',al='l',st='#14161f',sw=5,a=a)
