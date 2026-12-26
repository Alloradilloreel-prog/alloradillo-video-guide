import json,re
S={};k=None
for l in open('/home/claude/lavoro/copione.txt').read().splitlines():
    if l.startswith('#'): k=l[1:];S[k]=[]
    elif l: S[k].append((l[0],l[2:]))
base="narratrice giovane, carica, ironica e divertita, ritmo vivace da racconto di una storia incredibile ma vera; pause brevi alle virgole e lunghe ai punti; una pausa netta di circa un secondo, in silenzio, a ogni a capo; "
coda=dict(A1="attacco deciso che incuriosisce, quasi in confidenza",A2="complice, come chi mostra un particolare a un amico",A3="divertita, con sorpresa trattenuta",B1="ironica, da avventura",B2="stupore che cresce",B3="sicura, poi insospettita alla fine",C1="da giallo, lenta sulla parola Sporco, poi colpo di scena",C2="tensione trattenuta, atmosfera di lavoro notturno",C3="luminosa, emozionata e poi sorniona",D1="sorniona, colpo di scena finale")
def N(p): return dict(id='n_'+p,voce='Zephyr',stile=base+coda[p],testo='\n'.join(t for w,t in S[p] if w=='N'))
def altri(w): return [t for p in S for x,t in S[p] if x==w]
c=dict(id='cupido',voce='Puck',stile="personaggio di un cartone per adulti: un Cupido spiritoso, offeso e un po' vanitoso, voce brillante; ogni riga è una battuta a sé, con una pausa di due secondi in silenzio a ogni a capo",testo='\n'.join(altri('C')))
g=dict(id='ragazza',voce='Leda',stile="una ragazza calma, asciutta, ironica senza alzare la voce; ogni riga è una battuta a sé, con una pausa di due secondi in silenzio a ogni a capo",testo='\n'.join(altri('R')))
D='/home/claude/alloradillo-video-guide/monta/voci_gemini/'
G={1:[N('A1'),N('A2'),N('A3'),N('B1')],2:[c,N('B2'),N('B3'),N('C1')],3:[N('C2'),N('C3'),N('D1'),g]}
for i,P in G.items():
    json.dump(dict(nota="Video lungo YouTube 26/12/2026 – il Cupido murato di Vermeer, parte %d"%i,pezzi=P),open(D+f'yt_lungo_vermeer_{i}.json','w'),ensure_ascii=False,indent=1)
