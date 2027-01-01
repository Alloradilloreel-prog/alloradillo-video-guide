"""Toglie la bocca animata finita sotto il naso (Befane a figura intera): ricopia la bocca disegnata dal volto pulito, allineato con SIFT."""
import cv2,numpy as np,os,sys
S=cv2.SIFT_create(4000,contrastThreshold=.01)
ref=cv2.imread('F/%05d.jpg'%round(54.4*24)); H,W=ref.shape[:2]
print(W,H)
cv2.imwrite('ref.png',ref)
k=W/1920
# volto pulito: riquadro in px 1920 letto a occhio
X0,Y0,X1,Y1=[int(v*k) for v in (775,75,1000,345)]
fc=ref[Y0:Y1,X0:X1].copy(); cv2.imwrite('fc.png',cv2.resize(fc,None,fx=3,fy=3))
if len(sys.argv)>1: sys.exit()
mf=np.zeros(fc.shape[:2],np.uint8); cv2.ellipse(mf,(104,120),(88,90),0,0,360,255,-1); mf[172:225,70:140]=0
kf,df=S.detectAndCompute(fc,mf)
pm=np.zeros(fc.shape[:2],np.float32); cv2.ellipse(pm,(105,199),(38,22),0,0,360,1.,-1); pm=cv2.GaussianBlur(pm,(0,0),3)
os.system('cp -al F F2')
log=[]
for n in range(round(52.2*24),round(56.6*24)):
    p='F/%05d.jpg'%n
    if not os.path.exists(p): continue
    im=cv2.imread(p); out=im.copy(); kk,dd=S.detectAndCompute(im,None); pts=np.array([q.pt for q in kk]); usa=np.ones(len(kk),bool); tr=[]
    for _ in range(3):
        ix=np.where(usa)[0]
        if len(ix)<20: break
        m=cv2.BFMatcher().knnMatch(df,dd[ix],k=4); A=[];B=[]
        for r in m:
            for q in r:
                if q.distance<r[0].distance*1.25+1 and q.distance<260: A.append(kf[q.queryIdx].pt); B.append(pts[ix[q.trainIdx]])
        if len(A)<8: break
        M,inl=cv2.estimateAffinePartial2D(np.float32(A),np.float32(B),method=cv2.RANSAC,ransacReprojThreshold=2.2,maxIters=20000,confidence=.999)
        s=np.hypot(M[0,0],M[1,0]) if M is not None else 0
        if M is None or inl.sum()<14 or not .6<s<1.6: break
        w=cv2.warpAffine(fc,M,(W,H),flags=cv2.INTER_CUBIC); a=cv2.warpAffine(pm,M,(W,H)); reg=cv2.warpAffine((mf>0).astype(np.uint8),M,(W,H))>0
        g=(im[reg].mean(0)+1)/(w[reg].mean(0)+1)
        out=(out*(1-a[...,None])+np.clip(w*g,0,255)*a[...,None]); tr.append((round(float(M[0,2])),round(s,2),int(inl.sum())))
        box=cv2.transform(np.float32([[[0,0],[225,0],[225,270],[0,270]]]),M)[0]; ins=np.array([cv2.pointPolygonTest(box,(float(x),float(y)),False)>=0 for x,y in pts]); usa&=~ins
    f2='F2/%05d.jpg'%n; os.remove(f2); cv2.imwrite(f2,np.clip(out,0,255).astype(np.uint8),[1,96]); log.append((n,tr))
for l in log[::4]: print(l)
print([l[0] for l in log if not l[1]])
