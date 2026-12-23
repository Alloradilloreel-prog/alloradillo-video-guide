import cv2,numpy as np,subprocess
FPS=30;SR=48000
m=cv2.cvtColor(cv2.imread('mondo.png'),cv2.COLOR_BGR2RGB);f=cv2.cvtColor(cv2.imread('fine.png'),cv2.COLOR_BGR2RGB)
f=cv2.resize(f,(1920,1080),interpolation=cv2.INTER_AREA);W=np.concatenate([m,f],1)
V=(290,86,514,908);H=(360,70,1200,675)
C=[('baarle',0,4.0,V),('isola',0,4.7,V),('urlo',0,3.95,V),('gatto',2.6,3.6,V),('tre',0,5.6,H)]
SL=.4;FIN=4.6
def raw(n,a,d,w,h):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f'v_{n}.mp4','-vf',('crop=790:1396:145:60,' if n=='gatto' else '')+f'fps={FPS},scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,h,w,3)
def aud(src,a,d):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',src,'-af','loudnorm=I=-16:TP=-2','-ar',str(SR),'-ac','2','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
fr=[];t=0;st=[]
for n,a,d,b in C: st.append(t);t+=d+SL
fin=t;TOT=t+FIN;N=int(TOT*FPS);A=np.zeros((int(TOT*SR)+SR,2),np.float32)
clip=[raw(n,a,d,b[2],b[3]) for n,a,d,b in C]
def metti(x,t0,fi=.03,fo=.3,g=1):
    i=int(t0*SR);k=int(fi*SR);j=int(fo*SR);x[:k]*=np.linspace(0,1,k)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];x=x[:len(A)-i];A[i:i+len(x)]+=x*g
for (n,a,d,b),s in zip(C,st): metti(aud(f'v_{n}.mp4',a,d+.15),s,fo=.18)
r=np.random.default_rng(1)
for s in st[1:]+[fin]:  # fruscio del passaggio
    k=int(.5*SR);z=np.convolve(r.standard_normal(k),np.ones(24)/24,'same').astype(np.float32);z*=np.sin(np.linspace(0,np.pi,k))**2*.22;metti(np.stack([z,z],1),s-SL-.03)
metti(aud('/home/claude/reel-alloradillo/brani_yt/Little Samba.mp3',8,FIN+.3),fin-.3,fi=.4,fo=1.6,g=.75)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','t_v.mp4'],stdin=subprocess.PIPE)
for i in range(N):
    q=i/FPS;k=max(j for j,s in enumerate(st+[fin]) if q>=s) if q<fin else 5
    x=k*1920
    if k<5 and q>st[k]+C[k][2]:
        u=(q-st[k]-C[k][2])/SL;u=min(1,max(0,u));x+=1920*u*u*(3-2*u)
    x=int(round(x));F=W[:,x:x+1920].copy()
    for j,(n,a,d,b) in enumerate(C):
        X=j*1920+b[0]-x
        if X>=1920 or X+b[2]<=0: continue
        g=clip[j][min(len(clip[j])-1,max(0,int((q-st[j])*FPS)))]
        l=max(0,-X);rr=min(b[2],1920-X);F[b[1]:b[1]+b[3],X+l:X+rr]=g[:,l:rr]
    if k==5:
        z=1+.035*(q-fin)/FIN;M=cv2.getRotationMatrix2D((960,610),0,z);F=cv2.warpAffine(F,M,(1920,1080),flags=cv2.INTER_LINEAR)
    p.stdin.write(F.tobytes())
p.stdin.close();p.wait();A=np.clip(A[:int(TOT*SR)],-1,1);A.tofile('t.f32')
subprocess.run(f'ffmpeg -v error -y -i t_v.mp4 -f f32le -ar {SR} -ac 2 -i t.f32 -af loudnorm=I=-14.5:TP=-1.5 -ar 48000 -c:v copy -c:a aac -b:a 192k -movflags +faststart trailer.mp4',shell=True);print(TOT)
