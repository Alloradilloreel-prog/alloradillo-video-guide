# Grafica animata gratuita (provata il 27/12/2026)
HyperFrames 0.10.79, licenza Apache 2.0: si scrive una pagina HTML con animazioni GSAP e diventa mp4. Prova: 6 secondi a 1920x1080, 25 fps, in 20 secondi (un video di 9 minuti: circa mezz'ora, stima).
Uso: `export HYPERFRAMES_NO_TELEMETRY=1; npm i hyperframes; npx hyperframes init NOME --example blank --non-interactive --skip-skills`, poi si sostituisce index.html con quello di qui e `npx hyperframes render -f 25 -o uscita.mp4`.
gsap.min.js va tenuto in locale. Titoli grandi sul fondo verde della galleria: EB Garamond/Fraunces chiaro, UNA parola gialla #f4c542. Fare capitoli separati e unirli con ffmpeg; voce e musica si aggiungono alla fine.
Serve per: parole che entrano a tempo con la voce, cerchi, frecce, linee del tempo, mappe, numeri che crescono. I quadri si muovono meglio con motore.py (OpenCV).
