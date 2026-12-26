# Come si rifà o si riusa (video lungo 1, 26/12/2026)
Cartella di lavoro: copione.txt, prendi le voci dai rami voci-yt_lungo_vermeer_1..4 in v1..v4, poi in ordine:
1. mondo.py: allinea prima/dopo (omografia), crea i quattro «mondi» P (prima), D (dopo), W (pulito ma col muro), X (radiografia ricostruita).
2. tempi.py: taglia le voci riga per riga con i tempi di controllo.json, accorcia i silenzi, scrive tempi.json e voce.wav. Pause volute in pause.json.
3. scene.py: tutte le inquadrature, agganciate alle PAROLE del copione (a('C1.2'), a('B2.0','raggi')): se cambia la voce, le immagini si spostano da sole.
4. suono.py: musica a capitoli che si abbassa sotto la voce, effetti nostri, -14 LUFS.
5. guarda.py SECONDI… e provino.py DA A: fotogrammi di prova in pochi secondi. finale.sh: render e file finale sotto 95 MB (circa 27 minuti con 2 processori).
6. sinc.py: confronto fra tempi previsti e riascolto (workflow voci_gemini con solo_controllo=si su copioni in controllo/, che non consumano quota).
Percorsi assoluti /home/claude/… da adattare. Librerie: opencv, pycairo, pillow, scipy, soundfile, librosa, resemblyzer.
