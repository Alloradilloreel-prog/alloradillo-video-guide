import sys,json,subprocess,numpy as np,glob
from faster_whisper import WhisperModel
m=WhisperModel("large-v3-turbo",compute_type="int8")
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ar","16000","-ac","1","-f","f32le","-"],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,language="it",word_timestamps=True,condition_on_previous_text=False)
    W=[[w.word.strip(),round(w.start,2),round(w.end,2)] for q in s for w in q.words]
    d,k=f.split('/');k=k[:-5];c=json.load(open(d+'/controllo.json'));c[k]['parole']=W;json.dump(c,open(d+'/controllo.json','w'),ensure_ascii=False)
    print(k,' '.join(w[0] for w in W),flush=True)
