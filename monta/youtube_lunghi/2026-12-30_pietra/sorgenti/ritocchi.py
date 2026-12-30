"""parole che il primo riascolto aveva perso: tempi veri presi dal riascolto del video (sinc.py)"""
import json
d=json.load(open('tempi.json'));C={'B3.5':dict(sembra=0,la=.35,solita=.55,burocrazia=.85,invece=2.05,e=2.45,una=2.6,regola=2.75,molto=3.1,piu=3.4)}
for r in d['righe']:
    v=set()
    for p in r['parole']:
        if p[0] in C.get(r['id'],{}) and p[0] not in v: p[1]=round(r['t0']+C[r['id']][p[0]],2);v.add(p[0])
json.dump(d,open('tempi.json','w'),ensure_ascii=False,indent=0)
