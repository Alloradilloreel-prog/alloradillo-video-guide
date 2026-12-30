"""Ritaglia figure e teste dalle schede approvate."""
import cv2,numpy as np,os
R='/home/claude/agenti-gemini/libri/delitti_arte/immagini/riferimenti/'
F={'tobia':dict(fr=(634,65,278,919),lat=(1163,66,197,919),tq=(1642,66,265,926),v1=(188,1021,432,614),v2=(752,1029,433,602),v4=(1865,1018,419,616)),
'ada':dict(fr=(372,77,517,1093),lat=(1120,83,334,1087),tq=(1632,83,501,1097),v1=(231,1197,407,449),v2=(811,1195,386,451),v3=(1386,1195,384,454),v4=(1958,1195,394,449)),
'blanka':dict(fr=(546,79,330,1074),lat=(1114,89,250,1054),tq=(1611,87,321,1075),v1=(200,1164,438,470),v2=(795,1178,411,463),v3=(1328,1182,427,458),v4=(1882,1172,435,456)),
'spacco':dict(fr=(165,222,337,686),lat=(517,224,880,684),tq=(1446,219,518,695),sed=(1943,207,447,704),sacco=(716,1071,504,492),v1=(141,1082,423,435),v4=(1968,1022,407,489))}
os.makedirs('t',exist_ok=True)
for n,fs in F.items():
    im=cv2.imread(R+f'scheda_{n}.png'); bg=np.median(im[:40].reshape(-1,3),0); d=np.abs(im.astype(int)-bg).sum(2)
    h,w=d.shape; _,lab=cv2.connectedComponents((d<(9 if n=='ada' else 30)).astype(np.uint8),connectivity=4)
    ext=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]); ext=ext[ext>0]; fg=(~np.isin(lab,ext)).astype(np.uint8)
    # buchi di sfondo chiusi (fra braccio e corpo): regioni di colore quasi identico allo sfondo, grandi
    c,l2,st,_=cv2.connectedComponentsWithStats((d<14).astype(np.uint8),connectivity=4)
    for i in range(1,c):
        if 250<st[i][4]<60000 and n in('tobia','blanka') and st[i][1]<1000 and st[i][3]>60: fg[l2==i]=0
    fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    for k,(x,y,ww,hh) in fs.items():
        p=6; a=fg[y-p:y+hh+p,x-p:x+ww+p].copy(); c,l,s,_=cv2.connectedComponentsWithStats(a); 
        g=np.isin(l,[i for i in range(1,c) if s[i][4]>(max(400,.02*s[1:,4].max()) if n+k!='tobiav4' else s[1:,4].max()*.9)]).astype(np.uint8)
        if n=='ada':
            q=cv2.copyMakeBorder(g,30,30,30,30,cv2.BORDER_CONSTANT); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); z=[c_ for c_ in cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(c_)>4000]; q[:]=0; cv2.drawContours(q,z,-1,1,-1); q=cv2.morphologyEx(q,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); g=q[30:-30,30:-30]
        al=cv2.GaussianBlur(cv2.erode(g*255,np.ones((3,3),np.uint8)),(3,3),0)
        o=np.dstack([im[y-p:y+hh+p,x-p:x+ww+p],al]); o=cv2.resize(o,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC)
        cv2.imwrite(f't/{n}_{k}.png',o)
