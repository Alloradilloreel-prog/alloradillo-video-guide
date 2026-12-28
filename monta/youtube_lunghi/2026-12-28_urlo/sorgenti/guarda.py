import scene,cv2,sys,numpy as np
L=[cv2.resize(scene.fotogramma(int(float(t)*25)),(960,540),interpolation=cv2.INTER_AREA) for t in sys.argv[1:]]
if len(L)%2:L.append(L[0]*0)
cv2.imwrite('/tmp/g.jpg',np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]))
