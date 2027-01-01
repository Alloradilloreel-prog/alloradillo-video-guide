from s_cantiere import *
ZB=3.4; HC=15.4
def rampa(y0=3.2,y1=46,l=1.75):
    t=mat('#b98f5c',.95,tess=14); estruso([(-4.6,0),(4.6,0),(l+.25,ZB-.1),(-l-.25,ZB-.1)],y1-y0,t,0,(y0+y1)/2,0,None,.05); box(0,(1.1+y1)/2,ZB-.1,2*l,y1-1.1,.1,legno('#a8703c',.6),.01); [box(0,y,ZB-.02,2*l+.5,.16,.06,legno(LEG2),.01) for y in np.arange(1.4,y1-.5,1.1)]
    for y in(1.3,2.4): [trave((q*1.4,y,0),(q*1.4,y,ZB-.1),.22) for q in(-1,1)]
    for y in np.arange(4.5,y1-1,2.6): [trave((q*4.3,y,.0),(q*(l+.1),y,ZB-.05),.16,legno(LEG2)) for q in(-1,1)]
def rulli(y0,n=7,ang=0,z=ZB):
    for i in range(n): o=cil(0,0,0,.14,2.1,legno(LEG2)); o.rotation_euler=(ang,math.pi/2,0); o.rotation_mode='XYZ'; o.location=(0,y0+.6+i*1.35,z+.14)
def sollevo(a,sito='nuovo',ora='giorno',giro=0,passo=0,gente=1):
    """a = gradi dalla verticale"""
    nuovo(); luce(ora); terra(); r=math.radians(a); z0=ZB if sito=='nuovo' else 1.0; hc=HC if sito=='nuovo' else 12.6
    castello(h=hc,camp=1); base(h=z0)
    y=1.7*math.sin(r); z=z0+.05+.28*math.sin(r)+.5*math.sin(r)*0; obelisco(0,y,z+.55*math.sin(r),a,vest=1)
    L=7.4; py,pz=y+L*math.sin(r),z+L*math.cos(r)+.55*math.sin(r)
    for xx in(-.95,-.35,.35,.95): corda((xx,1.5,hc-.5),(xx*.62,py+.35*math.cos(r),pz+.45*math.sin(r)),0,.045)
    L2=3.6; py2,pz2=y+L2*math.sin(r),z+L2*math.cos(r); [corda((q*.6,-1.5,hc-.5),(q*.55,py2-.5*math.cos(r),pz2+.9*math.sin(r)),0,.045) for q in(-1,1)]
    if sito=='nuovo': rampa(); basilica(-15,26)
    else: box(0,7.2,0,3.4,12,z0-.05,legno('#a8703c',.6),.03); basilica(-15,18); rotonda(11,15,-20,varco=1)
    if a>55: rulli(y+.2,7,z=z0-.0)
    case_intorno(34 if sito=='nuovo' else 26,9,-8); K=['#d9a45a','#e2c48c','#cf8a56','#e6cfa2','#c8814a','#d8b077']
    for i in range(9): casa(-30-(i%3),-14+i*5.3,4.9,4.4+((i*5)%4)*1.1,K[(i+2)%6],90,i); casa(-18+i*5.2,-34-(i%3),4.9,4.4+((i*3)%4)*1.1,K[(i+1)%6],180,i+4)
    for i,(x,yy) in enumerate(POS): q=1 if x>0 else -1; x+=q*(1.2 if sito=='nuovo' else 0); argano(x,yy,ang=i*31+giro,i=i,passo=passo,corda_a=(q*1.9,(-1.4 if yy<2 else 1.4),.7),gente=gente)
def esulta(n,y0=-9.5,r_=5,salto=0):
    r=R_(r_)
    for i in range(n): x=-7+(i%15)*1.0+r.uniform(-.2,.2); y=y0-(i//15)*.9; p=operaio(x,y,180+r.uniform(-25,25),i*3+1,braccia=((-.42,-.05,1.5),(.42,-.05,1.5)),bocca='o',testa=(-10,0)); p.location.z=.16*abs(math.sin(salto+i*1.3))
CAMS=dict(nuovo=((21,9,7.2),(0,2.6,7.3),31),vecchio=((18,8.5,5.4),(0,2.4,5.3),31))
if __name__=='__main__':
    sollevo(82); scatti([('sdr_n',*CAMS['nuovo'][:2],30,8),('sdr_n2',(4.6,15.5,7.2),(0,3,4.6),30,6)])
    # rampa da lontano con l'obelisco in cammino
    nuovo(); luce(); terra(); rampa(y0=-12,y1=30); obelisco(0,2,ZB+.55+.28,90,vest=1); rulli(2.,7); box(0,39,0,70,19,ZB,mat(TERRA,.95,tess=14),.1); base(0,-14.2,0,h=ZB); basilica(-17,44,0); case_intorno(50,9,-8)
    for q in(-1,1): [operaio(q*2.9,-2.5+i*1.5,(0 if q else 0),i*3+(q>0),z=ZB*.0+2.05,braccia=((-.14,-.45,.9),(.18,-.5,.95))) for i in range(3)]
    for q in(-1,1): corda((q*.4,2,ZB+.9),(q*.5,-13,ZB+.7),0,.04)
    fontana(3.1,-7.5,1.9,20,braccia=((-.34,-.05,.5),(.5,-.3,1.2)))
    scatti([('rampa_a',(20,-9,7.2),(0,1,2.9),35,8),('rampa_b',(5.5,-13,5.4),(0,2,3.9),34,4)])
    # smontano il castello
    nuovo(); luce(); terra(); castello(h=6.4,camp=0,prop=1); basilica(-15,24); case_intorno(28,9,-8)
    for j,(x,y) in enumerate(((-3.4,-6.2),(1.2,-7.2))):
        for i in range(3): operaio(x+i*1.15,y,-82,j*4+i*2+1,braccia=((-.1,-.1,1.62),(.1,-.1,1.62)),testa=(0,0))
        trave((x-.8,y-.05,1.72),(x+3.2,y-.05,1.72),.24)
    [trave((4.5+.3*(i%4),-4.5+.1*i,.12+.25*(i//4)),(9.5+.3*(i%4),-3.2+.1*i,.12+.25*(i//4)),.24) for i in range(12)]
    scatti([('smonta',(-.6,-15,2.6),(.2,-1,2.2),32,4)])
    # in piedi, tramonto
    sollevo(0,ora='sera'); esulta(30); scatti([('piedi_a',(3.5,-31,6.5),(0,0,7.9),33,8),('piedi_b',(5.6,-15.6,3.4),(0,0,9.6),24,8),('piedi_c',(-1.2,-15.5,2.3),(0,-7,2.1),32,3.5)])
