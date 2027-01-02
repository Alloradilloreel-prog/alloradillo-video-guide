# voce finta (rumore + silenzi) per provare i disegni prima della voce vera
import json,sys,subprocess,numpy as np
src,out=sys.argv[1:3]; import os; os.makedirs(out,exist_ok=True); C={}
for p in json.load(open(src))['pezzi']:
    t=.2; W=[]; x=[np.zeros(3200)]; r=np.random.default_rng(1)
    for line in p['testo'].split('\n'):
        for w in line.split():
            d=.06*len(w)+.05; W.append([w,round(t,2),round(t+d,2)]); x.append(r.normal(size=int(d*16000))*.1); t+=d
            if w[-1] in '.,?!:»': x.append(np.zeros(4000)); t+=.25
        x.append(np.zeros(12000)); t+=.75
    a=np.concatenate(x).astype(np.float32); subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','16000','-ac','1','-i','-',f"{out}/{p['id']}.flac"],input=a.tobytes(),check=True); C[p['id']]={'parole':W}
json.dump(C,open(out+'/controllo.json','w'))
