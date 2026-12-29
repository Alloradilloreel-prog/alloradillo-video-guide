import subprocess,os,json,re
from copioni import C
from taglia import sil,dur
SRC={k:('vb' if k in('tobia_4_cornice','tobia_1_vetrina','tobia_5_brocca') else 'v') for k in C}
# inizio di ogni battuta nella registrazione (whisper), poi corretto sui silenzi
B={'tobia_4_cornice':[0,3.54,5.88,9.84,14.04,16.62],'cruci_5_luna':[0,3.78,6.9,8.22,9.44,10.78,13.46],'cruci_1_vocali':[0,4.18,7.9,11.4,15.02],
'tobia_1_vetrina':[0,3.68,7.16,8.2,10.88],'cruci_4_opera':[0,3.86,6.48,10.52,17.12],'cruci_3_vipera':[0,5.12,9.48,13.32,17.86],
'tobia_3_ponte':[0,8.52,17.96,26.14],'tobia_5_brocca':[0,3.0,6.56,9.44,12.94],'tobia_2_gatto':[0,4.64,7.6,11.66,14.5]}
FINE={'tobia_3_ponte':28.9+.35}
# ritocchi chiesti dal giudice separato (29/12): pezzi tenuti di ogni battuta e nuovo secondo di partenza
R={('tobia_4_cornice',3):([(0,1.0),(2.33,9)],9.2),('cruci_5_luna',1):([(.90,1.60),(1.76,9)],3.6),('cruci_5_luna',2):(None,5.4),
('cruci_1_vocali',1):([(0,1.15),(1.33,9)],2.45),('tobia_1_vetrina',0):([(1.50,9),(1.32,1.44),(0,1.40)],.1),('tobia_5_brocca',3):(None,14.3),
('tobia_2_gatto',3):([(0,1.25),(1.41,9)],15.6)}
def run(a): subprocess.run(a,check=True)
os.makedirs('t',exist_ok=True); os.makedirs('out',exist_ok=True); rap={}
for k,righe in C.items():
    f=f'{SRC[k]}/{k}.flac'; D=FINE.get(k,dur(f)); S=sil(f,.12,-40); st=B[k]; pezzi=[]
    for i,(t0,testo) in enumerate(righe):
        # confine: il silenzio piu vicino che finisce attorno all'inizio stimato
        def bordo(x):
            c=[(a,b) for a,b in S if abs(b-x)<.75]; return max(c,key=lambda q:min(q[1]-q[0],1.2)-abs(q[1]-x)) if c else (x-.05,x)
        a=0 if i==0 else bordo(st[i])[1]-.05
        e=D if i==len(righe)-1 else bordo(st[i+1])[0]+.09
        w=f't/{k}_{i}.wav'
        # pause interne piu lunghe di 0,35 s accorciate
        run(['ffmpeg','-v','error','-y','-ss',f'{max(0,a):.3f}','-to',f'{e:.3f}','-i',f,'-af','silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration=0.30:stop_threshold=-42dB:stop_silence=0.26,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','48000','-ac','1',w]); 
        if (k,i) in R:
            seg,t0=R[(k,i)]
            if seg:
                d=dur(w); w2=w.replace('.wav','_r.wav'); g=[]
                for j,(x,y) in enumerate(seg):
                    y=min(y,d); g.append(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={y-x-.012:.3f}:d=0.012[s{j}]')
                run(['ffmpeg','-v','error','-y','-i',w,'-filter_complex',';'.join(g)+';'+''.join(f'[s{j}]' for j in range(len(seg)))+f'concat=n={len(seg)}:v=0:a=1[o]','-map','[o]',w2]); w=w2
        pezzi.append([t0,w,dur(w)])
    V=dur(f'{k}.mp4'); note=[]
    for i,p in enumerate(pezzi):
        lim=(pezzi[i+1][0] if i+1<len(pezzi) else V)-.12-p[0]; r=p[2]/lim
        q=1.0
        if r>1: q=min(r*1.01,1.14)
        p.append(q); note.append((p[0],round(p[2],2),round(lim,2),round(q,2)))
        if p[2]/q>lim+.02 and i+1<len(pezzi): pezzi[i+1][0]=round(p[0]+p[2]/q+.14,2)
    rap[k]=note
    inp=[];fl=[]
    for i,(t,w,d,q) in enumerate(pezzi):
        inp+=['-i',w]; fl.append(f'[{i+1}:a]atempo={q:.3f},loudnorm=I=-16:TP=-2:LRA=7,aresample=48000,adelay={int(t*1000)}|{int(t*1000)},apad=whole_dur={V}[v{i}]')
    n=len(pezzi)
    for s in ('','_suoni_nostri'):
        g=';'.join(fl)+';'+''.join(f'[v{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0:duration=longest,pan=stereo|c0=c0|c1=c0,asplit=2[vx][vk];[0:a]aresample=48000,volume=0.55[m];[m][vk]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=320[md];[md][vx]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89,loudnorm=I=-14.5:TP=-1.2:LRA=8,aresample=48000[a]'
        run(['ffmpeg','-v','error','-y','-i',f'{k}{s}.mp4']+inp+['-filter_complex',g,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(V),'-movflags','+faststart',f'out/{k}_voce{s}.mp4'])
for k,n in rap.items(): print(k,n)
