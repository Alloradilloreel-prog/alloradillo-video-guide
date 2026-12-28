"""quadro -> mondo 16:9 (il quadro intero sta a schermo su una parete scura) a tre risoluzioni. Uso: prepara_mondo.py QUADRO.jpg"""
import cv2,numpy as np,json,os,sys
a=cv2.imread(sys.argv[1]);QH,QW=a.shape[:2];os.makedirs('cache',exist_ok=True)
OY=int(QH*.045);WH=QH+2*OY;WW=int(WH*16/9)//4*4;WH=WH//4*4;OX=(WW-QW)//2
yy,xx=np.mgrid[0:WH//4,0:WW//4].astype(np.float32)
g=np.exp(-(((xx-WW/8)/(WW*.17))**2+((yy-WH*.1)/(WH*.17))**2))
rg=np.random.default_rng(3);n=cv2.GaussianBlur(rg.normal(0,1,g.shape).astype(np.float32),(0,0),2)*6
base=np.stack([(60*(.35+.95*g)+n*.8),(43*(.35+.95*g)+n*.7),(33*(.35+.95*g)+n*.7)],-1)
# ombra del quadro sulla parete
o=np.zeros(g.shape,np.float32);o[(OY+60)//4:(OY+QH+60)//4,(OX+50)//4:(OX+QW+50)//4]=1;o=cv2.GaussianBlur(o,(0,0),28)
base=np.clip(base*(1-.6*o[...,None]),0,255).astype(np.uint8);P=cv2.resize(base,(WW,WH),interpolation=cv2.INTER_CUBIC)
def salva(k,q):
    w=P.copy();w[OY:OY+QH,OX:OX+QW]=q
    for i in range(3):np.save(f'cache/{k}{i}.npy',w);w=cv2.resize(w,(w.shape[1]//2,w.shape[0]//2),interpolation=cv2.INTER_AREA)
q=cv2.convertScaleAbs(a,alpha=1.12,beta=3);hs=cv2.cvtColor(q,cv2.COLOR_BGR2HSV).astype(np.float32);hs[...,1]=np.clip(hs[...,1]*1.08,0,255);q=cv2.cvtColor(hs.astype(np.uint8),cv2.COLOR_HSV2BGR)
salva('P',q)
# I: grafite che risalta (elaborazione nostra della foto, NON una foto a infrarossi)
f=a.astype(np.float32);r=f[...,2]*.5+f[...,1]*.5;lo=cv2.GaussianBlur(r,(0,0),12);d=cv2.GaussianBlur(r-lo,(0,0),1.1)
v=np.clip(150+(lo-lo.mean())*.35+np.where(d<0,d*8,d*2.2),0,255);salva('I',np.stack([v*.93,v*.97,v],-1).astype(np.uint8))
json.dump(dict(QW=QW,QH=QH,OX=OX,OY=OY,WW=WW,WH=WH,mondi=['P','I']),open('cache/mondo.json','w'));print(WW,WH,OX,OY)
