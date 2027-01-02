# Grafica a ritmo: il motore in HTML (02/01/2027, nato con la Gioconda)
Pagina web animata, disegnata fotogramma per fotogramma: parole enormi, numeri che salgono, ritagli di foto d'epoca, quadri che si muovono piano. Gratis, tutto in locale. Un video di 8 minuti e mezzo: circa 18 minuti di disegno (2 processori) e 7 di file finale. Prova di 48 fotogrammi in 9 secondi.
1. `copione.txt`, poi `fai_voci.py` (pezzi da 80-150 parole; i nomi stranieri si sostituiscono da soli da regole_comuni/pronunce.json) e le voci in v1, v2…
2. `tempi.py` + `pause.json` + `voci.json` + `nomi.json` (come il riascolto storpia i nomi). Poi `(echo -n "const TEMPI="; cat tempi.json) > web/tempi.js`.
3. `prepara.py`: immagini, ritagli delle figure (rembg, gratis), grana.
4. `scene.js`: una riga per scena. `sc(da, a, fondo, funzione, entrata)`; `a('B1.2','vetro')` = istante in cui la voce dice quella parola; `txt('UN *MURO*',x,y,corpo)` evidenzia la parola fra asterischi; `quadro`, `kb` (foto che si muove), `nota` (didascalia), `conta` (numero che sale), `barcol`, `bolla`, `cerchio`, `freccia`, `folla`, `porta`, `tazza`, `maglia`, `gior` (giornale).
5. PRIMA DI RENDERE, SEMPRE: `python3 rendi.py margini` (elenca le scritte che escono o sono a filo) e `bash foglio.sh DA A` (due fotogrammi per scena: si guardano tutti).
6. `suono.py` prende da solo gli effetti dall'elenco scritto dalla pagina (`su('tic', t)`). `via.sh` disegna in due metà, `tutto.sh` fa il file sotto 95 MB. `cop.py` + `cop.html` = copertine.
Errori già fatti: le parole con l'accento si normalizzano, quindi «è» conta come «e» (a('D1.1','e') prende la prima delle due); i testi si dividono in <span>, mai spazi nudi fra gli span (GSAP li sposta); le scene vuote nei primi secondi si riempiono con un'immagine scurita o una sagoma nera che poi si accende.
Immagini d'epoca: `alloradillo-motori` › «Immagini di pubblico dominio», con «File:Nome.jpg» o «pagina:en:Titolo:parole,separate,da,virgole».
Cartella di lavoro /home/claude/gio: cambiare i percorsi nei .py.
