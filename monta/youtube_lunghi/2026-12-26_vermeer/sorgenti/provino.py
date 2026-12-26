import sys,cv2,numpy as np
from multiprocessing import Pool
def uno(a):
    import scene
    k,q=a;n=scene.S[k+1][0] if k+1<len(scene.S) else scene.FINE;T=scene.S[k][0]+(n-scene.S[k][0])*q
    f=cv2.resize(scene.fotogramma(int(T*25)),(480,270),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{k} {T:.1f}',(6,16),0,.45,(255,255,255),1);return f
if __name__=='__main__':
    import scene
    A=[(k,q) for k in range(int(sys.argv[1]),min(len(scene.S),int(sys.argv[2]))) for q in ([.5,.92] if len(sys.argv)<4 else [float(x) for x in sys.argv[3].split(',')])]
    with Pool(2) as p:L=p.map(uno,A,chunksize=4)
    while len(L)%4:L.append(np.zeros((270,480,3),np.uint8))
    cv2.imwrite('/tmp/prov.jpg',np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,85])
