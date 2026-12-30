import sys,cv2,numpy as np,scene
# guarda.py uscita.jpg colonne scala SECONDI...
o,n,s=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]);T=[float(x) if x[0].isdigit() else eval('scene.'+x,{'scene':scene}) for x in sys.argv[4:]]
I=[cv2.resize(np.ascontiguousarray(scene.fotogramma(int(t*25))),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) for t in T]
while len(I)%n:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+n]) for k in range(0,len(I),n)]),[cv2.IMWRITE_JPEG_QUALITY,90])
