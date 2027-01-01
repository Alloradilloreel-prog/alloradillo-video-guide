import json
R={r['id']:r for r in json.load(open('tempi.json'))['righe']}
C=[('A2.0','Mai caduto'),('A3.0','Il giocattolo di Fontana'),('B1.0','Quanto pesa?'),('B2.0','Il castello di legno'),('B3.0','Perché nessuno poteva parlare'),('C1.0','30 aprile: il primo colpo'),('C2.0','Sdraiarlo'),('C2.2','Le ceneri di Cesare'),('C3.0','Una nave piena di lenticchie'),('D1.0','La strada alzata'),('D1.2','10 settembre: in piedi'),('E1.0','Il marinaio c’era davvero?'),('E2.0','Il nome che nessuno legge')]
f=lambda t:f'{int(t//60)}:{int(t%60):02d}'
cap='0:00 Trecentotrenta tonnellate\n'+'\n'.join(f"{f(R[k]['t0']-.3)} {t}" for k,t in C)
D=f'''🎁 Gratis: 30 pagine di giochi da stampare → https://www.alloradillo.com/kit-delle-feste/?da=youtube

Roma, 1586. Trecentotrenta tonnellate di pietra appese a delle corde, centinaia di uomini intorno, e un ordine: nessuno parli, nessuno sputi. Come hanno spostato l'obelisco di piazza San Pietro con legno, corde e cavalli? Che cosa si è rotto al primo colpo? E il marinaio che gridò «acqua alle corde» c'era davvero?

👇 Se foste stati in quella piazza, voi avreste gridato?

▶ Chi ha scritto sull'Urlo di Munch?: https://youtu.be/1ubew1AXU-M
🔔 Storie vere che sembrano inventate, ogni giorno: https://www.youtube.com/@alloradilloarte?sub_confirmation=1

I CAPITOLI
{cap}

LE FONTI
Il libro di Domenico Fontana, «Della trasportatione dell'obelisco vaticano», Roma 1590, letto attraverso gli studi che lo citano: Studi su Domenico Fontana, Mendrisio 2011 https://www.share.usi.ch/arc/fontana.pdf · Drawing Matter https://drawingmatter.org/the-anatomy-of-the-architectural-book-magical-moves/ · tesi della McGill University https://escholarship.mcgill.ca/downloads/wh246v78s
Uomini, cavalli, argani: British Museum https://www.britishmuseum.org/collection/object/P_1947-0319-26-81 · Vaticano https://www.vatican.va/content/vatican/it/ra/obelisco.html
Le tirate e il cerchio spezzato: Aramco World, 1979 https://archive.aramcoworld.com/issue/197902/a.forest.of.obelisks.htm
Il marinaio: la traccia più antica trovata finora è del 1744, quando l'erudito Francesco Ficoroni racconta un affresco del Vaticano in cui due guardie svizzere trattengono un uomo con le calze verdi: La civiltà egizia https://laciviltaegizia.org/2021/10/22/acqua-alle-corde/
La palla di bronzo: Turismo Roma https://turismoroma.it/it/luoghi/obelisco-vaticano
La nave e le lenticchie, da Plinio: https://www.ostia-antica.org/portus/lighthouse-claudius.htm
I numeri cambiano un po' da una fonte all'altra: gli argani, per esempio, sono 40 o 44.

Scene in miniatura e testi sono nostri: facce, abiti, distanze e grandezze sono di fantasia, il testo sulla base è abbreviato e l'affresco è ricostruito. Immagini e voci realizzate con l'aiuto dell'intelligenza artificiale. Musica: Raccolta audio di YouTube. La redazione di Alloradillo
#roma #storia #obelisco #sanpietro'''
open('descrizione.txt','w').write(D); print(len(D)); print(cap)
