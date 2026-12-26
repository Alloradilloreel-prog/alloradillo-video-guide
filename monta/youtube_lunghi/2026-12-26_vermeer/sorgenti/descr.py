import json,scene
f=lambda t:f"{int(t)//60}:{int(t)%60:02d}"
cap='\n'.join(f"{f(0 if i==0 else t+.6)} {s}" for i,(t,s) in enumerate(scene.CAP))
D=f"""In questo quadro di Vermeer c'è un muro vuoto. Per più di duecento anni, a occhio nudo, nessuno ha visto il Cupido che c'era sotto, grande quasi quanto la ragazza che legge la lettera.
Chi l'ha coperto? E perché, da quando è tornato, quella lettera racconta un'altra storia?

👇 Voi il muro l'avreste tolto o lasciato com'era?

CAPITOLI
{cap}

IL QUADRO
Johannes Vermeer, «Donna che legge una lettera davanti alla finestra», 1657-59 circa, olio su tela, 83 × 64,5 cm, Gemäldegalerie Alte Meister, Dresda.

FONTI
Essential Vermeer, scheda del quadro: https://essentialvermeer.com/cat_about/open.html
The Art Newspaper, 7 maggio 2019: https://www.theartnewspaper.com/2019/05/07/hidden-cupid-resurfaces-in-one-of-vermeers-best-known-works-after-two-and-a-half-centuries
The Irish Times / New York Times, settembre 2021: https://www.irishtimes.com/culture/art-and-design/visual-art/after-nearly-three-centuries-a-naked-cupid-surfaces-in-one-of-the-world-s-best-loved-artworks-1.4672469
The Common Reader, settembre 2021: https://commonreader.wustl.edu/vermeers-cupid-has-been-set-free/
Gemäldegalerie Alte Meister, Dresda, ricerca su Vermeer: https://gemaeldegalerie.skd.museum/en/research/vermeer/
Wikipedia: https://en.wikipedia.org/wiki/Girl_Reading_a_Letter_at_an_Open_Window
Plinio il Vecchio, «Storia naturale», libro XXXV (la gara fra Zeusi e Parrasio)
DailyArt Magazine: https://www.dailyartmagazine.com/cupid-vermeer/
Quando e da chi il Cupido sia stato coperto non si sa con precisione: le ipotesi del video sono ipotesi.

📖 Se vi piace indagare fra i quadri: «Il quadro della situazione – I casi di Tobia», ebook https://payhip.com/b/x7TEp
🎨 Altre storie d'arte: https://www.alloradillo.com/?da=youtube

Le immagini del quadro sono di pubblico dominio. Le battute di Cupido e della ragazza sono inventate per gioco. Radiografia, raschiatura e strati sono ricostruzioni grafiche. Animazione e voci realizzate con l'aiuto dell'intelligenza artificiale. Musica: Raccolta audio di YouTube. La redazione di Alloradillo
#arte #vermeer #storiadellarte #quadri"""
V=dict(chiave="2026-12-26_lungo_vermeer",video="https://raw.githubusercontent.com/alloradilloreel-prog/alloradillo-video-guide/main/monta/youtube_lunghi/2026-12-26_vermeer/vermeer.mp4",
copertina="https://raw.githubusercontent.com/alloradilloreel-prog/alloradillo-video-guide/main/monta/youtube_lunghi/2026-12-26_vermeer/copertina.jpg",
titolo="Per 200 anni hanno guardato questo quadro. Nel muro c'era qualcuno",descrizione=D,
tag=["Vermeer","Cupido Vermeer","Donna che legge una lettera","Dresda","quadro nascosto","restauro","misteri dell'arte","storia dell'arte","arte","quadri famosi","documentario arte"],
uscita="2026-12-26 15:30",ia=True,stato="da_caricare",playlist="quadri",approvato_da="Andrea 26/12/2026 02:02 e 02:23 (chat)")
json.dump(V,open('voce_coda.json','w'),ensure_ascii=False,indent=1);print(D[:1500]);print(len(D),len(V['titolo']))
