import cv2,numpy as np,os
os.makedirs('tex',exist_ok=True); K=.5
im=cv2.resize(cv2.imread('/home/claude/reel-alloradillo/reel_societa/foto/munch_urlo/munch_urlo_1893_galleria_nazionale_oslo.jpg'),None,fx=K,fy=K,interpolation=cv2.INTER_AREA)[:, :905]
k=1.106*K; P=lambda l:(np.array(l)*k).astype(np.int32)
sx=P([(772,1120),(800,1115),(800,1180),(812,1250),(845,1310),(850,1360),(842,1440),(838,1500),(800,1490),(785,1400),(780,1330),(757,1260),(750,1180)])
dx=P([(1022,1115),(1050,1115),(1068,1180),(1062,1260),(1040,1330),(1035,1400),(1045,1460),(1015,1480),(990,1420),(980,1370),(985,1310),(1012,1240),(1022,1180)])
mh=np.zeros(im.shape[:2],np.uint8); cv2.fillPoly(mh,[sx,dx],255); big=cv2.dilate(mh,np.ones((9,9)))
sf=cv2.inpaint(im,big,7,cv2.INPAINT_TELEA)
def testa(b,aperta,occhi):
    x,y=(np.array([912,1310])*k).astype(int)
    if not aperta:
        m=np.zeros(b.shape[:2],np.uint8); cv2.ellipse(m,(x,y),(16,28),0,0,360,255,-1); b=cv2.inpaint(b,m,5,cv2.INPAINT_TELEA); cv2.line(b,(x-13,y+4),(x+12,y+2),(40,55,75),4,cv2.LINE_AA)
    if occhi is not None:
        for ex,ey in((852,1197),(958,1197)):
            c=(int(ex*k),int(ey*k)); cv2.ellipse(b,c,(15,12),0,0,360,(120,175,195),-1,cv2.LINE_AA)
            if occhi=='c': cv2.line(b,(c[0]-12,c[1]),(c[0]+12,c[1]),(40,50,70),4,cv2.LINE_AA)
            else: cv2.circle(b,(c[0]+int(occhi*8),c[1]+2),6,(25,30,40),-1,cv2.LINE_AA)
    return b
def fa(nome,mani,aperta,occhi):
    """mani 0 giu', 1 sulle orecchie"""
    if mani>=1: b=im.copy()
    else:
        b=sf.copy(); d=int((1-mani)*330*k)
        if mani>0:
            a=np.zeros_like(mh); g=np.zeros_like(im); a[d:]=mh[:-d]; g[d:]=im[:-d]; a[int(1475*k):]=0; b[a>0]=g[a>0]
    cv2.imwrite(f'tex/{nome}.png',testa(b,aperta,occhi))
fa('giu',0,0,0); fa('giu_c',0,0,'c'); fa('giu_g',0,0,-1); fa('m1',.35,0,-1); fa('m2',.7,0,-1); fa('su',1,1,None); fa('su_g',1,1,-1)
cv2.imwrite('q.jpg',np.hstack([cv2.imread(f'tex/{n}.png')[520:900,300:680] for n in('giu','giu_g','m1','m2','su','su_g')]))
