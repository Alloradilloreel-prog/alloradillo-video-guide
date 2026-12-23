"""Riascolta le voci e le confronta col copione (22/12/2026, chat YouTube).
Perché: il 22/12 Gemini TTS ha saltato una frase intera e l'esito diceva «ok». Gratis: faster-whisper sul runner pubblico.
Uso: controlla_voce.py copione.json cartella_voci  -> cartella_voci/controllo.json (parole con i tempi, frasi mancanti)."""
import json, os, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

def parole(t): return re.findall(r"[a-zàèéìòù]+", t.lower())

cop, cart = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
m = WhisperModel("medium", compute_type="int8"); esito = {}
for p in cop["pezzi"]:
    f = next((f"{cart}/{p['id']}.{e}" for e in ("flac", "wav") if os.path.exists(f"{cart}/{p['id']}.{e}")), None)
    if not f:
        esito[p["id"]] = {"ok": False, "motivo": "file assente"}; continue
    # 23/12/2026 (Fabbrica video giro 16): un WAV dentro il WAV (modelli 3.8 col vecchio gemini_tts.py) = «brrt» forte a fine frase
    grezzo = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "s16le", "-ac", "1", "-"], capture_output=True).stdout
    if grezzo[:4] == b"RIFF":
        esito[p["id"]] = {"ok": False, "motivo": "intestazione RIFF dentro l'audio: rumore a fine frase, rifare con gemini_tts.py nuovo"}
        print(p["id"], "RUMORE RIFF"); continue
    # audio letto con ffmpeg: la lettura interna di faster-whisper si rompe con le versioni nuove di PyAV
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ar", "16000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    seg, _ = m.transcribe(x, language="it", word_timestamps=True)
    W = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in seg for w in s.words]
    dette = set(parole(" ".join(w[0] for w in W))); manca = []
    for riga in p["testo"].split("\n"):
        r = [x for x in parole(riga) if len(x) > 3]
        if r and sum(x in dette for x in r) / len(r) < .6: manca.append(riga)
    esito[p["id"]] = {"ok": not manca, "righe_da_riascoltare": manca, "parole": W}
    print(p["id"], "OK" if not manca else "MANCA: " + " | ".join(manca))
json.dump(esito, open(f"{cart}/controllo.json", "w", encoding="utf-8"), ensure_ascii=False)
