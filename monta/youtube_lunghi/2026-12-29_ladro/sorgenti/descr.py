import json,sys
sys.path.insert(0,'/home/claude/lavoro')
D='''🎁 Gratis: 30 pagine di giochi da stampare → https://www.alloradillo.com/kit-delle-feste/?da=youtube

15 enigmi da risolvere in un museo pieno di ladri: guardate, ragionate e trovate il colpevole prima che scada il tempo. E tenete gli occhi aperti: il capo della banda è nascosto nel video e compare tre volte. È lui la soluzione del caso 15.

👇 Quanti ne avete presi, su 15? Scrivete il punteggio nei commenti (senza svelare le soluzioni!)

▶ Un furto vero, L'Urlo di Munch: https://youtu.be/1ubew1AXU-M

I CASI
0:00 Caso 1: Chi mente?
%s

CURIOSITÀ VERE E FONTI
L'orologio della regina di Napoli: Breguet https://www.breguet.com/en/timeline/1801-1823/milestones/first-wristwatch-7579 e Swatch Group https://www.swatchgroup.com/en/services/archive/2012/breguet-bicentennial-first-wristwatch (ordinato nel 1810, finito nel 1812; per la casa Breguet è il primo orologio da polso conosciuto)
Gli occhiali: Ransom Center, Università del Texas https://sites.utexas.edu/ransomcentermagazine/2012/04/17/medieval-spectacles/ e History of Information https://historyofinformation.com/detail.php?entryid=2592
La Gioconda su tavola di pioppo: Smarthistory https://smarthistory.org/heni-mona-lisa
I colori dell'arcobaleno: National Geographic https://education.nationalgeographic.org/resource/rainbow/ (in quello doppio, il secondo arco ha i colori al contrario)
Il 30 febbraio 1712 in Svezia: timeanddate https://www.timeanddate.com/date/february-30.html e Snopes https://www.snopes.com/fact-check/feb-30-real-date/
L'Urlo rubato in 50 secondi, 1994: History https://www.history.com/this-day-in-history/the-scream-recovered

🕵️ Se vi piacciono i gialli da risolvere, giocate gratis: https://www.alloradillo.com/gioco-tobia/?da=youtube
🎨 Altre storie: https://www.alloradillo.com/?da=youtube

Personaggi, storie e disegni sono nostri; alcuni enigmi riprendono rompicapi classici. L'orologio della regina è un disegno di fantasia. Immagine finale: Edvard Munch, L'Urlo, 1893, pubblico dominio. Animazione e voci realizzate con l'aiuto dell'intelligenza artificiale. Musica: Raccolta audio di YouTube. La redazione di Alloradillo
#enigmi #indovinelli #detective #rompicapo'''
N={2:'In biglietteria',3:'Tre ritratti',4:"L'impronta",5:'Le statue',6:'La finestra rotta',7:'Memoria',8:'Due ore al buio',9:'Il quadro di legno',10:'Una sola verità',11:'La statuetta',12:"L'arcobaleno",13:'I biglietti',14:'La lettera nel libro',15:'Il capo della banda'}
import scene as S
L=[]
for n in range(2,16):
    t=int(S.seg(n)[0]+.4);L.append(f'{t//60}:{t%60:02d} Caso {n}: {N[n]}')
t=int(S._i['fin']+.4);L.append(f'{t//60}:{t%60:02d} Quanti punti?');D=D%'\n'.join(L)
open('/home/claude/lavoro/descrizione.txt','w').write(D);print(len(D))
