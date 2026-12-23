import cv2,numpy as np,glob,os
F=sorted(glob.glob('/tmp/tob/tobia/*.jpg'));os.makedirs('/tmp/cv/tobia_png',exist_ok=True)
for f in F:
    b=cv2.imread(f).astype(np.float32);d=b[...,1]-np.maximum(b[...,0],b[...,2])   # verde in eccesso (fondo ~ 113)
    a=1-np.clip((d-22)/(78-22),0,1);a=np.clip((cv2.GaussianBlur(a.astype(np.float32),(0,0),.7)-.12)/.8,0,1)
    b[...,1]=np.minimum(b[...,1],np.maximum(b[...,0],b[...,2])+4)
    b=cv2.resize(b,(1024,1024),interpolation=cv2.INTER_CUBIC);a=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_CUBIC)
    s=cv2.GaussianBlur(b,(0,0),2);b=np.clip(b*1.6-s*.6,0,255)
    o='/tmp/cv/tobia_png/'+os.path.basename(f)[:-4]+'.png'
    if os.path.islink(o) or os.path.exists(o):os.remove(o)
    cv2.imwrite(o,np.dstack([b,np.clip(a,0,1)*255]).astype(np.uint8))
print(len(F),b.shape)
r=[]
for i in (0,40,80,120,160,187):
    p=cv2.imread(f'/tmp/cv/tobia_png/{i:04d}.png',-1).astype(np.float32);a=p[...,3:]/255;r.append(cv2.resize((p[...,:3]*a+np.array([60,90,150.])*(1-a)).astype(np.uint8),(400,400)))
cv2.imwrite('/tmp/cv/prova_t.jpg',np.vstack([np.hstack(r[:3]),np.hstack(r[3:])]))
