# Motore comune dei video lunghi (dal 28/12/2026)
Cartella di lavoro: copione.txt (righe `#A1`, `N testo`, `U testo`), poi in ordine:
1. `prepara_mondo.py QUADRO.jpg`: il quadro intero su una parete scura, a tre risoluzioni (cache/). Un comando, qualsiasi quadro.
2. `voci.json`: {"chi":{"U":"id del pezzo"},"coda":17,"tagli":{"D1.6":54.2}}. «tagli» serve se il riascolto dice che una parola è finita nella riga sbagliata.
3. `tempi.py`: taglia le voci (rami in v1, v2…) e scrive tempi.json e voce.wav. Pause volute in pause.json.
4. scene.py del video (esempio: 2026-12-28_urlo/sorgenti): inquadrature agganciate alle parole; `sh`, `cam`, `scritta` (*parola* gialla), `nota` (cartellino), `parla()` (muove davvero la bocca dipinta con la voce).
5. suono.py del video, provino.py e guarda.py per i fotogrammi, tutto.sh per render e file finale: circa 27 minuti con 2 processori, da lanciare in sottofondo (ogni comando si ferma a 10 minuti).
6. sinc.py: riascolto gratis del video finito.
`disegni_urlo.py`: sagome e scene disegnate con la grana del quadro (furto, candela, bacheca dei sospettati, linea del tempo, giornale, cantina). Da riusare cambiando colori e pose, mai la stessa scena due volte di fila.

## Enigmi con personaggi disegnati (dal 29/12/2026, esempio: 2026-12-29_ladro/sorgenti)
- `omini.py`: personaggi a cartone (`pers`): pelle, 12 pettinature, 11 cappelli, 8 abiti, barbe, occhiali, espressioni, bocca che si muove, mani alzate o dietro la schiena. Un personaggio nuovo = una riga di parametri.
- `banco_enigmi.py`: stanze, cornici, targhe con il numero, conto alla rovescia, fumetti, domanda in alto, cerchio rosso, camera con stacchi e zoom.
- Si aggancia tutto alle parole con `a('C1.5','sua')`: cambiata la voce, le immagini si spostano da sole. Le pause per pensare stanno in pause.json.
- `tempi.py` ora ha «fine» in voci.json (taglia la coda di un pezzo che contiene righe rifatte altrove) e avvisa «TROPPO LENTA» quando una battuta dura troppo: di solito sotto ci sono parole in più.
- Tempo: circa 13 minuti di disegno e 8 di file finale per 10 minuti di video. Lanciare `setsid nohup bash via.sh &`: con un comando normale si ferma a 10 minuti.

## Storie vere a cartoni (dal 30/12/2026, esempio: 2026-12-30_pietra/sorgenti)
- `pezzi_storie.py` (usa banco_enigmi.py come `banco.py`, omini.py e base.py): la pietra che parla, bosco a strati in quattro stagioni o ore (0 primavera, 1 inverno, 2 notte, 3 autunno), campo con il confine che si sposta, carte vere d'Europa (europa.json, da Natural Earth con fai_mappa.py), trattore, bue, municipi con la faccia, giornali inventati, timbri, bandiere.
- Ogni inquadratura e' una funzione con `@sc(istante)`; l'ordine lo fanno i tempi. `foglio.py uscita.jpg DA A 2` = due fotogrammi per ogni inquadratura, tutto il video in 3 minuti.
- `suono.py` trova da solo gli istanti di scritte e timbri (elenco REG) e ci mette il suono: non si elencano piu' a mano.
- `tempi.py` riconosce i numeri e le lettere scritti dal riascolto (1819, F, N). `ritocchi.py` corregge le parole che il primo riascolto ha perso, con i tempi del secondo.
- Tempo di calcolo per 10 minuti di video con 2 processori: disegno 9-13 minuti, file finale 10-12.
