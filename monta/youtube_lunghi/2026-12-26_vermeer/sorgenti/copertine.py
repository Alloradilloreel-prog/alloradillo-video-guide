from scene import *
def fin(fr,n):
    fr=np.clip((fr.astype(np.float32)-8)*1.12,0,255).astype(np.uint8);cv2.imwrite(f'cop{n}.jpg',cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
# 1: parete vuota + ragazza, cerchio e freccia
c=(900,980,1800);fr=vista('P',c).copy()
fr=cv2.convertScaleAbs(fr,alpha=1.18,beta=6)
x,y=pw((1200,760),c);ellisse(fr,x,y,270,235,1,rgb=(230,60,40),sp=17)
posa(fr,testo('VUOTO?',210,wg=850,al='c'),470,190,1,True)
fin(fr,1)
def buco(c,cx,cy,rx,ry,lum=1.75):
    A=vista('P',c);B=vista('D',c);wx=campo(XQ,c);wy=campo(YQ,c);n=campo(Fh,c)
    d=np.sqrt(((wx-cx)/rx)**2+((wy-cy)/ry)**2)+n*.13;m=(np.clip((1-d)/.02+.5,0,1)*(campo(mCh,c)/255.)).astype(np.float32)
    B2=cv2.convertScaleAbs(B,alpha=lum,beta=14)
    # spessore del bordo: ombra in alto a sinistra dentro il buco, luce sul ciglio
    k=W/c[2];o=cv2.warpAffine(1-m,np.float32([[1,0,14*k],[0,1,16*k]]),(W,H),borderValue=1);o=cv2.GaussianBlur(o,(0,0),9*k)*m
    B2=np.clip(B2*(1-.75*o[...,None]),0,255).astype(np.uint8)
    fr=mix(cv2.convertScaleAbs(A,alpha=1.22,beta=6),B2,m)
    r=np.clip(cv2.GaussianBlur(m,(0,0),3.2*k)-m,0,1)[...,None]*1.7;return np.clip(fr*(1-r)+np.array([190,222,240])*r,0,255).astype(np.uint8)
c=(1030,770,2480);fr=buco(c,1265,225,215,170)
freccia(fr,pw((790,560),c),pw((1035,330),c),1,rgb=(230,50,34),sp=22,curva=.2)
fin(fr,2)
c=(1010,380,1260);fr=buco(c,1265,225,235,172,2.2)
posa(fr,testo('MURATO',230,wg=850),50,730,1);fin(fr,3)
s=np.hstack([cv2.imread(f'cop{i}.jpg') for i in (1,2,3)]);cv2.imwrite('/tmp/cop.jpg',np.vstack([cv2.resize(s,(1920,360)),np.pad(cv2.resize(s,(960,180),interpolation=cv2.INTER_AREA),((0,0),(0,960),(0,0)))]))
