"""Taglia le voci in battute e scrive tempi.json + bocche.json (12 pose al secondo)."""
import json,subprocess,numpy as np,os
SR=48000
def leggi(f):
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
# nome: (file, da, a, inizio nel film)
B={'nar1':('nar',0,5.85,.75),'ada1':('ada',0,3.35,7.0),'nar2':('nar',6.55,12.8,10.7),'bla1':('blanka',0,1.75,17.1),
'io1':('befana',0,.85,19.0),'io2':('ladro',0,.95,19.75),'io3':('ladro2',0,.7,20.6),'bla2':('blanka',2.9,7.2,21.6),
'ada2':('ada',3.75,10.1,26.3),'nar3':('nar',13.6,17.24,35.1),'tob1':('tobia',0,2.3,44.2),'tob2':('tobia',4.05,4.95,46.9),
'tob3':('tobia',6.3,7.75,48.2),'lad1':('ladro',1.65,3.16,50.6),'bef1':('befana',1.72,3.72,56.5),'tob4':('tobia',10.68,11.5,59.9),
'tob5':('tobia',13.42,14.28,61.7),'ada3':('ada',10.88,12.85,66.3),'bla3':('blanka',8.12,10.08,69.3)}
os.makedirs('battute',exist_ok=True); T={};M={}
cache={}
for k,(f,a,b,s) in B.items():
    if f not in cache: cache[f]=leggi(f'voci/{f}.flac')
    x=cache[f][int(a*SR):int(b*SR)].copy(); n=int(.015*SR); x[:n]*=np.linspace(0,1,n); m=int(.06*SR); x[-m:]*=np.linspace(1,0,m)
    x*=.115/max(1e-6,np.sqrt(np.mean(x[np.abs(x)>.01]**2))); x=np.clip(x,-.98,.98); np.save(f'battute/{k}.npy',x)
    w=SR//12; r=[float(np.sqrt(np.mean(x[i:i+w]**2))) for i in range(0,len(x),w)]; mx=max(r)
    M[k]=[0 if v<.16*mx else 1 if v<.55*mx else 2 for v in r]; T[k]=[s,round(s+len(x)/SR,2)]
json.dump({'battute':T,'bocche':M},open('tempi.json','w')); print(T)
