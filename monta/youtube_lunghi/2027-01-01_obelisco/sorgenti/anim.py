"""anim.py NOME k n: animazioni a 12 fotogrammi al secondo; ogni fotogramma ricostruisce la scena"""
import sys
from s_nuovo import *
import s_mecc,s_fontana,s_mare,s_storia
S=math.sin
e_=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x)))
def gira(n,N=42): s_mecc.gira(10+n*2.6,S(n*.9)); camera((1.4,-10.2,3.6),(1.6,0,2.0),38,6)
def girav(n,N=36): s_mecc.gira(4+n*2.6,S(n*.9)); camera((-3.6,-5.6,2.5),(-.9,0,.75),40,4)
def cgira(n,N=36): cantiere(giro=n*2.2,passo=S(n*.9)); camera((-11.6,-11.6,2.4),(-6.6,-5.5,.8),40,3.2)
def camp(n,N=20): cantiere(c_ang=24*S(n*.63)*(1-.0*n),argani=0); camera((-3.0,-5.2,13.9),(0,-1.5,13.2),44,3)
def tromba(n,N=14): cantiere(argani=8); trombettiere(0,-8.4,rot=24,su=-.9+1.9*e_(n/9)+.06*S(n*2.)*(n>9)); camera((-2.1,-11.5,1.3),(0,-8.5,1.5),40,2.8)
def mod(n,N=36): u=e_((n-2)/30); s_fontana.commissione(86*u,.12*S(n*.7)); camera((1.9,-4.6,2.3),(.05,.15,1.45),42,3.6)
def leva(n,N=22): s_mecc.leva(e_(n/20)); camera((-.9,-10.5,2.5),(-1.3,0,1.35),38,6)
def sdraia(n,N=44): sollevo(84*e_(n/43),'vecchio','giorno',giro=-n*2.2,passo=S(n*.9)); camera(*CAMS['vecchio'],8)
def alza(n,N=40): sollevo(84-46*(n/39),'nuovo','giorno',giro=n*2.2,passo=S(n*.9)); camera(*CAMS['nuovo'],8)
def alzas(n,N=40): sollevo(38-38*(n/39)**.9,'nuovo','sera',giro=n*2.2,passo=S(n*.9)); camera((11,25,8.4),(-.5,0,7.6),31,8)
def apre(n,N=40): sollevo(36-13*(n/39),'nuovo','sera',giro=n*2.2,passo=S(n*.9)); camera((-15.5,21,8.6),(0,1.5,7.2),33,8)
def rulli_(n,N=36): __import__('s_toppa2').rampa_moto(n/35); camera((15.5,-11.5,7.0),(0,-1.5,3.3),34,8)
def rullib(n,N=30): __import__('s_toppa2').rampa_moto(n/35); camera((5.2,-11.8,6.6),(-.2,1.5,3.9),33,5)
def trionfo(n,N=20): __import__('s_toppa2').trionfo2(n*.63); camera((1.0,-17.0,2.5),(0,-9.6,1.9),38,4)
def nave(n,N=36): s_mare.scena_nave(n*.17); camera((3,-21,4.4),(-.2,0,3.1),36,8)
def grida(n,N=14): __import__('s_toppa').mar_nuovo(n*.9); camera((-.3,-14.4,1.5),(.2,-10.3,1.35),44,2.8)
ELENCO={k:(f,f.__defaults__[0]) for k,f in dict(gira=gira,girav=girav,cgira=cgira,camp=camp,tromba=tromba,mod=mod,leva=leva,sdraia=sdraia,alza=alza,alzas=alzas,apre=apre,rulli=rulli_,rullib=rullib,nave=nave,grida=grida,trionfo=trionfo).items()}
if __name__=='__main__':
    nome,k,m=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); f,N=ELENCO[nome]
    for n in range(k,N,m): f(n); rendi(f'an_{nome}_{n:02d}',int(os.environ.get('SPA','24')),1920,1080,False)
