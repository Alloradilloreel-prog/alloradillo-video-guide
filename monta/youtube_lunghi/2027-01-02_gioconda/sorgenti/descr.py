import json
t={r['id']:r for r in json.load(open('/home/claude/gio/tempi.json'))['righe']}
C=[('A1.0','Valeva sette volte tanto'),('A2.0','Novantamila franchi'),('B1.0','Un lunedì al Louvre'),('B2.0','Nessuno se ne accorge'),('B3.0','In fila per un muro vuoto'),('C1.0','Picasso, Apollinaire e una cassa'),('C2.0','Basta un ladro?'),('D1.0','In America, con le guardie'),('E1.0','La prova: A o B?'),('E2.0','Perché proprio lei')]
cap='\n'.join(f"{int(s//60)}:{int(s%60):02d} {n}" for s,n in ((0 if k=='A1.0' else t[k]['t0']-.3,n) for k,n in C))
D=f"""🎁 Gratis: 30 pagine di giochi da stampare → https://www.alloradillo.com/kit-delle-feste/?da=youtube

Nel 1849 questo quadro di Raffaello valeva quasi sette volte la Gioconda. Poi, un lunedì mattina del 1911, un imbianchino italiano l'ha staccata dal muro, e la gente si è messa in fila per guardare quattro ganci. È lui che l'ha resa il quadro più famoso del mondo? In parte. Il resto è una storia di giornali, navi, presidenti e tazze. E c'è anche una prova che riguarda voi.

👇 A o B? Scrivete quale avete scelto, e se ve n'eravate accorti.

▶ Nel muro di questo quadro c'era qualcuno: https://youtu.be/ybBGQRu79Oo
🔔 Storie vere che sembrano inventate, ogni giorno: https://www.youtube.com/@alloradilloarte?sub_confirmation=1

I CAPITOLI
{cap}

LE FONTI
Le stime del 1849, le copie, il sondaggio, il giro in America: Donald Sassoon su Prospect https://prospectmagazine.co.uk/magazine/themonalisa e su Times Higher Education https://timeshighereducation.com/node/33084 · The New Republic https://newrepublic.com/article/122588/mystic-smile
Il furto del 1911: Smithsonian Magazine https://www.smithsonianmag.com/arts-culture/the-theft-that-made-the-mona-lisa-a-masterpiece-16406234/ · Slate / Financial Times https://www.slate.com/id/2301041/ · History https://www.history.com/articles/the-heist-that-made-the-mona-lisa-famous · CrimeReads https://crimereads.com/the-mona-lisa-wasnt-really-that-famous-until-it-was-stolen-in-1911/ · RSI https://www.rsi.ch/cultura/storia/Il-furto-del-secolo-l%E2%80%99imbianchino-che-trafug%C3%B2-La-Gioconda--3047792.html
Kafka al Louvre: Spektrum https://www.spektrum.de/kolumne/hemmer-und-messner-erzaehlen-kleine-geschichte-vom-raub-der-mona-lisa/2211852
Il viaggio del 1962-63: Guinness World Records https://www.guinnessworldrecords.com/world-records/highest-insurance-valuation-for-a-painting.html · Pinkerton https://pinkerton.com/our-insights/blog/mona-lisa-and-the-pinkertons-1962-63
Le prove sui quadri visti e rivisti: James Cutting, 2003 https://link.springer.com/article/10.3758/BF03196493 · Meskin, Phelan, Moore e Kieran, 2013 https://blog.oup.com/2013/07/what-makes-art-bad-exposure-effect/
Visitatori di oggi: The Local / AFP, 2024 https://www.thelocal.fr/20240427/mona-lisa-could-get-a-room-of-her-own-in-paris-louvre-gallery
Le fonti non sono d'accordo su tutto: se Peruggia fosse solo, se avesse passato la notte nel museo, e se fossero passate 26 o 28 ore prima che qualcuno desse l'allarme.

LE IMMAGINI
Leonardo, la Gioconda, e Raffaello, Sacra Famiglia, 1518, Museo del Louvre · Murillo, Immacolata, Museo del Prado · Louis Béroud, «Mona Lisa au Louvre», 1911 · Alexandre Brun, il Salon Carré · David, Napoleone nel suo studio, National Gallery of Art, Washington · Van Gogh, Girasoli, National Gallery, Londra · Camille Pissarro, paesaggi · Gautier fotografato da Nadar, Picasso fotografato da Ricard Canals nel 1904, Kafka fotografato a Praga nel 1910 circa · fotografie e giornali del 1909-1914 (Excelsior, Le Petit Parisien) · Washington, 8 gennaio 1963 · il transatlantico France, 1974 · la folla al Louvre, 2026, foto di Julian Lupyan (CC0). Pubblico dominio o CC0, da Wikimedia Commons. Le prime pagine con «Sparita!» e il libro verde sono disegnati da noi.

Testi e animazioni nostri. Voce realizzata con l'aiuto dell'intelligenza artificiale. Musica: Raccolta audio di YouTube. La redazione di Alloradillo
#arte #gioconda #leonardo #louvre"""
open('/home/claude/gio/descrizione.txt','w').write(D);print(len(D),len(D.encode()));print(cap)
