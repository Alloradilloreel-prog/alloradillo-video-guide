import json
S={};k=None
for l in open('copione.txt').read().splitlines():
    if l[0]=='#':k=l[1:];S[k]=[]
    else:S[k].append((l[0],l[2:].replace('«','').replace('»','')))
B="narratrice giovane, calda e curiosa; racconta un'impresa vera a chi non ne sa niente, tono da documentario che incuriosisce, voce naturale e vicina, passo vivo, sorriso leggero, senza fare teatro; pause brevi alle virgole e normali ai punti; una pausa netta di circa un secondo, in silenzio, a ogni a capo; "
D=dict(A1="attacco deciso sulla prima frase, senza introdurre; abbassa appena la voce su «nessuno può dire una parola»; l'ultima domanda è sincera",A2="passo normale, piccola ironia su «quello che l'ha vinta»",A3="divertita sul giocattolo, diretta a chi ascolta sull'ultima frase",B1="chiara e pratica, come chi risolve un problema insieme a un amico; domande vere",B2="concreta, sorpresa divertita su «Sì, in chiesa»",B3="ritmo netto sulla tromba e sulla campana, divertita su «Nemmeno sputare»",C1="attesa vera, sobria; frasi corte ben staccate; sorpresa sui sessanta centimetri",C2="attenta nella discesa, poi complice sulla voce delle ceneri",C3="leggera e divertita sulle lenticchie, seria sull'ultima frase",D1="energia che cresce piano; i numeri delle tirate scanditi",D2="un solo momento forte: «l'obelisco è in piedi»; il resto naturale",E1="complice, da chi scopre una cosa; onesta sul dubbio",E2="calda, più lenta di poco, senza enfasi")
G=[['n_A1','n_A2+A3','n_B1'],['n_B2+B3','n_C1','u_voci'],['n_C2+C3','n_D1','g_voci'],['n_D2+E2','n_E1']]
U={'u_voci':('Charon',"un architetto italiano del Cinquecento, uomo maturo, voce bassa e asciutta, naturale, senza caricatura; ogni riga è una battuta separata, di due persone diverse: due secondi di silenzio fra una riga e l'altra; la prima è una domanda secca e preoccupata, la seconda un ricordo ancora pieno di stupore",[t for k in S for c,t in S[k] if c in'MF']),
'g_voci':('Fenrir',"un uomo che grida all'aperto davanti a una folla; ogni riga è separata: due secondi di silenzio fra una riga e l'altra; la prima riga è un banditore che legge un ordine ad alta voce, solenne e scandito; la seconda è un marinaio che urla all'improvviso, forte e allarmato",[t for k in S for c,t in S[k] if c in'BS'])}
for i,g in enumerate(G,1):
    P=[]
    for id in g:
        if id in U: v,s,t=U[id];P.append(dict(id=id,voce=v,stile=s,testo='\n'.join(t)))
        else: K=id[2:].split('+');P.append(dict(id='n_'+''.join(K),voce='Zephyr',stile=B+'; poi '.join(D[k] for k in K),testo='\n'.join(t for k in K for c,t in S[k] if c=='N')))
    json.dump(dict(nota=f"Video lungo YouTube 01/01/2027 - L'obelisco di San Pietro, parte {i}",pronunce={},pezzi=P),open(f'/home/claude/r/avg/monta/voci_gemini/yt_lungo_obelisco_{i}.json','w'),ensure_ascii=False,indent=1)
    print([ (p['id'],len(p['testo'].split())) for p in P])
