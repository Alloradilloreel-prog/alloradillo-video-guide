import json,re
S={};k=None
for l in open('/home/claude/gio/copione.txt').read().splitlines():
    if l[0]=='#':k=l[1:];S[k]=[]
    else:S[k].append(l[2:].replace('«','').replace('»',''))
B="narratrice giovane, sveglia e curiosa; racconta una storia vera a un amico che non sa niente d'arte, tono da documentario che incuriosisce, voce naturale e vicina, passo vivo, sorriso leggero, senza fare teatro; pause brevi alle virgole e normali ai punti; una pausa netta di circa un secondo, in silenzio, a ogni a capo; "
D=dict(A1="attacco immediato e sicuro; la domanda «Perché proprio la Gioconda?» è sincera; complice sull'ultima riga",A2="chiara sui numeri, divertita su «ghigno»",B1="racconto di un colpo, leggero; sorpresa divertita sull'idraulico; «A piedi» secco",B2="incredula; le ore scandite; «noi non ce l'abbiamo» detto con naturalezza, un po' imbarazzato",B3="ritmo pieno, poi più piano e semplice su «Un muro»",C1="vivace, ironica su «un certo Pablo Picasso» e su «quello vero»",C2="onesta, ragiona insieme a chi ascolta",D1="brillante, numeri ben scanditi; «Proviamo» è un invito; «Avanti il prossimo» svelto",E1="diretta a chi ascolta, giocosa; spiega piano l'esperimento; «Era il B» semplice, senza enfasi",E2="calda, tranquilla; ultima frase semplice")
righe={f'{k}.{i}':t for k in S for i,t in enumerate(S[k])}
def r(k,a=0,b=99): return [x for x in righe if x.startswith(k+'.') and a<=int(x.split('.')[1])<=b]
PZ=[('n_A1',r('A1'),D['A1']),('n_A2',r('A2'),D['A2']),('n_B1',r('B1'),D['B1']),('n_B2',r('B2'),D['B2']),('n_B3',r('B3'),D['B3']),('n_C1a',r('C1',0,3),D['C1']),('n_C1b',r('C1',4)+r('C2'),"ironica su «quello vero», divertita su Napoleone; poi "+D['C2']),('n_D1a',r('D1',0,3),D['D1']),('n_D1b',r('D1',4)+r('E1',0,2),"brillante sui numeri; poi diretta a chi ascolta, spiega piano un esperimento"),('n_E1b',r('E1',3),D['E1']),('n_E2',r('E2'),D['E2'])]
G=[PZ[:3],PZ[3:6],PZ[6:9],PZ[9:]]
P=json.load(open('/home/claude/agenti-gemini/regole_comuni/pronunce.json'))['nomi']
def leggi(t):
    for n,v in sorted(P.items(),key=lambda x:-len(x[0])): t=t.replace(n,v['leggi'])
    return t
m={}
for i,g in enumerate(G,1):
    o=[dict(id=a,voce='Zephyr',stile=B+c,testo=leggi('\n'.join(righe[x] for x in b))) for a,b,c in g]
    for a,b,c in g: m.update({x:a for x in b})
    json.dump(dict(nota=f"Video lungo YouTube 02/01/2027 - Perché proprio la Gioconda, parte {i}",pezzi=o),open(f'yt_lungo_gioconda_{i}.json','w'),ensure_ascii=False,indent=1)
    print([(p['id'],len(p['testo'].split())) for p in o])
assert set(m)==set(righe)
json.dump(dict(chi={},coda=17,righe=m,fine={},tagli={},stretto=['A1']),open('/home/claude/gio/voci.json','w'),indent=1)
