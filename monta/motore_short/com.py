from personaggi import *
import base
from base import *
def sfondo(c,W,H,k,t,cy=950,a=.13):
    col(c,k); c.paint(); c.save(); c.translate(W/2,cy); c.rotate(t*.05)
    for j in range(12): c.move_to(0,0); c.arc(0,0,2400,j*math.pi/6,j*math.pi/6+math.pi/12); c.close_path()
    col(c,'#ffffff',a); c.fill(); c.restore()
def titolo(c,ls,y,s,p=1.,ks=None):
    c.save(); c.translate(540,y); c.scale(p,p)
    for i,l in enumerate(ls):
        q=s
        font(c,'Inter ExtraBold',q)
        while wid(c,l)>940: q-=2; font(c,'Inter ExtraBold',q)
        txt(c,l,0,(i-(len(ls)-1)/2)*s*1.14+s*.35,q,(ks[i] if ks else '#ffffff'),st=INK,sw=q*.27)
    c.restore()
class Muto:
    def __init__(s,d): s.dur=d; s.buf=np.zeros(int(d*SR),np.float32)
    def audio(s,o): return s.buf
def fai(nome,draw,dur,eff,brano,ss,tempi):
    if sys.argv[1]=='s':
        stills(draw,tempi,1080,1920,nome+'.jpg',.27 if len(tempi)<8 else .22)
    else:
        mix(Muto(dur),eff,os.path.join(os.environ.get('BRANI','/home/claude/reel-alloradillo/brani_yt'),brano),ss,nome+'.wav',.33); render(draw,dur,1080,1920,nome+'_v.mp4',nome+'.wav')
