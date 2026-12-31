# Una domenica del 1973: diorama in miniatura 3D (31/12/2026)
1. `d3.py` (mattoni: omini torniti, materiali, luci), `cose.py` (oggetti senza marchio), `s_*.py` (scene ferme), `anim.py` (animazioni a 12 al secondo). Li disegna GitHub gratis: basta cambiare `gira.txt` (workflow `diorama.yml`), le immagini arrivano sul ramo `resa-NOMECARTELLA`; se la prima riga e' `toppa` vanno su `-toppa`. Prova veloce qui: `pip install bpy==5.2.6`, poi `PC=25 SP=8 USCITA=… python3 s_xxx.py` (pochi secondi a scena).
2. `comp.py`: camera con profondita' (parallasse dai file .npy), televisore vivo in bianco e nero (`tv_foto`, `tg`, `sipario`, `cartello`), fumo (`filo`, `nebbia`), orologio con lancette, bocche, foglio di calendario con il numero, targhette. RIUSABILE per altri video.
3. `scene.py`: 195 inquadrature agganciate alle parole; `suono.py`: musica a capitoli, effetti per tipo di inquadratura.
4. `foglio.py`: tutto il video in fogli in 11 secondi. Da guardare SEMPRE prima della resa. Resa finale: circa 20 minuti con 2 processori.
5. `riascolto.py` + workflow voci_gemini con solo_controllo=si + `sinc3.py`: sincronia parola per parola, gratis.
