import torch;_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'weights_only':False})
import numpy as np,glob,subprocess,sys
from resemblyzer import VoiceEncoder,preprocess_wav
e=VoiceEncoder('cpu',verbose=False)
def L(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
import librosa
F=sorted(glob.glob('v?/*.flac'));E=[]
for f in F:
    x=L(f);E.append(e.embed_utterance(preprocess_wav(x,16000)))
    f0,_,_=librosa.pyin(x,fmin=90,fmax=420,sr=16000,frame_length=1024,hop_length=512);q=f0[~np.isnan(f0)]
    S=np.abs(librosa.stft(x,n_fft=1024))**2;fr=librosa.fft_frequencies(sr=16000,n_fft=1024);m=S.mean(1);b=lambda a,c:10*np.log10(m[(fr>=a)&(fr<c)].mean()/m[(fr>=200)&(fr<1000)].mean())
    print(f,'F0 mediana %.0f'%np.median(q),'spread %.2f'%(np.log2(np.percentile(q,90)/np.percentile(q,10))),'2-4k %.1f 4-8k %.1f 80-200 %.1f'%(b(2000,4000),b(4000,8000),b(80,200)))
E=np.array(E);print(np.round(E@E.T,2))
