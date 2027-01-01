import sys,cv2,scene as S,numpy as np
from multiprocessing import Pool
def f(t):
    i=cv2.resize(S.fotogramma(int(t*25)),(480,270),interpolation=3); cv2.putText(i,f'{t:.1f}',(6,16),0,.5,(0,0,255),2); return i
if __name__=='__main__':
    T=[]
    for s in S.SH:
        d=s['t1']-s['t']; T.append(s['t']+d*.72)
    with Pool(2) as p: L=p.map(f,T)
    n=40
    for k in range(0,len(L),n):
        b=L[k:k+n]; b+=[np.zeros_like(L[0])]*(-len(b)%4); cv2.imwrite(f'g/v{k//n}.jpg',np.vstack([np.hstack(b[j:j+4]) for j in range(0,len(b),4)]),[1,84])
