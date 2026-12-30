"""Scarpe, visi e paese di Andrea (Gemini 30/12), ingranditi 4x."""
import cv2,numpy as np,os
from PIL import Image
def sfondo(f,soglia):
    im=cv2.imread(f);bg=np.median(im[:60].reshape(-1,3),0);d=np.abs(im.astype(int)-bg).sum(2);_,lab=cv2.connectedComponents((d<soglia).astype(np.uint8),connectivity=4);ext=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]);ext=ext[ext>0];return im,(~np.isin(lab,ext)).astype(np.uint8)
def salva(im,fg,b,nome,comp=1,stretto=False):
    x,y,w,h=[int(q*4) for q in b];a=fg[y:y+h,x:x+w].copy();n,l,s,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)));k=[1+i for i in np.argsort(-s[1:,4])[:comp]];a=np.isin(l,k).astype(np.uint8)
    if nome.startswith(('piedi','scarpa')):
        q=im[y:y+h,x:x+w].astype(int);om=((q.max(2)-q.min(2)<52)&(q.min(2)>150)).astype(np.uint8);om=cv2.morphologyEx(om,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));f=((1-a)|om).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(cv2.copyMakeBorder(f,1,1,1,1,cv2.BORDER_CONSTANT,value=1));a[(l==l[0,0])[1:-1,1:-1]]=0;a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((11,11),np.uint8))
    al=cv2.GaussianBlur(cv2.erode(a*255,np.ones((5,5),np.uint8)),(5,5),0);o=np.dstack([im[y:y+h,x:x+w],al])
    if stretto:
        ys,xs=np.where(al>128);o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]
    cv2.imwrite(f't/{nome}.png',o);print(nome,o.shape);return o
if os.path.exists('g_scarpe4.png'):
    im,fg=sfondo('g_scarpe4.png',95)
    A=salva(im,fg,(10,10,395,312),'piedi_nuovi_a',2,True);salva(im,fg,(428,10,414,312),'piedi_rotti',2,True);salva(im,fg,(858,10,396,312),'piedi_tobia_nuove',2,True)
    a=salva(im,fg,(168,362,432,300),'scarpa_fin_a',1);b=salva(im,fg,(168+508,362,432,300),'scarpa_fin_b',1)
    t=Image.open('t/cartellino.png').convert('RGBA');p=Image.open('t/piedi_nuovi_a.png').convert('RGBA');c=Image.new('RGBA',(p.width+260,p.height),(0,0,0,0));c.alpha_composite(p,(130,0));t=t.resize((520,int(520*t.height/t.width)));c.alpha_composite(t,(p.width-250,330));c.save('t/piedi_nuovi_b.png')
    p2=Image.new('RGBA',c.size,(0,0,0,0));p2.alpha_composite(p,(130,0));p2.save('t/piedi_nuovi_a.png')
if os.path.exists('g_visi4.png'):
    im,fg=sfondo('g_visi4.png',26)
    for k in range(4):salva(im,fg,(14+k*322.7,4,312,402),f'vi_{k}',1)
if os.path.exists('g_paese4.png'):
    im=cv2.imread('g_paese4.png');im=cv2.resize(im,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA);h,w=im.shape[:2];s=im.astype(int);B,G,R=s[...,0],s[...,1],s[...,2]
    blu=((B-R>34)&(R<88)&(B<170)).astype(np.uint8);blu[int(h*.66):]=0;blu=cv2.morphologyEx(blu,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
    n,l,st,_=cv2.connectedComponentsWithStats(blu);k=l[5,w//2];cielo=(l==k).astype(np.uint8)
    # fiocchi dipinti nel cielo: buchi piccoli
    n,l,st,_=cv2.connectedComponentsWithStats(1-cielo);
    for i in range(1,n):
        if st[i][4]<9000 and st[i][1]<h*.6:cielo[l==i]=1
    fg=1-cielo;fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));n,l,st,_=cv2.connectedComponentsWithStats(fg);fg=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    cv2.imwrite('t/paese.png',np.dstack([im,cv2.GaussianBlur(fg*255,(5,5),0)]));print('paese',im.shape)

a=Image.open('t/scarpa_fin_a.png').convert('RGBA');b=Image.open('t/scarpa_fin_b.png').convert('RGBA');A=np.asarray(a).astype(float);B=np.asarray(b).astype(float);w=A.shape[1];x=np.arange(w);m=np.clip((x-w*.60)/(w*.10),0,1)[None,:,None];Image.fromarray((A*(1-m)+B*m).astype(np.uint8)).save('t/scarpa_mix.png')
