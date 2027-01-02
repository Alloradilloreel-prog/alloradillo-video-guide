"""Taglia le voci riga per riga, le mette in fila e scrive tempi.json + voce.wav (48k mono)."""
import json,re,os,subprocess,difflib,unicodedata,numpy as np,soundfile as sf
R=48000
S=[];k=None
for l in open('copione.txt').read().splitlines():
    if l.startswith('#'): k=l[1:]
    elif l: S.append(dict(sez=k,chi=l[0],testo=l[2:]))
for s in {x['sez'] for x in S}:
    for i,x in enumerate([x for x in S if x['sez']==s]): x['id']=f'{s}.{i}'
nz=lambda t:[w for w in re.findall(r"[a-z0-9]+",unicodedata.normalize('NFD',t.lower().replace("'",' ')).encode('ascii','ignore').decode())]
src={}
NOMI=json.load(open('nomi.json')) if os.path.exists('nomi.json') else {}
def cifre(W):   # il riascolto scrive 1819, F, N: li riporta alle parole del copione
    from num2words import num2words
    o=[];U=[]
    for w,s,e in W:   # «600» + «.000» = 600000; nomi che il riascolto scrive a modo suo
        if re.match(r'^\.000',w) and U: U[-1]=[U[-1][0]+'000',U[-1][1],e];continue
        if w=='gente' and U and U[-1][0]=='Una': U[-1]=['Un',U[-1][1],s];w='agente'
        w=NOMI.get(w.strip(".,;:!?'"),w);U.append([w,s,e])
    W=U
    for w,s,e in W:
        w2=re.sub(r'(\d)[.,](\d{3})',r'\1\2',w); w2=re.sub(r'\d+',lambda m:' '+num2words(int(m[0]),lang='it')+' ',w2.replace(',',' e ') if re.search(r'\d,\d',w2) else w2)
        w2={'F':'effe','N':'enne'}.get(w2.strip('.,;:!? '),w2); o.append([w2,s,e])
    return o
CFG=json.load(open('voci.json'))   # {"chi":{"U":"urlo"},"scarta":[]}: lettera del copione -> id del pezzo; N -> n_SEZIONE
import glob
for d in sorted(glob.glob('v[0-9]*')):
    if os.path.exists(d+'/controllo.json'):
        for key,v in json.load(open(d+'/controllo.json')).items():
            if 'parole' in v and d+'/'+key not in CFG.get('scarta',[]): src[key]=(f'{d}/{key}.flac',v['parole'])
