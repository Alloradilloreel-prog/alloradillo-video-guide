import cv2,numpy as np
from comp import *
def base(n,cx,cy,zo): im,q=fermo(n); return ripresa(im,q,cx,cy,zo,0)
def salva(f,F): cv2.imwrite(f,cv2.resize(F,(1280,720),interpolation=cv2.INTER_AREA),[1,94])
def sat(F,s=1.18,v=1.08): h=cv2.cvtColor(F,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]*=s; h[...,2]*=v; return cv2.cvtColor(np.clip(h,0,[179,255,255]).astype(np.uint8),cv2.COLOR_HSV2BGR)
# A: sigaretta in corsia
F=filo(1372,380,1.3,.95)(fermo('osp_b')[0].copy(),3.); F=ripresa(F,None,.72,.5,1.25,0); F=sat(F,1.45,1.08); metti(F,sp_testo("PERMESSO",225,GIALLO),730,930); salva('cop_A.jpg',F)
# B: Paolo al cinema nel fumo
F=filo(393,412,1.8,.9)(fermo('cine_c')[0].copy(),3.); F=ripresa(F,None,.42,.5,1.12,0); F=sat(np.clip(F*1.55+8,0,255).astype(np.uint8)); F=nebbia(F,4,.22); metti(F,sp_testo('8 ANNI',230,GIALLO),1330,940); salva('cop_B.jpg',F)
# C: cavallo in mezzo al corso + anno
F=base('corso_c',.47,.47,1.12); F=sat(F); metti(F,sp_testo('1973',330,GIALLO),1390,890); salva('cop_C.jpg',F)
