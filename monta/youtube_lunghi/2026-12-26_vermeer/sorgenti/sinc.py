import json,subprocess,difflib,re,unicodedata
nz=lambda t:re.findall(r"[a-z0-9]+",unicodedata.normalize('NFD',t.lower().replace("'",' ')).encode('ascii','ignore').decode())
J=json.load(open('tempi.json'))['righe'];B='/home/claude/alloradillo-video-guide/monta/youtube_lunghi/2026-12-26_vermeer/controllo/'
S=[]
for k in range(1,6):
    subprocess.run(f'rm -rf ctl/r{k}; git clone -q --depth 1 -b voci-vermeer_c{k} https://github.com/Alloradilloreel-prog/alloradillo-video-guide ctl/r{k}',shell=True)
    try:c=json.load(open(f'ctl/r{k}/controllo.json'))['tutto']
    except Exception as e:print(k,'niente',e);continue
    t0=json.load(open(B+f'vermeer_c{k}.json'))['t0']
    for w,s,e in c['parole']:
        for q in nz(w):S.append((q,round(s+t0,2)))
P=[(w,t,r['id']) for r in J for w,t in r['parole']]
D=[];ok=set()
for m in difflib.SequenceMatcher(None,[p[0] for p in P],[s[0] for s in S],autojunk=False).get_matching_blocks():
    for q in range(m.size):D.append((S[m.b+q][1]-P[m.a+q][1],P[m.a+q]));ok.add(m.a+q)
import numpy as np
x=np.array([d for d,_ in D]);print('parole riconosciute',len(ok),'su',len(P),'scarto mediano %.2f'%np.median(x),'95%% %.2f'%np.percentile(abs(x),95));print([ (round(d,1),p) for d,p in D if abs(d)>1][:20])
print('non riconosciute:',' '.join(f"{p[2]}:{p[0]}" for i,p in enumerate(P) if i not in ok))
