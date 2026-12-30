import sys,cv2,numpy as np,scene
o=sys.argv[1];i,j=int(sys.argv[2]),int(sys.argv[3]);n=int(sys.argv[4]) if len(sys.argv)>4 else 2
I=[];T=[s for s,_ in scene.SC]+[scene.FINE]
for k in range(i,min(j,len(scene.SC))):
    a,b=T[k],T[k+1]
    for q in range(n):
        t=a+(b-a)*((q+.75)/(n+.35)); 
        try:F=cv2.resize(np.ascontiguousarray(scene.fotogramma(int(t*25))),(640,360),interpolation=cv2.INTER_AREA)
        except Exception as e:
            import traceback;traceback.print_exc();F=np.zeros((360,640,3),np.uint8)
        cv2.putText(F,f'{k}:{scene.SC[k][1].__name__} {t:.1f}',(8,352),0,.6,(255,255,255),3);cv2.putText(F,f'{k}:{scene.SC[k][1].__name__} {t:.1f}',(8,352),0,.6,(0,0,0),1);I.append(F)
while len(I)%4:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+4]) for k in range(0,len(I),4)]),[1,85])
