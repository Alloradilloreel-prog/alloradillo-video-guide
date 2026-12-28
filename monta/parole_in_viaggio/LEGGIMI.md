# Parole in viaggio – Short (Fabbrica video)
## dollaro.py (giro 21, 28/12/2026) – BOZZA v4, NON pubblicare
Copione v6: agenti-gemini/rubriche/fabbrica_video/short_dollaro_v6.md. Mappa: world-atlas 50m (`npm pack world-atlas@2`, dominio pubblico Natural Earth), moneta e monti disegnati da noi.
Voce Zephyr, prese miste (riascolto: presa A intera «Joachino», «bosta», «all'Europa»; presa B per riga «Dollar diventa dollar»):
```
git clone -b voci-short_dollaro_b … voce_b ; git clone -b voci-short_dollaro … voce_a
mkdir voce_mix; cp voce_b/r{0,1,2,4,5}.flac voce_mix/
ffmpeg -i voce_b/r3.flac -t 2.0 voce_mix/b3.flac           # «La moneta gira l'Europa.»
ffmpeg -ss 31.0 -t 6.4 -i voce_a/narr.flac voce_mix/a3.flac # «Taler diventa daler … dollar.» (taglio nel silenzio 30,71-31,15)
cp parole_in_viaggio/voce_mix/controllo.json voce_mix/
pip install cairocffi opencv-python-headless ; VOCE=…/voce_mix ATL=…/countries-50m.json OUT=. python3 dollaro.py s|r
```
Controlli v1→v3: Q-01 8 → 7 → 7,5; telefono 7 → 7 → 7,5; cieca 7 → 6,5 → 7. v4 = correzioni grafiche di v3 (rotta pigiama India→Londra per mare→Italia, piccone a nord-ovest), da ricontrollare.
