# Corto «Le tre Befane» – come finirlo da un'altra chat
1. Resa: run GitHub 52848955199 (V e O completi) e poi 52854267386 (toppa). Escono sui rami `resa-befana-V`, `resa-befana-O`, `resa-befana-V-toppa`, `resa-befana-O-toppa`: `cat resa.mp4.part* > resa.mp4`, estrarre i fotogrammi e dare loro i nomi di `elenco.txt` (`%05d.jpg`). Prima la resa intera, poi la toppa sopra.
2. Cartella di lavoro completa (voci, suoni, disegni, copertina del libro): repo privato agenti-gemini, ramo `sorgenti-befana`: `cat befana.tar.part* | tar x`. Se manca Blender: `pip install bpy` con Python 3.13 (serve solo per rifare scene, non per montare).
3. Dalla cartella: `python3 monta.py V CARTELLA_V befana_V.mp4` e `python3 monta.py O CARTELLA_O befana_O.mp4` (79 secondi, circa 5 minuti l'uno). `PROVA="1.5 77"` salva solo quei fotogrammi in /tmp.
4. Controlli: `controllo_audio.py` e `controllo_prima_immagine.py` (repo reel-alloradillo), poi giudice separato sul film finito CON l'audio.
5. Testi, copertina e campo esca: `uscite.md`, `copertina_yt.jpg`.
6. Si mostra ad Andrea il 31/12. Nessuna uscita senza il suo sì; poi fra il 4 e il 5 gennaio, comunque entro il 6. Su TikTok niente finché TIKTOK_PROFILO.md dice FERMO, e senza la copertina del libro.

## 31/12 13:50 – montato (chat «punto regia 31/12»)
V e O montati e consegnati ad Andrea in chat (befana_V.mp4, befana_O.mp4, 79 s). Controllo audio OK, prima immagine OK. Giudice separato alla cieca: V 7,5, O 6 → O rifatto con titolo e sottotitoli (monta.py ora li mette anche in O). Resa: 23 fotogrammi mancanti per lato (pezzi annullati da GitHub), coperti dal fotogramma più vicino (fermi ≤0,35 s a 40,5 / 52,9 / 62,3 s V; 43,7 / 49,8 / 65,4 s O). Note del giudice non applicate: vuoti audio nella seconda metà (52-56, 63-66, 72-77 s), Befana in volo di stile diverso, cartello senza chiamata all'azione, −50% visibile nel conto brucia la battuta «Erano in saldo».
Andrea 31/12 13:48: «può andare», ma trova il livello basso; d'ora in poi il livello minimo della comunicazione di Tobia è quello del video lungo del 31/12 mattina. Si valuta un reel nuovo allo stesso livello il 1/1.

## 01/01/2027 07:10 – versione O corretta (Agente YouTube)
Il giudice separato ha trovato un difetto BLOCCANTE: nella resa, quando le Befane sono a figura intera (52,4-56,2 s) la bocca animata finisce sotto il naso e sembra un baffetto. In O è tolta con `toppa_bocche_O.py` (ricopia la bocca disegnata sul volto, cartella F -> F2, poi monta.py O F2). **La versione V va controllata e corretta allo stesso modo PRIMA di pubblicarla** su qualunque canale. Cartello finale: in grande il titolo del libro, non «I casi di Tobia».