def leggi(f,v=1.):
    b=subprocess.run(['ffmpeg','-v','error','-i',f,'-af','highpass=f=70'+(f',atempo={v}' if v!=1 else ''),'-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).copy()
def silenzi(x,soglia=-42,minimo=.22):
    h=R//100;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-9)
    ref=np.percentile(e,90);q=e<ref+soglia+18;out=[];i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]:j+=1
            if (j-i)*.01>=minimo: out.append((i*.01,j*.01))
            i=j
        else:i+=1
    return out
righe={}
chiave=lambda x:CFG.get('righe',{}).get(x['id']) or ('n_'+x['sez'] if x['chi']=='N' else CFG['chi'][x['chi']])
for key in dict.fromkeys(chiave(x) for x in S):
    L=[x for x in S if chiave(x)==key]
    if key not in src:
        for x in L: righe.setdefault(x['id'],None)
        continue
    f,W=src[key];W=cifre(W);_v=CFG.get('vel',{}).get(key,1.);x0=leggi(f,_v);W=[[w,s/_v,e/_v] for w,s,e in W]   # «vel»: pezzo letto troppo piano, accelerato senza cambiare timbro
    if key in CFG.get('fine',{}): x0=x0[:int(CFG['fine'][key]*R)];W=[w for w in W if w[2]<=CFG['fine'][key]+.1]   # il pezzo contiene in coda righe rifatte altrove: si taglia;x0=x0/np.sqrt((x0[np.abs(x0)>.02]**2).mean())*.12
    sil=silenzi(x0);dur=len(x0)/R
    a=[];ia=[]   # parole del copione
    for li,x in enumerate(L):
        for w in nz(x['testo']): a.append(w);ia.append(li)
    b=[];ib=[]
    for wi,(w,s,e) in enumerate(W):
        for t in nz(w): b.append(t);ib.append(wi)
    pos=[None]*len(a)
    for m in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks():
        for q in range(m.size): pos[m.a+q]=ib[m.b+q]
    taglio=[0.]
    for li in range(1,len(L)):
        i0=ia.index(li)
        pre=max([W[pos[j]][2] for j in range(i0) if pos[j] is not None and j>=i0-3] or [0])
        post=next((W[pos[j]][1] for j in range(i0,min(len(a),i0+4)) if pos[j] is not None),pre)
        c=(pre+post)/2
        cand=[(min(e,post+.6)-max(s,pre-.6),s,e) for s,e in sil if e>pre-.6 and s<post+.6]
        if cand: _,s,e=max(cand);c=(s+e)/2
        else: print('ATTENZIONE taglio senza pausa',L[li]['id'],pre,post)
        c=CFG.get('tagli',{}).get(L[li]['id'],c)   # taglio a mano se il riascolto dice che una parola e' finita nella riga sbagliata
        taglio.append(c)
    taglio.append(dur)
    for li,x in enumerate(L):
        s0,e0=taglio[li],taglio[li+1]
        # bordi: togli silenzio
        for s,e in sil:
            if s<=s0+.05<e or (li==0 and s<.05): s0=max(s0,e-.06)
            if s<e0-.02<=e+.06: e0=min(e0,s+.16)
        seg=x0[int(s0*R):int(e0*R)].copy()
        # pause interne troppo lunghe
        ST=x['sez'] in CFG.get('stretto',[]);_m,_q=(.17,.42) if ST else (.45,.95)
        tagli=[(s-s0+_m,e-s0-_m) for s,e in sil if s>s0+.1 and e<e0-.1 and e-s>_q]   # «stretto»: pause corte nelle sezioni indicate (apertura)
        par=[];pezzi=[];p=0;tolto=[]
        for s,e in tagli: pezzi.append(seg[int(p*R):int(s*R)]);p=e;tolto.append((e,e-s))
        pezzi.append(seg[int(p*R):]);seg=np.concatenate(pezzi)
        n=int(.012*R)
        if len(seg)<4*n:righe[x['id']]=None;print(x['id'],'MANCA');continue
        seg[:n]*=np.linspace(0,1,n);seg[-n*3:]*=np.linspace(1,0,n*3)
        idx=[j for j in range(len(a)) if ia[j]==li]
        if not any(pos[j] is not None for j in idx) or len(seg)<R*.2:righe[x['id']]=None;print(x['id'],'MANCA');continue
        for n_,j in enumerate(idx):
            if pos[j] is None:
                pr_=next((W[pos[q]][2] for q in reversed(idx[:n_]) if pos[q] is not None),s0+.05);po_=next((W[pos[q]][1] for q in idx[n_:] if pos[q] is not None),e0-.2)
                t=(pr_+max(pr_,po_)*0)-s0;t-=sum(d for q,d in tolto if t>=q-.3);par.append([a[j],round(max(0,t),2)])
            else:
                t=W[pos[j]][1]-s0;t-=sum(d for q,d in tolto if t>=q-.3);par.append([a[j],round(max(0,t),2)])
        righe[x['id']]=(seg,par)
        mancano=[a[j] for j in idx if pos[j] is None]
        (print('TROPPO LENTA, forse parole in piu\'',x['id']) if len(seg)/R>2 and len(x['testo'])/(len(seg)/R)<8.5 else None);print(x['id'],x['chi'],f'{len(seg)/R:.1f}s',f'{len(idx)/max(.1,len(seg)/R):.1f} par/s','non riconosciute:' if mancano else '',' '.join(mancano))
# silenzi speciali: (prima, dopo)
EXTRA=dict(json.load(open('pause.json'))) if os.path.exists('pause.json') else {}
t=0.;out=[];tr=[];pr=None
for x in S:
    g=.42
    if pr is None: g=.35
    else:
        if pr['sez']!=x['sez']: g=1.15
        elif x['chi']!=pr['chi']: g=.5
        elif x['chi']=='N': g=.5
    g+=EXTRA.get(x['id'],0);t+=g
    r=righe[x['id']]
    if r is None:
        d=len(x['testo'].split())/2.5+.4;ws=nz(x['testo']);r=(np.zeros(int(d*R),np.float32),[[w,round(i*d/len(ws),2)] for i,w in enumerate(ws)]);x['finta']=True
    x['t0']=round(t,3);x['t1']=round(t+len(r[0])/R,3);x['parole']=[[w,round(t+s,2)] for w,s in r[1]]
    out.append((t,r[0]));t+=len(r[0])/R;pr=x
FINE=t+CFG.get('coda',9)
v=np.zeros(int(FINE*R),np.float32)
for s,q in out: v[int(s*R):int(s*R)+len(q)]+=q
sf.write('voce.wav',v,R);json.dump(dict(fine=round(FINE,2),righe=S),open('tempi.json','w'),ensure_ascii=False,indent=0)
print('durata',int(FINE//60),round(FINE%60,1),'finte:',sum(1 for x in S if x.get('finta')))
