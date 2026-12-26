# Video lungo 1: il Cupido murato di Vermeer (Andrea 26/12/2026 02:02: «fallo e pubblicalo»)
SOSTITUISCE il Veronese: sta alle Gallerie dell'Accademia e per un uso che porta guadagni serve l'autorizzazione del Ministero (Codice beni culturali 107-108; LEZIONI_COMUNI 14/12 19:25). Vermeer sta a Dresda, opera di pubblico dominio.

**PRODOTTO il 26/12/2026 alle 04:48** (8:41, giudici separati 8 → 8,5 → 8,5). Correzioni ai fatti: «250 anni» non regge (ridipintura del tardo Settecento secondo Koja): nel video si dice «più di duecento anni». Fonti e citazioni in fatti.md; come rifarlo in sorgenti/LEGGIMI.md.

## Immagini (qui accanto, già scaricate; NON serve internet)
- `prima.jpg` 1920x2511: il quadro com'era fino al 2017, con la parete vuota.
- `dopo.jpg` 1920x2478: com'è dal 2021, col Cupido. Le due vanno ALLINEATE (omografia su finestra, ragazza, tenda; escludere la parete) prima di ogni dissolvenza.
- Ritagli non sotto circa 900 px di larghezza, altrimenti sgrana. Il Cupido si inquadra dal petto in su o per intero dentro la parete: mai primi piani del corpo nudo, mai in copertina oltre viso, braccio e arco.

## Fatti (da riverificare alla fonte, 2 fonti ciascuno)
- Dipinto attorno al 1657-59, 83 x 64,5 cm. Vermeer muore nel 1675.
- 1742: entra nella raccolta di Dresda creduto un Rembrandt; poi attribuito a Pieter de Hooch; riconosciuto Vermeer nell'Ottocento (le fonti discordano fra 1860 e 1880: dire «nell'Ottocento»).
- 1979: una radiografia mostra un Cupido coperto sulla parete. Si pensa per decenni che l'abbia coperto Vermeer stesso.
- 2017: comincia il restauro (Christoph Schölzel). Le analisi trovano vernice e uno strato di sporco FRA il Cupido e la pittura che lo copre: quindi era rimasto a vista per anni. L'ha coperto un'altra mano, almeno alcuni decenni dopo, molto dopo la morte del pittore. CHI e PERCHÉ: non si sa. Dirlo chiaramente.
- Tolto il muro col bisturi al microscopio. Settembre 2021: mostra «Johannes Vermeer. On Reflection».
- Il Cupido calpesta delle maschere (significato: verificarlo sul sito del museo).
- Guerra: opere di Dresda in Unione Sovietica, restituite nel 1955 (facoltativo, solo con 2 fonti).
Fonti: https://www.skd.museum (comunicato 24/08/2021), https://gemaeldegalerie.skd.museum/en/research/vermeer/, https://vermeer.skd.museum/en/narration/, https://www.theartnewspaper.com/2021/08/24/first-full-image-of-new-vermeer-with-uncovered-cupid-released-by-dresden-museum

## Forma (dallo studio STUDIO_VIDEO_LUNGHI_26_12.md, repo agenti-gemini)
- Orizzontale 1920x1080, 25 fps, circa 9 minuti (mai sotto 8:15, mai sopra 10:30), circa 1.200-1.300 parole (Andrea 26/12 02:23: 6 minuti sono pochi per le 3.000 ore). La lunghezza viene da PIÙ STORIA, mai da frasi stirate: il viaggio del quadro e le attribuzioni sbagliate, la radiografia, gli altri quadri di Vermeer dove torna lo stesso Cupido, le maschere, il riflesso nel vetro, la tenda dipinta, il lavoro al microscopio. Una sorpresa almeno ogni 90 secondi.
- PRIMI 30 SECONDI, senza saluti e senza sigla: si apre SULLA PARETE VUOTA in primo piano. Prima frase che spiazza, del tipo: «Guardate questo muro. Non c'è niente. … È quello che abbiamo pensato tutti, per più di 250 anni.» Poi il Cupido, voce da dietro il muro: «Scusate? Io sono qui.» Poi quadro intero, chi, quando, e la promessa: chi ce l'ha messo dietro il muro, e perché cambia la lettera che lei ha in mano.
- NOSTRA DIFFERENZA: i personaggi parlano. Il Cupido è spiritoso e offeso (è rimasto murato, ha sentito tre secoli di esperti sbagliare); la ragazza dice poche battute asciutte («Io lo sapevo.»). Le battute sono chiaramente gioco; i FATTI li dice solo la narratrice.
- Atti: 1) il muro vuoto e la ragazza; 2) tutti sbagliano: Rembrandt, de Hooch; 3) 1979, la radiografia, e la spiegazione comoda; 4) 2017: lo sporco che non doveva esserci (seconda sorpresa, a metà); 5) il bisturi, la rivelazione lunga e silenziosa; 6) cosa cambia: la lettera, le maschere, chi l'ha murato (non si sa); 7) finale che torna alla prima frase e la rovescia, con invito a guardare i muri vuoti e una domanda per i commenti.
- Una cosa nuova da vedere ogni 5-8 secondi: movimenti lenti sul dettaglio, cerchi e frecce sobri, raschiatura animata del muro, linea del tempo semplice, riflesso del viso nel vetro. Mai immagini generate che fingono di essere il quadro. Poche scritte grandi (pubblico sopra i 55 anni, spesso in TV).
- COPERTINA 1280x720: quadro vero, parete vuota, freccia o cerchio sul muro, al massimo 2 parole grandi. Farne 3, sceglie un giudice alla cieca guardandole piccole (320 px). Il Cupido può affiorare appena.
- TITOLO: famiglia «nessuno se n'è accorto» / «sembra vuoto»; vero, corto, niente maiuscole urlate. Esempio: «Per 250 anni abbiamo guardato questo muro. C'era qualcuno dietro».

## Voci (Gemini gratuito, quota circa 11 pezzi al giorno, riparte verso le 9:00)
- Narratrice Zephyr con la ricetta di VOCE_PARLATA.md. Cupido: Puck. Ragazza: Leda.
- Narratrice: circa 9-10 pezzi da 120-140 parole l'uno, in 3 copioni separati (yt_lungo_vermeer_1, _2, _3 in monta/voci_gemini/, 3-4 pezzi ciascuno), perché il controllo automatico si ferma dopo 4 minuti. Cupido 1-2 pezzi, ragazza 1 pezzo, con pause lunghe fra le battute, da tagliare.
- DUE QUOTE: stanotte si usa quella rimasta (scade alle 9:00), dopo le 9:05 quella nuova. Partire dal copione 1 con l'apertura.
- Leggere controllo.json: se manca una frase, rifare solo quel pezzo diviso in due. Ascoltare che la narratrice sembri la stessa: se il modello cambia, il cambio cade a inizio capitolo, e volume e timbro si pareggiano.
- Mai altre voci, mai la chiave a pagamento, mai pezzi senza voce al posto di quelli mancanti.
- Musica solo da reel-alloradillo/brani_yt, bassa sotto la voce. -14 LUFS.

## Uscita
ESCE ENTRO OGGI 26/12 (Andrea 02:23). Posto preferito 15:30; se non è pronto 20:30; ultimo 21:30. Sempre almeno 2 ore da ogni altra uscita in coda.json. Voto minimo del controllo: 7,5.
Descrizione: prima riga che incuriosisce, capitoli con i tempi, fonti, una sola riga sul libro di Tobia con link Payhip https://payhip.com/b/x7TEp, link al sito ?da=youtube, nota IA, 3-5 hashtag. Playlist «quadri».
