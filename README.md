# alloradillo-video-guide

Catena automatica dei video del canale YouTube **Alloradillo – Arte e viaggi** (@alloradilloarte).

- `copioni/*.txt`: copioni (una frase per riga). Un push qui avvia il workflow **Voce**.
- `scripts/tts.py`: voce sintetica (Chatterbox Multilingual, licenza MIT), dichiarata come contenuto sintetico su YouTube.
- `voce/*.enc`: campioni di riferimento cifrati; la chiave è solo nel segreto `VOICE_KEY` del repository.
- Ramo `uscite`: audio generati (FLAC), tempi per montaggio e sottotitoli, misure dei tempi di calcolo.

Repository pubblico per i minuti illimitati di GitHub Actions: nessun dato personale nei log, segreti solo nei Secrets.

## Prima immagine (29/12/2026)
Ogni video che nasce qui segue la regola 35 della redazione (`regole_comuni/PRIMA_IMMAGINE.md` nel repo delle regole): studio, tre anteprime, primo fotogramma forte, formato di sezione che resta quando i numeri lo premiano.
