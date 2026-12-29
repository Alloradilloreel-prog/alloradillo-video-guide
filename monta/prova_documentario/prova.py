"""Voce da documentario GRATIS (Andrea 29/12/2026 21:13): voci create da una descrizione con Gemini 3.8 («voice design»), chiave gratuita.
Lo stile va nel campo speech_metadata, MAI nel testo: i modelli 3.x leggono ad alta voce ciò che trovano nel testo.
Uso: python3 prova.py copione.json CARTELLA. Le voci create restano nel progetto un anno: l'id sta in voci.json."""
import base64, json, os, sys, time, urllib.error, urllib.request
K = os.environ["GEMINI_API_KEY"]; B = "https://generativelanguage.googleapis.com/v1beta/"
c = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); reg = []


def api(via, corpo=None):
    q = urllib.request.Request(B + via, data=json.dumps(corpo).encode() if corpo else None, headers={"x-goog-api-key": K, "Content-Type": "application/json"})
    try: return json.load(urllib.request.urlopen(q, timeout=180))
    except urllib.error.HTTPError as e: reg.append({"via": via, "errore": e.code, "msg": e.read().decode()[:500]}); return None


def audio(o):
    """Cerca il blocco audio dovunque sia nella risposta."""
    if isinstance(o, dict):
        if isinstance(o.get("data"), str) and len(o["data"]) > 2000: return o["data"]
        o = list(o.values())
    if isinstance(o, list):
        for x in o:
            a = audio(x)
            if a: return a


l = api("voices?language_code=it-IT&page_size=200") or api("voices?search=documentary&page_size=100")
if l: json.dump(l, open(f"{out}/libreria_it.json", "w"), ensure_ascii=False, indent=1)
voci = {}
for v in c["voci"]:
    r = api("voices", {"store": True, "voice": {"model": c["modelli"][0], "type": "prompted", "display_name": v["nome"], "gender": v["genere"], "language_code": "it-IT", "prompted": {"input": v["descrizione"]}}}) if not v.get("voce") else {"id": v["voce"]}
    if not r: continue
    voci[v["id"]] = r.get("id") or r.get("name"); a = audio(r)
    if a: open(f"{out}/{v['id']}_anteprima.wav", "wb").write(base64.b64decode(a))
    for m in c["modelli"]:
        s = api("interactions", {"model": m, "input": [{"type": "user_input", "content": [{"type": "text", "text": c["testo"], "annotations": [{"type": "speech_metadata", "style": v["stile"]}]}]}],
                                 "response_format": {"type": "audio"}, "generation_config": {"speech_config": [{"voice": voci[v["id"]]}]}})
        a = audio(s) if s else None
        if a:
            b = base64.b64decode(a); open(f"{out}/{v['id']}.wav" if b[:4] == b"RIFF" else f"{out}/{v['id']}.pcm", "wb").write(b)
            reg.append({"id": v["id"], "modello": m, "ok": True, "byte": len(b)}); break
        time.sleep(5)
json.dump(voci, open(f"{out}/voci.json", "w"), indent=1); json.dump(reg, open(f"{out}/esito.json", "w"), ensure_ascii=False, indent=1); print(json.dumps(reg, ensure_ascii=False)[:1500])
