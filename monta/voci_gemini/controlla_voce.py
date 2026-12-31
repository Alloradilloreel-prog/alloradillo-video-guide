"""Riascolta le voci e le confronta col copione (22/12/2026, chat YouTube).
Perché: il 22/12 Gemini TTS ha saltato una frase intera e l'esito diceva «ok». Gratis: faster-whisper sul runner pubblico.
Uso: controlla_voce.py copione.json cartella_voci  -> cartella_voci/controllo.json (parole con i tempi, frasi mancanti)."""
import json, os, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel

LINGUA = json.load(open(sys.argv[1], encoding="utf-8")).get("lingua", "it")  # 31/12/2026: Short tradotti ("en", "cs")

def parole(t):
    try: from num2words import num2words; t = re.sub(r"\d+", lambda n: " " + num2words(int(n[0]), lang=LINGUA) + " ", t)  # «1978» detto e «millenovecento…» scritto
    except Exception: pass
    return re.findall(r"[a-zàèéìòùáčďěíňóřšťúůýž]+", t.lower())


def intrusi(testo, W):
    """29/12/2026 (Fuori museo n. 1): Gemini 3.8 ha aggiunto DA SOLO 23 secondi di parlato («il treno… sarà domani»). Il vecchio controllo
    guardava solo le parole mancanti. Qui: 6 o più parole di fila dette e mai scritte = pezzo da rifare o da tagliare."""
    import difflib
    a, b = parole(testo), [(q, w[1]) for w in W for q in parole(w[0])]; o = []
    for tag, i, j, k, l in difflib.SequenceMatcher(None, a, [q for q, _ in b], autojunk=False).get_opcodes():
        if tag in ("insert", "replace") and (l - k) - (j - i) >= 6: o.append([b[k][1], " ".join(q for q, _ in b[k:l])[:200]])
    return o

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
    seg, _ = m.transcribe(x, language=LINGUA, word_timestamps=True)
    W = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for s in seg for w in s.words]
    dette = set(parole(" ".join(w[0] for w in W))); manca = []
    for riga in p["testo"].split("\n"):
        r = [x for x in parole(riga) if len(x) > 3]
        if r and sum(x in dette for x in r) / len(r) < .6: manca.append(riga)
    troppo = intrusi(p["testo"], W)
    male = re.findall(r"\b[Ee]ra nat[oa] (?:a|ad|in|nel|il) [^.]{0,30}", p["testo"])  # Andrea 30/12/2026: «era nato a» non si dice
    male += [f"{r} ripetuto {n} volte" for r in ("il pittore", "la pittrice", "lo scrittore", "la scrittrice", "il poeta", "la poetessa", "il regista", "il cantautore", "la cantante") for n in [len(re.findall(r"\b" + r + r"\b", p["testo"].lower()))] if n > 2]  # Andrea 30/12 01:05
    if male: print(p["id"], "ITALIANO DA RISCRIVERE:", male)
    esito[p["id"]] = {"ok": not manca and not troppo and not male, "italiano": male, "righe_da_riascoltare": manca, "parole_inventate": troppo, "parole": W}
    print(p["id"], "OK" if not manca and not troppo else "MANCA: " + " | ".join(manca) + ("  INVENTATE: " + str(troppo) if troppo else ""))
json.dump(esito, open(f"{cart}/controllo.json", "w", encoding="utf-8"), ensure_ascii=False)
