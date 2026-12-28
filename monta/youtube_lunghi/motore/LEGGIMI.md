# Motore comune dei video lunghi (dal 28/12/2026)
Cartella di lavoro: copione.txt (righe `#A1`, `N testo`, `U testo`), poi in ordine:
1. `prepara_mondo.py QUADRO.jpg`: il quadro intero su una parete scura, a tre risoluzioni (cache/). Un comando, qualsiasi quadro.
2. `voci.json`: {"chi":{"U":"id del pezzo"},"coda":17,"tagli":{"D1.6":54.2}}. «tagli» serve se il riascolto dice che una parola è finita nella riga sbagliata.
3. `tempi.py`: taglia le voci (rami in v1, v2…) e scrive tempi.json e voce.wav. Pause volute in pause.json.
4. scene.py del video (esempio: 2026-12-28_urlo/sorgenti): inquadrature agganciate alle parole; `sh`, `cam`, `scritta` (*parola* gialla), `nota` (cartellino), `parla()` (muove davvero la bocca dipinta con la voce).
5. suono.py del video, provino.py e guarda.py per i fotogrammi, tutto.sh per render e file finale: circa 27 minuti con 2 processori, da lanciare in sottofondo (ogni comando si ferma a 10 minuti).
6. sinc.py: riascolto gratis del video finito.
`disegni_urlo.py`: sagome e scene disegnate con la grana del quadro (furto, candela, bacheca dei sospettati, linea del tempo, giornale, cantina). Da riusare cambiando colori e pose, mai la stessa scena due volte di fila.
