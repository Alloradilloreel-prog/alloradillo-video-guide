import sys,cv2,scene as S
for t in map(float,sys.argv[2:]): cv2.imwrite(f'{sys.argv[1]}/f_{t:05.1f}.jpg',cv2.resize(S.fotogramma(int(t*25)),(960,540),interpolation=3),[1,88])
