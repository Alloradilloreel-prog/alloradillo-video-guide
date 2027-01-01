KK=(1,2,3,4)
import json,subprocess,difflib,re,unicodedata,numpy as np
nz=lambda t:re.findall(r"[a-z0-9]+",unicodedata.normalize("NFD",t.lower().replace(chr(39)," ")).encode("ascii","ignore").decode())
J=json.load(open('tempi.json'))['righe'];B='/home/claude/r/avg/monta/youtube_lunghi/2027-01-01_obelisco/controllo/';S=[]
from num2words import num2words
for k in KK:
    subprocess.run(f'rm -rf ctl4/r{k}; git clone -q --depth 1 -b voci-obelisco_c{k} https://github.com/Alloradilloreel-prog/alloradillo-video-guide ctl4/r{k}',shell=True)
    c=json.load(open(f'ctl4/r{k}/controllo.json'))['tutto'];t0=json.load(open(B+f'obelisco_c{k}.json'))['t0'];print(k,{q:v for q,v in c.items() if q!='parole'})
    for w,s,e in c['parole']:
        w=re.sub(r'\d+',lambda m:' '+num2words(int(m[0]),lang='it')+' ',w)
        for q in nz(w):S.append((q,round(s+t0,2)))
P=[(w,t,r['id']) for r in J for w,t in r['parole']];D=[];ok=set()
for m in difflib.SequenceMatcher(None,[p[0] for p in P],[s[0] for s in S],autojunk=False).get_matching_blocks():
    for q in range(m.size):D.append((S[m.b+q][1]-P[m.a+q][1],P[m.a+q]));ok.add(m.a+q)
x=np.array([d for d,_ in D]);print('riconosciute',len(ok),'su',len(P),'scarto mediano %.2f'%np.median(x),'95%% %.2f'%np.percentile(abs(x),95));print([(round(d,1),p) for d,p in D if abs(d)>.7][:20])
print('non riconosciute:',' '.join(f"{p[2]}:{p[0]}" for i,p in enumerate(P) if i not in ok))
