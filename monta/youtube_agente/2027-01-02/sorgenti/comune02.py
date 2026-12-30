"""Ponte fra gli Short verticali (comune31.py) e i personaggi dei video lunghi (omini.py, pezzi.py). Giro del 30/12/2026.
Z.pers, Z.pietra, Z.campo... = pezzi del lungo «La pietra»; tutto il resto come nei giri precedenti. VAR = prova del primo fotogramma (0, 1, 2)."""
import sys,os,json,shutil,math,random
_H=os.path.dirname(os.path.abspath(__file__)); _M=os.path.join(_H,'..','..','..')
sys.path.insert(0,os.path.join(_H,'..','..','2026-12-31','sorgenti'))
from comune31 import *
import serie,base
VAR=int(os.environ.get('VAR',{'cincin':1,'gondole':1}.get(os.path.basename(sys.argv[0])[:-3],0)))   # versioni scelte dal giudice cieco
_P=os.path.join(_M,'youtube_lunghi','2026-12-30_pietra','sorgenti'); _S='/home/claude/lav/stub'; os.makedirs(_S,exist_ok=True)
if not os.path.exists(_S+'/europa.json'): shutil.copy(os.path.join(_P,'europa.json'),_S)
if not os.path.exists(_S+'/tempi.json') or not os.path.getsize(_S+'/tempi.json'): open(_S+'/tempi.json','w').write('{"fine":0,"righe":[]}')
_c=os.getcwd(); os.chdir(_S); sys.path.append(_P); import pezzi as Z; os.chdir(_c)
PI=math.pi; Ro='#ff5a4f'; Ve='#7ee08a'
from omini import pers,ell,poly,forma,fs,scuro,ombra
def P_(c,x,y,s,P,t,rot=0,**k): Z.ombra_t(c,x,y+4,130*s); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); pers(c,P,t,**k); c.restore()
def largo(c,cx,q=1.5,oy=70): c.translate(540-cx*q,oy); c.scale(q,q)   # scena 1920x1080 dentro il verticale
def parla(t,vo,i,j=None):
    a,b=(vo.I(i),vo.F(i)) if j is None else j
    return .25+.55*abs(math.sin(t*13))*(.6+.4*math.sin(t*5.3)) if a<=t<b else 0
def pp(t,t0,d=.28): return max(.02,back((t-t0)/d)) if t>t0 else .001
def tit(c,t,t0,ls,ks,s=100,y=318): titolo2(c,ls,y,s,pp(t,t0) if t0>0 else 1,ks)
def timbro(c,T,x,y,s,t,t0,k='#c8322e',rot=-.1): Z.timbro(c,T,x,y,s,t,t0,k,rot)
def fumo(c,T,x,y,px,py,t,t0,t1=1e9,s=60,maxw=420): Z.fumetto(c,T,x,y,px,py,t,t0,t1,s,maxw)
