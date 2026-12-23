import cv2,numpy as np
from su import su
R='/home/claude/agenti-gemini/libri/delitti_arte/immagini/'
def taglia(nome,f,x0,y0,x1,y1,tol=9,larg=1100):
    i=cv2.imread(f);i=i if x1 is None else i[y0:y1,x0:x1]
    if i.shape[1]>700:o=i
    else:o=su(i)
    s=larg/o.shape[1];o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LANCZOS4)
    h,w=o.shape[:2];m=np.zeros((h+2,w+2),np.uint8);b=cv2.GaussianBlur(o,(0,0),1.2)
    for x in range(0,w,8):
        for y in(0,h-1):
            if m[y+1,x+1]==0 and min(o[y,x])>200:cv2.floodFill(b.copy(),m,(x,y),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    for y in range(0,h,8):
        for x in(0,w-1):
            if m[y+1,x+1]==0 and min(o[y,x])>200:cv2.floodFill(b.copy(),m,(x,y),0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    a=255-m[1:-1,1:-1];n,l,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8));k=1+np.argmax(st[1:,4]);a=np.where(l==k,255,0).astype(np.uint8)
    if nome=='ada':
        c,_=cv2.findContours(cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);z=np.zeros_like(a);cv2.drawContours(z,c,-1,255,-1);z[:int(h*.72)]=a[:int(h*.72)];a=z
    a=cv2.erode(a,np.ones((3,3),np.uint8));a=cv2.GaussianBlur(a,(0,0),1.1);cv2.imwrite(f'sq/{nome}.png',np.dstack([o,a]));print(nome,o.shape)
if __name__=='__main__':
    S=R+'riferimenti/scheda_'
    taglia('ada',S+'ada.png',237,1175,655,1660);taglia('blanka',S+'blanka.png',1335,1160,1790,1660);taglia('spacco',S+'spacco.png',690,1040,1245,1590);taglia('tobia_tappi',S+'tobia.png',1265,1025,1815,1650)
    taglia('tobia',R+'uscite/006_pagine_fisse/vignetta_borbotta__gemini-3-pro-image.png',0,0,None,None)
    L=[]
    for n in('tobia','tobia_tappi','ada','blanka','spacco'):
        p=cv2.imread(f'sq/{n}.png',-1).astype(np.float32);a=p[...,3:]/255;q=(p[...,:3]*a+np.array([60,120,40.])*(1-a)).astype(np.uint8);L.append(cv2.resize(q,(int(q.shape[1]*480/q.shape[0]),480),interpolation=cv2.INTER_AREA))
    cv2.imwrite('g1.jpg',np.hstack(L))
