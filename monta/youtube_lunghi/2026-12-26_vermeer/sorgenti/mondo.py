"""Prepara i mondi (quadro con cornice su parete scura) e le maschere. Uscita: cache/*.npy"""
import cv2,numpy as np,os
from PIL import Image
D0='/home/claude/alloradillo-video-guide/monta/youtube_lunghi/2026-12-26_vermeer/'
P=cv2.imread(D0+'prima.jpg');D=cv2.imread(D0+'dopo.jpg');os.makedirs('cache',exist_ok=True)
H=np.array([[1.04144763e+00,-1.57462166e-03,-4.21888423e+01],[-2.04262158e-03,1.04167232e+00,-7.58621903e+01],[-2.76866797e-06,2.00040601e-06,1.]])
WW,WH,OX,OY=5200,3060,1640,290
yy,xx=np.mgrid[0:WH,0:WW].astype(np.float32)
rng=np.random.default_rng(3)
n=cv2.GaussianBlur(rng.normal(0,1,(WH//4,WW//4)).astype(np.float32),(0,0),6);n=cv2.resize(n/n.std(),(WW,WH))
g=np.exp(-(((xx-2600)/1900)**2+((yy-1300)/1500)**2))
bg=np.stack([(24+30*g),(27+34*g),(26+38*g)],-1)*(1+.025*n[...,None])
def incornicia(img,x0,y0,x1,y1):
    w=bg.copy()
    X0,Y0,X1,Y1=[int(round(v)) for v in (OX+x0,OY+y0,OX+x1,OY+y1)]
    s=np.zeros((WH,WW),np.float32);s[Y0-60:Y1+130,X0-60:X1+60]=1;s=cv2.GaussianBlur(s,(0,0),45);w*=1-.6*s[...,None]
    B=88
    for k in range(B):  # cornice: sagoma semplice, scura con filo d'oro
        u=k/B
        c=np.array([30,38,46.]) if .16<u<.78 else np.array([62,112,150.])
        l=.65+.5*np.sin(u*np.pi)
        a=(X0-B+k,Y0-B+k,X1+B-k,Y1+B-k)
        for lato,lu in ((0,1.12),(1,1.),(2,.72),(3,.82)):
            col=c*l*lu
            if lato==0:w[a[1],a[0]:a[2]]=col
            if lato==1:w[a[1]:a[3],a[0]]=col
            if lato==2:w[a[3]-1,a[0]:a[2]]=col
            if lato==3:w[a[1]:a[3],a[2]-1]=col
    w[Y0:Y1,X0:X1]=img
    return np.clip(w,0,255).astype(np.uint8)
T=np.array([[1,0,42],[0,1,75],[0,0,1.]])
Pw=cv2.warpPerspective(P,T@H,(1996,2612),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
mP=incornicia(Pw,-42,-75,1954,2537)
mD=incornicia(D,0,0,1920,2478)
# maschera del Cupido (quadro nel quadro), coordinate del quadro
k=1.24
poly=np.array([(603,-5),(1200,-5),(1197,60),(1190,200),(1167,420),(1142,640),(1126,830),(1110,1046),(612,1052)],float)*k
testa=np.array([(664,1060),(668,1010),(690,972),(730,948),(790,938),(830,948),(858,985),(862,1060)],float)*k
def mk(pts,sf,inv=None):
    m=np.zeros((WH,WW),np.uint8);cv2.fillPoly(m,[np.round(pts+[OX,OY]).astype(int)],255)
    if inv is not None: cv2.fillPoly(m,[np.round(inv+[OX,OY]).astype(int)],0)
    return cv2.GaussianBlur(m,(0,0),sf)
mC=mk(poly,5,testa)
# DW: quadro pulito ma col muro ancora sopra il Cupido
A=mP.astype(np.float32);B=mD.astype(np.float32)
za=A[OY+1360:OY+1700,OX+1130:OX+1330].reshape(-1,3).mean(0);zb=B[OY+1360:OY+1700,OX+1130:OX+1330].reshape(-1,3).mean(0)
gain=zb/za;print('guadagno',gain)
muro=np.clip(A*(0.62+.38*gain),0,255);a=(mC/255.)[...,None]
mW=(muro*a+B*(1-a)).astype(np.uint8)
# lastra: ricostruzione grafica, fredda
gr=cv2.cvtColor(mD,cv2.COLOR_BGR2GRAY);cl=cv2.createCLAHE(2.6,(10,10)).apply(gr).astype(np.float32)/255
grP=cv2.cvtColor(mP,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
v=np.clip(cl*1.05,0,1)**.9
r=cv2.GaussianBlur(v,(0,0),1.6);v=np.clip(r*.85+.1*cv2.GaussianBlur(grP,(0,0),3)+.02*n,0,1)
mX=np.stack([40+205*v,24+198*v,12+178*v],-1);mX=np.clip(mX,0,255).astype(np.uint8)
ins=np.zeros((WH,WW),bool);ins[OY:OY+2478,OX:OX+1920]=1;mX[~ins]=(mD[~ins]*.55).astype(np.uint8)
# campo di rumore per le raschiature (0..1): fronte da sinistra/alto + pennellate
q=rng.normal(0,1,(WH//4,WW//4)).astype(np.float32)
f=cv2.GaussianBlur(q,(0,0),14);f/=f.std();f2=cv2.GaussianBlur(q,(0,0),sigmaX=5,sigmaY=1.6);f2/=f2.std()
F=cv2.resize(f*.55+f2*.25,(WW,WH))
for nome,m in dict(P=mP,D=mD,W=mW,X=mX).items():
    np.save(f'cache/{nome}0.npy',m);np.save(f'cache/{nome}1.npy',cv2.resize(m,(WW//2,WH//2),interpolation=cv2.INTER_AREA))
np.save('cache/mC.npy',mC);np.save('cache/F.npy',F.astype(np.float32))
cv2.imwrite('/tmp/mondi.jpg',np.vstack([np.hstack([cv2.resize(x,(1000,588)) for x in (mP,mW)]),np.hstack([cv2.resize(x,(1000,588)) for x in (mX,mD)])]))
