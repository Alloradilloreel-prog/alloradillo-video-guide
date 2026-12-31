"""anim.py NOME k n : animazioni a passo uno (12 al secondo). Ogni fotogramma ricostruisce la scena."""
import sys
from cose import *
import s_corso,s_fine,s_casa,s_pranzo,s_sera,s_auto
S=math.sin
def corso_(n,N=54):
    u=n/(N-1); nuovo(); corso(); s_corso.luce(); w=n*.85; a=24; hx,hy=-.75-.3*(1-u),1.4+2.9*(1-u)
    cavallo(hx,hy,a,passo=S(w)); omino(hx-.02,hy,1.06+.03*abs(math.cos(w)),a,vest='#5a6a4a',vest2='#4a3a2e',cappello='coppola',baffi=1,braccia=((-.15,-.5,.62),(.15,-.5,.62)))
    for i,(x,y,k,c,h,r) in enumerate(((1.35,3.9,'#c9503a','caschetto','#a86a2c',10),(2.05,4.9,'#3f6f9a','lunghi','#4a2a18',-8))): q=.2*S(n*.33+i*2); p=omino(x+.35*S(n*.15+i),y+4.4*(1-u),.27,r+10*S(n*.23+i),vest=k,vest2=k,gonna=1,cap=c,capk=h,braccia=((-.62,-.1,1.0+q),(.62,-.1,1.05-q))); pattini(p)
    P('paolo',1.3,-1.2,.10*abs(S(n*.5)) if u<.75 else 0,rot=20,bocca='s' if n%16<10 else 'o',braccia=((-.5,-.1,.9+.2*S(n*.5)),(.5,-.1,.95+.2*S(n*.5+1))))
    b=min(1,max(0,(u-.05)/.6)); b=1-(1-b)**2; palla(1.0-.45*b,-1.35-.4*b,.6*abs(S(b*math.pi*2))*(1-b)); camera((.25-.25*(1-u),-6.4-.5*(1-u),1.25),(.1,2,1.3),38,4)
def frenata(n,N=30):
    u=n/12; f=ease_((u-.55)/.22)*(1-ease_((u-1.55)/.6)); nuovo(); corso(); cielo('#c4d8e6',1.); sole((56,0,16),4.6,'#ffe2b4',2.5); area(0,-6,3,(0,0,1),4,220,'#ffe8cc'); s_auto.interno(1,0,fr=f)
    tr=.02*f*S(n*2.4); camera((.42+tr,-2.6,1.52+tr),(-.02+tr,.35,1.2),42,2.4)
def ease_(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def moto_(n,N=36):
    nuovo(); corso(); s_corso.luce(); d=n*.26; p=s_corso.moto(0,d,26); dd=dict(FAM['fid']); o=omino(0,d,.42+.012*S(n*2.1),26,braccia=((-.36,-.52,.76),(.36,-.52,.76)),**dd); d=-d
    p.location=(0,d,0); o.location=(0,d,.42+.012*S(n*2.1))
    for i,(dx,dz) in enumerate(((-.12,.05),(.0,.12),(.12,.03),(.05,-.1),(-.08,-.12))): tubo([(dx,.2,1.42+dz),(dx*1.3,.48,1.46+dz+.04*S(n*1.1+i)),(dx*1.6,.8,1.45+dz+.10*S(n*1.1+i-.9))],.05,mat('#8a4a22',.5),o)
    camera((-1.8,-4.5+d,1.25),(.0,d,1.12),40,2.6)
def vicina(n,N=24):
    s_casa.spaccato(bocca='o' if n%6 in(0,1,3) else 's',g=S(n*.55)); camera((2.9,-2.4,1.5),(2.2,.8,1.25),44,2.4)
def due_case(n,N=24):
    s_casa.spaccato(bocca='o' if n%6 in(0,1,3) else 's',g=S(n*.55),r=.5*S(n*.26)); camera((0,-7.0,1.8),(0,.8,1.62),36,5)
def sale(n,N=26):
    u=n/12; k=ease_((u-.25)/.7); L=lambda a,b:tuple(x+(y-x)*k for x,y in zip(a,b)); nuovo(); s_pranzo.pranzo(dict(braccia=((-.36,-.42,.82),L((.36,-.42,.82),(.24,-.72,1.06))),bocca='o' if n%5 in(0,1,3) and 3<n<22 else 'n',testa=(4,0))); camera((1.55,-2.5,1.6),(-1.1,.2,1.15),40,2.6)
def carrozza(n,N=36): s_corso.carrozza(n); camera((3.1,-5.6,1.6),(.05,.4,1.5),42,3.2)
def traffico(n,N=48): s_fine.coda(n); camera((1.0,-7.8,1.7),(.95,0,.95),36,3.4)
def tramonto(n,N=60): s_fine.tramonto(n); camera((.15,-6.4,1.3),(.1,2,1.3),38,4)
def saluto(n,N=24):
    import s_carla; s_carla.stazione(.16*S(n*.52)); camera((-.2,-4.6,1.35),(-.05,.4,1.05),42,2.8)
def manopola(n,N=20):
    nuovo(); s_sera.salotto(paolo='tv',mano=.05*S(n*.9),tst=-10 if n>9 else 6); camera((-1.3,-.1,1.75),(.6,2.1,1.2),36,3)
ELENCO=dict(corso=(corso_,54),frenata=(frenata,30),moto=(moto_,36),vicina=(vicina,24),case=(due_case,24),sale=(sale,26),carrozza=(carrozza,36),traffico=(traffico,48),tramonto=(tramonto,60),saluto=(saluto,24),manopola=(manopola,20))
if __name__=='__main__':
    nome,k,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f,N=ELENCO[nome]
    for n in range(k,N,m): f(n); rendi(f'an_{nome}_{n:02d}',int(os.environ.get('SPA','26')),1920,1080,False)
