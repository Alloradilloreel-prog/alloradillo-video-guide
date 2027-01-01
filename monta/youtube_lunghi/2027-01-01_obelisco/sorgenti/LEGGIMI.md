# L'obelisco di San Pietro: cantiere del 1586 in miniatura 3D (01/01/2027)
Stesso metodo della domenica del 1973 (2026-12-31_domenica/sorgenti/LEGGIMI.md). In piu':
1. `roma.py`: mattoni di Roma nel Cinquecento, riusabili: obelisco (inclinabile, con o senza rivestimento), castello di travi, argano che gira con uomini e cavallo, folla, guardie svizzere, papa, cardinali, Fontana, marinaio, basilica senza cupola, rotonda, case, tre luci (giorno, alba, sera).
2. `s_*.py` scene ferme; `anim.py` animazioni (gira, sdraia, alza, rulli, nave, trionfo…). `s_toppa*.py` = scene aggiunte dopo il controllo.
3. `comp.py`: `tramonta` trasforma il cielo grigio di sera in tramonto; `FUSI` fonde i fotogrammi delle animazioni lente; `trema`, `sbuffi` (cannoni), `conta` (tabella di legno), `barra`.
4. `ctrl_a.py`: PRIMA della resa. Elenca le inquadrature agganciate a una parola che comincia uguale a un'altra («un» prendeva «una»): ha causato l'unico errore vero di montaggio.
5. `voci.json`: «stretto» accorcia le pause di una sezione, «vel» accelera un pezzo letto troppo piano, «righe» dice da quale pezzo arriva ogni riga.
