import subprocess,re,sys
from copioni import C
def sil(f,d,db):
    o=subprocess.run(['ffmpeg','-i',f,'-af',f'silencedetect=n={db}dB:d={d}','-f','null','-'],capture_output=True,text=True).stderr
    a=[float(x) for x in re.findall(r'silence_start: ([\d.-]+)',o)]; b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    return list(zip(a,b))
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
if __name__=='__main__':
    for k,v in C.items():
        f=f'v/{k}.flac'; D=dur(f); s=[(a,b) for a,b in sil(f,.25,-42) if a>.05 and b<D-.05]
        print(k,'battute',len(v),'dur',round(D,1),[(round(a,2),round(b-a,2)) for a,b in s])
