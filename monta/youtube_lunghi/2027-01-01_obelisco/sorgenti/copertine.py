import cv2,numpy as np
from comp import *
def sat(F,s=1.3,v=1.06): h=cv2.cvtColor(F,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]*=s; h[...,2]*=v; return cv2.cvtColor(np.clip(h,0,[179,255,255]).astype(np.uint8),cv2.COLOR_HSV2BGR)
def salva(f,F): cv2.imwrite(f,cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA),[1,94])
I=lambda n:sat(cv2.imread(f'b3/{n}.png')[:,:,:3].copy())
F=I('cop1'); metti(F,sp_testo('VIETATO\nPARLARE',215,GIALLO),1330,800); salva('cop_A.jpg',F)
F=I('cop2'); metti(F,sp_testo('VIETATO\nSPUTARE',190,GIALLO),960,890); salva('cop_B.jpg',F)
F=I('cop3'); metti(F,sp_testo('E SE\nCADE?',205,GIALLO),385,290); salva('cop_C.jpg',F)
for x in 'ABC': i=cv2.imread(f'cop_{x}.jpg'); cv2.imwrite(f'p_{x}.jpg',cv2.resize(i,(320,180),interpolation=3))
cv2.imwrite('m.jpg',np.hstack([cv2.resize(cv2.imread(f'cop_{x}.jpg'),(640,360)) for x in 'ABC']))
