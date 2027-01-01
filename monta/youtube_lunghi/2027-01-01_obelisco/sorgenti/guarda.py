import sys,cv2,scene as S,numpy as np
L=[]
for t in map(float,sys.argv[2:]):
    i=cv2.resize(S.fotogramma(int(t*25)),(640,360),interpolation=3); cv2.putText(i,f'{t:.1f}',(6,18),0,.55,(0,0,255),2); L.append(i)
while len(L)%3: L.append(np.zeros_like(L[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[k:k+3]) for k in range(0,len(L),3)]),[1,86])
