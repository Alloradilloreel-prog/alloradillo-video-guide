# Motore Short (animazioni mute e parlate) – 21/12/2026
Preparazione: `pip install --break-system-packages cairocffi`; font Inter e Fraunces, ffmpeg, numpy, opencv.
Musica: SOLO `reel-alloradillo/brani_yt/` (Raccolta audio YouTube). Percorso con la variabile `BRANI=/percorso/brani_yt`.
- `base.py`: disegno, testi, sottotitoli, effetti sonori, voce (classe Voce), mix a -14 LUFS, render, provini.
- `personaggi.py`: l'omino (testa, corpo), rospo, diavolo, farfalla, nuvola.
- `com.py`: sfondo, titolo, `fai(nome, draw, durata, effetti, brano, inizio_brano, istanti)`.
- `esempi/`: i video del 21-22/12. Uso: `PYTHONPATH=.. python3 trova.py s` (provini) e `... r` (video finale NOME_v.mp4).
Per i video parlati (specchio, baarle, te) servono i file voce del ramo `voci-NOME` di questo repo: i percorsi in testa ai file sono da adattare.
Zone libere: niente testo sotto y 1540 né oltre x 950 (bolle e titoli lunghi); logo piccolo in alto a sinistra.
- `allinea.py` (28/12/2026): classe `Parlato`, taglia le voci SOLO nei silenzi veri e aggancia i sottotitoli al ritmo della voce. Usare questa per i nuovi video parlati, non più i tempi scritti a mano dal riascolto (sbagliano fino a 3 secondi vicino alle pause). Esempi: youtube_agente/2026-12-28/sorgenti.
- Personaggi dei video lunghi negli Short (30/12/2026): `youtube_agente/2027-01-02/sorgenti/comune02.py` mette insieme comune31.py (verticale) e omini.py, pezzi.py del lungo «La pietra»: `P_(c,x,y,s,personaggio,t,...)`, `Z.pietra`, `largo()` per usare gli sfondi larghi in verticale, `VAR=0|1|2` per provare tre primi fotogrammi. Un Short da 30-40 secondi si disegna in circa un minuto.
- Personaggi e oggetti del 31/12/2026: `youtube_agente/2027-01-03/sorgenti/comune04.py` (cavalletto e dipinto nostro, guardie, cassa chiusa e tagliata, aereo, gola, maiale, gallina, balena, torre, nastro del fischio e suono di fischio fatto da noi, titoli già dentro la zona libera).
- Personaggi e oggetti dell'1/1/2027: `youtube_agente/2027-01-04/sorgenti/comune05.py` (Norton in divisa con piume, banconota, Campidoglio, ponte sospeso, chiesa di Kiruna sul carrello con spaccato dell'organo, telecomando, elefanti, casette con le ruote, re, pugno). ('muto', .55) nel copione allunga una battuta troppo breve.
- Personaggi e oggetti del 2/1/2027: `youtube_agente/2027-01-05/sorgenti/comune06.py` (postino e sacco, carriola, palazzo di Cheval, tomba, gallina marrone; vigile col casco bianco, pedana, pacchi e mucchi, panettone, televisore, scooter, materasso, lavatrice, auto anni Cinquanta, furgone, semaforo, incrocio). `baarle_en.py` in 2027-01-02/sorgenti_en riusa le scene dell'originale. Prima che arrivi la voce si prova tutto con una voce finta (tempi dal testo): `youtube_agente/strumenti/voce_finta.py copione.json cartella`.
