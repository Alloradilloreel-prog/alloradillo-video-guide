import cv2,numpy as np,sys
d=sys.argv[1]; T=[float(x) for x in sys.argv[2:]]; I=[cv2.resize(cv2.imread(f'{d}/{int(round(t*10)):04d}.png'),(243,432)) for t in T]
n=8; I+= [I[0]*0]*((-len(I))%n); cv2.imwrite('f.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
