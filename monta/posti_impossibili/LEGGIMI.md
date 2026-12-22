# Serie «Posti impossibili» (22/12/2026)
`serie.py` = pezzi comuni (bandiere, persone, confine a trattini, sottotitoli con i tempi veri della voce). Un file per episodio: fagiani, contadino, faro.
Uso: `python3 faro.py s [secondi…]` provini; `python3 faro.py r` video finale + versione senza musica (`_sm`). Percorsi: variabili VOCI e BRANI. Voci: rami `voci-posti_NOME` (narr.flac); `muto.flac` = 4 secondi di silenzio.
Voce: una sola richiesta Gemini per episodio. Leggere SEMPRE `controllo.json` nel ramo: dice se Gemini ha saltato una frase (successo nel contadino).
