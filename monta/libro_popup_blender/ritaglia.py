import cv2,numpy as np
R='/home/claude/agenti-gemini/libri/delitti_arte/immagini/riferimenti/scheda_'
K=2528/760
def t(nome,src,x0,y0,x1,y1,canc=()):
    i=cv2.imread(R+src+'.png')
    bg=i[5,5].tolist()
    for a,b,c,d in canc:cv2.rectangle(i,(int(a*K),int(b*K)),(int(c*K),int(d*K)),bg,-1)
    o=i[int(y0*K):int(y1*K),int(x0*K):int(x1*K)].copy();h,w=o.shape[:2]
    d=np.abs(o.astype(int)-np.array(bg)).max(2)
    m=np.zeros((h+2,w+2),np.uint8);b=cv2.GaussianBlur(o,(0,0),.8)
    f=cv2.copyMakeBorder(b,1,1,1,1,cv2.BORDER_CONSTANT,value=bg);m=np.zeros((h+4,w+4),np.uint8)
    cv2.floodFill(f,m,(0,0),0,(11,)*3,(11,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    a=255-m[2:-2,2:-2];n,l,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8));a=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
    # buchi veri fra gambe e braccia: restano ritagliati solo se grandi e del colore di fondo
    cv2.imwrite(f't/{nome}.png',np.dstack([o,a]));print(nome,o.shape)
t('tobia','tobia',485,10,585,302)
t('ada','ada',100,15,275,358,[(100,185,122,240),(122,226,133,238)])
t('blanka','blanka',160,20,270,350)
t('spacco','spacco',575,55,720,277)
i=cv2.imread('/home/claude/agenti-gemini/libri/delitti_arte/immagini/uscite/027_ritocco_codice_V13/venezia_V13__gemini-3-pro-image.png');print(i.shape);cv2.imwrite('v13.jpg',cv2.resize(i,None,fx=.4,fy=.4))
L=[]
for n in('tobia','ada','blanka','spacco'):
    p=cv2.imread(f't/{n}.png',-1).astype(np.float32);a=p[...,3:]/255;q=(p[...,:3]*a+np.array([60,120,40.])*(1-a)).astype(np.uint8);L.append(cv2.resize(q,(int(q.shape[1]*800/q.shape[0]),800),interpolation=cv2.INTER_AREA))
cv2.imwrite('g.jpg',np.hstack(L))
