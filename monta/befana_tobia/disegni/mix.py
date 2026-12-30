"""Voce sopra musica che si abbassa da sola. -> audio.wav (con musica nostra: vale ovunque) """
import numpy as np,json,subprocess
SR=48000;J=json.load(open('tempi.json'))['battute'];M=np.load('musica.npy').astype(np.float64);R=np.load('rumori.npy').astype(np.float64);Z=len(M);V=np.zeros((Z,2))
PAN={'bla':.12,'ada':-.12,'io2':-.35,'io3':.35,'lad':.2}
for k,(a,b) in J.items():
    x=np.load(f'battute/{k}.npy');i=int(a*SR);p=next((v for q,v in PAN.items() if k.startswith(q)),0);V[i:i+len(x),0]+=x*(1-max(0,p));V[i:i+len(x),1]+=x*(1+min(0,p))
e=np.abs(V).max(1);w=int(.02*SR);e=np.array([e[i:i+w].max() for i in range(0,Z,w)]);g=np.ones(len(e));s=1.
for i in range(len(e)):
    t=.36 if e[max(0,i-2):i+12].max()>.02 else 1.;s+=(t-s)*(.35 if t<s else .06);g[i]=s
g=np.interp(np.arange(Z),np.arange(len(e))*w,g)[:,None]
O=V*1.0+M*g*.42+R*.9;f=int(1.2*SR);O[-f:]*=np.linspace(1,0,f)[:,None]
O.astype(np.float32).tofile('/tmp/o.f32')
subprocess.run('ffmpeg -v error -y -f f32le -ar 48000 -ac 2 -i /tmp/o.f32 -af "acompressor=threshold=-16dB:ratio=2.5:attack=8:release=140,loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000" audio.wav',shell=True)
print(subprocess.run('ffmpeg -i audio.wav -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input (Integrated|True|LRA)"; ffmpeg -v error -y -i audio.wav -lavfi "showspectrumpic=s=1500x360:legend=0" /tmp/sp.png',shell=True,capture_output=True,text=True).stdout)
