"""Voci recitate con Gemini TTS (chiave GRATUITA GEMINI_API_KEY) – Fabbrica video 20/12/2026.
Andrea 20/12: pause giuste secondo la punteggiatura, testimoni che si giustificano (uno arrabbiato, uno impaurito).
copione.json: {"pezzi":[{"id":"aldo","voce":"Charon","stile":"arrabbiato, offeso","testo":"..."}]}
Mai la chiave a schermo o nei file. Uscite: id.wav (24 kHz mono) + esito.json."""
import base64, hashlib, json, os, sys, time, urllib.request, urllib.error, wave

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
# 29/12/2026 (Andrea 15:18: «è già successo che qualcosa è uscito senza voce, non deve succedere»):
# 1) i pezzi già riusciti con lo STESSO testo, voce e stile non si rifanno (la quota gratuita è circa 10 richieste al giorno per modello);
# 2) quello che manca finisce in MANCANTI.json: il giro delle 09:20 lo riprova da solo quando la quota è rinnovata;
# 3) RISERVA: se c'è GOOGLE_TTS_KEY (Google Cloud, 1 milione di caratteri al mese gratis) la stessa voce esce da lì.
GC = os.environ.get("GOOGLE_TTS_KEY", "").strip()


def firma(p): return hashlib.sha1(json.dumps([p["testo"], p["voce"], p.get("stile", "")], ensure_ascii=False).encode()).hexdigest()


def riserva(p):
    corpo = {"input": {"text": p["testo"]}, "voice": {"languageCode": "it-IT", "name": f"it-IT-Chirp3-HD-{p['voce']}"},
             "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000}}
    q = urllib.request.Request("https://texttospeech.googleapis.com/v1/text:synthesize", data=json.dumps(corpo).encode(),
                               headers={"Content-Type": "application/json", "x-goog-api-key": GC})
    return pcm(base64.b64decode(json.load(urllib.request.urlopen(q, timeout=120))["audioContent"]))


try: PRIMA = {x["firma"]: x for x in json.load(open(f"{out}/esito.json")) if x.get("ok") and x.get("firma")}
except Exception: PRIMA = {}
for p in cop["pezzi"]:
    if firma(p) in PRIMA and PRIMA[firma(p)]["id"] == p["id"] and any(os.path.exists(f"{out}/{p['id']}.{e}") for e in ("flac", "wav")):
        esito.append(PRIMA[firma(p)]); print(p["id"], "già fatto"); continue
    for e in ("flac", "wav"):
        if os.path.exists(f"{out}/{p['id']}.{e}"): os.remove(f"{out}/{p['id']}.{e}")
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
                esito.append({"id": p["id"], "modello": m, "ok": True, "firma": firma(p)}); ok = True; break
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
    if not ok and GC:
        try:
            b, hz = riserva(p)
            with wave.open(f"{out}/{p['id']}.wav", "wb") as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(hz); w.writeframes(b)
            esito.append({"id": p["id"], "modello": "riserva Google Cloud Chirp3-HD", "ok": True, "firma": firma(p)}); ok = True
        except Exception as e: esito.append({"id": p["id"], "modello": "riserva", "errore": str(e)[:200]})
    print(p["id"], "ok" if ok else "NO")
    time.sleep(7)
json.dump(esito, open(f"{out}/esito.json", "w"), ensure_ascii=False, indent=1)
manca = [p["id"] for p in cop["pezzi"] if not any(x["id"] == p["id"] and x.get("ok") for x in esito)]
if len(sys.argv) > 3:  # elenco comune dei pezzi senza voce, letto dal giro delle 09:20
    f = sys.argv[3]; d = json.load(open(f)) if os.path.exists(f) else {}; n = os.path.basename(sys.argv[1])
    if manca: d[n] = {"mancano": manca, "dal": d.get(n, {}).get("dal") or time.strftime("%Y-%m-%d"), "prove": d.get(n, {}).get("prove", 0) + 1}
    else: d.pop(n, None)
    json.dump(d, open(f, "w"), ensure_ascii=False, indent=1, sort_keys=True)
if manca: print("SENZA VOCE:", manca); sys.exit(3)
