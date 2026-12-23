"""Voci recitate con Gemini TTS (chiave GRATUITA GEMINI_API_KEY) – Fabbrica video 20/12/2026.
Andrea 20/12: pause giuste secondo la punteggiatura, testimoni che si giustificano (uno arrabbiato, uno impaurito).
copione.json: {"pezzi":[{"id":"aldo","voce":"Charon","stile":"arrabbiato, offeso","testo":"..."}]}
Mai la chiave a schermo o nei file. Uscite: id.wav (24 kHz mono) + esito.json."""
import base64, json, os, sys, time, urllib.request, urllib.error, wave

KEY = os.environ["GEMINI_API_KEY"]
MODELLI = ["gemini-2.5-flash-preview-tts", "gemini-2.5-flash-tts", "gemini-2.5-pro-preview-tts"]
try:  # 23/12/2026: ogni modello ha il suo limite gratuito al giorno: aggiunge da solo gli altri modelli voce della chiave
    _l = json.load(urllib.request.urlopen(urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200", headers={"x-goog-api-key": KEY}), timeout=60))
    _n = [x["name"].split("/")[-1] for x in _l["models"] if "tts" in x["name"]]
    print("modelli voce:", _n)
    MODELLI = [m for m in MODELLI if m in _n] + sorted((m for m in _n if m not in MODELLI), reverse=True)
except Exception as e: print("elenco modelli non letto", type(e).__name__)
FINITI = set()


def pcm(b, rate=24000):
    """23/12/2026 (Q-01 Fabbrica video giro 16): i modelli 3.8 mandano un WAV INTERO (intestazione RIFF + metadati C2PA
    in coda), non audio grezzo: scritto dentro un altro WAV diventava un «brrt» forte a fine frase. Qui si tiene solo il blocco data."""
    if b[:4] != b"RIFF": return b, rate
    i = 12
    while i + 8 <= len(b):
        nome, n = b[i:i + 4], int.from_bytes(b[i + 4:i + 8], "little")
        if nome == b"fmt ": rate = int.from_bytes(b[i + 12:i + 16], "little")
        if nome == b"data": return b[i + 8:i + 8 + n], rate
        i += 8 + n + (n & 1)
    return b[44:], rate
cop = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
esito = []
for p in cop["pezzi"]:
    prompt = f"Leggi in italiano, {p['stile']}. Rispetta le pause della punteggiatura (virgole brevi, puntini lunghi). Testo: {p['testo']}"
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": p["voce"]}}}}}
    ok = False
    for m in [x for x in MODELLI if x not in FINITI]:
        # 23/12/2026: i modelli 3.x leggono ad alta voce anche le istruzioni: a loro si dà SOLO il testo
        body["contents"][0]["parts"][0]["text"] = prompt if "2.5" in m else p["testo"]
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
        for tentativo in range(3):
            try:
                r = json.load(urllib.request.urlopen(req, timeout=120))
                b = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
                b, hz = pcm(b)
                with wave.open(f"{out}/{p['id']}.wav", "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz); w.writeframes(b)
                esito.append({"id": p["id"], "modello": m, "ok": True}); ok = True; break
            except urllib.error.HTTPError as e:
                tutto = e.read().decode(); msg = tutto[:300]
                if e.code == 429 and "PerDay" in tutto:
                    FINITI.add(m); esito.append({"id": p["id"], "modello": m, "errore": "limite del giorno"}); break
                esito.append({"id": p["id"], "modello": m, "errore": e.code, "msg": msg})
                if e.code == 429: time.sleep(25); continue
                break
            except Exception as e:
                esito.append({"id": p["id"], "modello": m, "errore": str(e)[:200]}); break
        if ok: break
    print(p["id"], "ok" if ok else "NO")
    time.sleep(7)
json.dump(esito, open(f"{out}/esito.json", "w"), ensure_ascii=False, indent=1)
