# Tè o chai (passato all'Agente YouTube il 22/12/2026 00:15)
1. Voce: ritoccare e ripubblicare `monta/voci_gemini/yt1m_te.json` (push) → ramo `voci-yt1m_te`. La quota gratuita riparte verso le 9:00 di Roma: se dà 429, riprovare al giro dopo, senza insistere.
2. Tempi reali della voce in `te_k.py`; `te.py s` per i provini, `te.py r` per il video (usa `monta/motore_short`).
3. Verticale e orizzontale, giudice separato, coda.json nel primo spazio libero (non più obbligatorio il 22/12 18:30).
Fatti verificati: WALS (mappa tè/chai) e Dan Jurafsky.

FATTO il 24/12/2026 (uscita 25/12): tempi veri in te_k.py, voce accorciata (tolta l'ultima frase). Per rifarlo: base.py, personaggi.py, serie.py e labbra.png accanto a te.py, `ATLANTE=…/countries-50m.json` (pacchetto npm world-atlas@2).
ATTENZIONE alla mappa: la Russia passa l'antimeridiano; senza la correzione in te.py spariva dalla cartina (trovato dal giudice).
