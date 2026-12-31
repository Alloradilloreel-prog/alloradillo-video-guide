import json,subprocess,soundfile as sf,os,sys
J=json.load(open('tempi.json'))['righe'];v,r=sf.read('voce.wav');G=[('A1','A2','A3'),('B1','B2','B3'),('C1','C2','C3'),('D1','D2')]
D='/home/claude/alloradillo-video-guide/monta/youtube_lunghi/2026-12-31_domenica/controllo/';U=subprocess.run(['git','-C',D,'remote','get-url','origin'],capture_output=True,text=True).stdout.strip()
for i,g in enumerate(G,1):
    L=[x for x in J if x['sez'] in g];t0=max(0,L[0]['t0']-.3);t1=L[-1]['t1']+.3;n=f'domenicab_c{i}';d=f'ctl/{n}';os.makedirs(d,exist_ok=True)
    sf.write(d+'/tutto.flac',v[int(t0*r):int(t1*r)],r);json.dump(dict(t0=t0,pezzi=[dict(id='tutto',testo='\n'.join(x['testo'] for x in L))]),open(D+n+'.json','w'),ensure_ascii=False)
    subprocess.run(f'cd {d} && git init -q && git add -A && git -c user.name=claude -c user.email=noreply@anthropic.com commit -qm voci && git push -q -f {U} HEAD:refs/heads/voci-{n}',shell=True,check=True)
