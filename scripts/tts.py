"""Voce clonata di Andrea con Chatterbox Multilingual (Resemble AI, licenza MIT).

Uso: python scripts/tts.py copioni/NOME.txt uscite/NOME

Copione: una frase per riga; righe vuote e righe con # ignorate; «[pausa 0.8]» = silenzio voluto.
VOCE DEL CANALE = prova 10 scelta da Andrea il 10/12/2026 (valori predefiniti qui sotto).
v2 (10/12/2026, dopo l'ascolto di Andrea: voce trascinata, intonazione che riparte a ogni frase,
pause meccaniche):
- le frasi vicine sono generate INSIEME a blocchi (fino a BLOCCO caratteri), così l'intonazione
  prosegue da una frase all'altra;
- il silenzio che il modello mette all'inizio e alla fine di ogni blocco viene tolto e
  sostituito da pause decise dalla punteggiatura, con piccola variazione casuale;
- alla fine la voce viene accelerata di VELOCITA (senza cambiare il tono).
Uscite: voce.wav, tempi.json (inizio/fine stimati di ogni riga, per montaggio e sottotitoli),
misure.json (tempo di calcolo e parametri usati).
"""
import hashlib, json, os, random, re, subprocess, sys, time

import numpy as np
import torch
import torchaudio as ta
import librosa

from chatterbox.mtl_tts import ChatterboxMultilingualTTS

RIF = os.environ.get("VOCE_RIF", "voce/rif2_R3.wav")
ESAGERAZIONE = float(os.environ.get("ESAGERAZIONE", "0.65"))
CFG = float(os.environ.get("CFG", "0.35"))
TEMPERATURA = float(os.environ.get("TEMPERATURA", "0.8"))
VELOCITA = float(os.environ.get("VELOCITA", "1.03"))
BLOCCO = int(os.environ.get("BLOCCO", "260"))
SEME = int(os.environ.get("SEME", "42"))
CANDIDATI = int(os.environ.get("CANDIDATI", "3"))   # versioni generate per ogni blocco; si tiene la migliore
RIFINITURA = os.environ.get("RIFINITURA", "1") == "1"
# 12/12/2026 (Andrea): ARCHIVIO DEI PEZZI DI VOCE. Ogni blocco già generato si salva in CACHE_VOCE con una chiave
# (testo + voce + parametri): se il copione cambia, si rigenerano SOLO i blocchi cambiati. Vuoto = archivio spento.
CACHE_VOCE = os.environ.get("CACHE_VOCE", "")
CODA = float(os.environ.get("CODA", "0.15"))           # coda della voce tenuta dopo il taglio del silenzio
CADENZA = float(os.environ.get("CADENZA", "0.4"))      # premio ai candidati che chiudono con tono discendente  # leggera pulizia del suono finale
# pausa dopo la fine di un blocco, secondo l'ultimo segno
PAUSE = {".": 0.36, "?": 0.42, "!": 0.40, ":": 0.28, ";": 0.28, ",": 0.20}


def blocchi(righe):
    """[(testo_blocco, [indici righe], pausa_extra_dopo)]"""
    out, cur, idx = [], "", []
    for i, r in righe:
        m = re.fullmatch(r"\[pausa ([\d.]+)\]", r)
        if m:
            if cur: out.append([cur, idx, 0.0]); cur, idx = "", []
            if out: out[-1][2] += float(m.group(1))
            continue
        if cur and len(cur) + 1 + len(r) > BLOCCO:
            out.append([cur, idx, 0.0]); cur, idx = "", []
        cur = (cur + " " + r).strip(); idx.append(i)
    if cur: out.append([cur, idx, 0.0])
    return out


_giudici = {}


def valuta(y, sr, testo):
    """Naturalezza stimata (UTMOS, 1-5) meno errori di pronuncia (Whisper, quota di parole sbagliate)."""
    import jiwer
    if not _giudici:
        _giudici["mos"] = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
        from faster_whisper import WhisperModel
        _giudici["asr"] = WhisperModel("small", device="cpu", compute_type="int8")
    w16 = librosa.resample(y, orig_sr=sr, target_sr=16000)
    with torch.no_grad():
        mos = float(_giudici["mos"](torch.from_numpy(w16).float().unsqueeze(0), 16000))
    segs, _ = _giudici["asr"].transcribe(w16, language="it")
    detto = " ".join(s.text for s in segs)
    norm = lambda t: re.sub(r"[^\wàèéìòù ]", " ", t.lower())
    wer = jiwer.wer(norm(testo), norm(detto)) if norm(testo).strip() else 0.0
    # cadenza finale: pendenza del tono nell'ultimo mezzo secondo di voce (negativa = chiude)
    cad = 0.0
    try:
        yt, _ = librosa.effects.trim(w16, top_db=35)
        coda = yt[-int(0.6 * 16000):]
        f0, ok, _ = librosa.pyin(coda, fmin=70, fmax=400, sr=16000, frame_length=1024)
        v = f0[ok] if ok is not None else []
        if len(v) >= 6:
            cad = float(np.polyfit(np.arange(len(v)), np.log(v), 1)[0] * len(v))  # variazione log del tono
    except Exception:
        pass
    chiude = testo.rstrip()[-1:] in ".!"
    premio = CADENZA * (1 if cad < -0.05 else (-1 if cad > 0.05 else 0)) if chiude else 0.0
    return {"mos": round(mos, 3), "errori": round(wer, 3), "cadenza": round(cad, 3),
            "punteggio": round(mos - 2.0 * wer + premio, 3)}


def main(copione, cartella):
    os.makedirs(cartella, exist_ok=True)
    random.seed(SEME); torch.manual_seed(SEME)
    t0 = time.time()
    model = None
    t_carica = 0.0
    sr = 24000  # frequenza di Chatterbox; si riprende da model.sr se il modello viene caricato
    riusati = 0
    righe = [r.strip() for r in open(copione, encoding="utf-8")]
    righe = [r for r in righe if r and not r.startswith("#")]
    # dizionario di pronuncia (voce/pronuncia.json): parole intere -> grafia per la voce
    try:
        diz = {k: v for k, v in json.load(open(os.path.join(os.path.dirname(__file__), "..", "voce", "pronuncia.json"), encoding="utf-8")).items() if not k.startswith("_")}
        for k, v in sorted(diz.items(), key=lambda kv: -len(kv[0])):
            righe = [re.sub(r"(?<![\wàèéìòù])" + re.escape(k) + r"(?![\wàèéìòù])", v, r) for r in righe]
    except FileNotFoundError:
        pass
    testo = {i: r for i, r in enumerate(righe)}
    pezzi, tempi, pos, punteggi = [], [], 0.0, []
    fade = int(0.012 * sr)
    t1 = time.time()
    bl = blocchi(list(enumerate(righe)))
    for k, (frase, idx, extra) in enumerate(bl):
        chiave = hashlib.sha1("|".join(map(str, [frase, RIF, ESAGERAZIONE, CFG, TEMPERATURA, SEME,
                                                 CANDIDATI, CADENZA])).encode("utf-8")).hexdigest()[:20]
        archivio = os.path.join(CACHE_VOCE, chiave + ".npz") if CACHE_VOCE else ""
        if archivio and os.path.exists(archivio):
            dati = np.load(archivio)
            y = dati["y"].astype(np.float32); sr = int(dati["sr"]); riusati += 1
            print(f"  blocco {k+1}: riusato dall'archivio", flush=True)
            cand = None
        else:
            cand = []
            if model is None:
                tc = time.time()
                model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
                t_carica = time.time() - tc; sr = model.sr
        for c in range(CANDIDATI if cand is not None else 0):
            torch.manual_seed(SEME + 1000 * k + c)
            wav = model.generate(frase, language_id="it", audio_prompt_path=RIF,
                                 exaggeration=ESAGERAZIONE, cfg_weight=CFG, temperature=TEMPERATURA)
            cand.append(wav.squeeze(0).numpy())
        if cand is None:
            pass
        elif CANDIDATI > 1:
            voti = [valuta(y, sr, frase) for y in cand]
            scelta = max(range(len(cand)), key=lambda c: voti[c]["punteggio"])
            punteggi.append({"blocco": k, "voti": voti, "scelto": scelta})
            print("  voti:", [v["punteggio"] for v in voti], "-> scelto", scelta, flush=True)
            y = cand[scelta]
        else:
            y = cand[0]
        if cand is not None and archivio:
            os.makedirs(CACHE_VOCE, exist_ok=True)
            np.savez_compressed(archivio, y=y.astype(np.float16), sr=sr)
        # v4 (10/12/2026, Andrea: fine frase poco conclusiva prima dei salti): si taglia il silenzio
        # ma si tiene la coda naturale della voce (CODA s) con una dissolvenza più lunga.
        _, (a_i, b_i) = librosa.effects.trim(y, top_db=40, frame_length=1024, hop_length=128)
        b_i = min(len(y), b_i + int(CODA * sr))
        y = y[a_i:b_i].copy()
        fo = int(0.07 * sr)
        if len(y) > fade + fo:
            y[:fade] *= np.linspace(0, 1, fade); y[-fo:] *= np.linspace(1, 0, fo)
        dur = len(y) / sr
        # tempi delle righe nel blocco: in proporzione ai caratteri (stima)
        lun = [len(testo[i]) + 8 for i in idx]; tot = sum(lun); a = pos
        for i, l in zip(idx, lun):
            b = a + dur * l / tot
            tempi.append({"riga": i, "testo": testo[i], "inizio": round(a, 3), "fine": round(b, 3)}); a = b
        pezzi.append(y); pos += dur
        if k < len(bl) - 1:
            p = PAUSE.get(frase.rstrip()[-1], 0.3) * random.uniform(0.85, 1.15) + extra
            pezzi.append(np.zeros(int(p * sr))); pos += p
        print(f"[blocco {k+1}/{len(bl)}] {len(frase)} car, {dur:.1f}s audio, {time.time()-t1:.0f}s totali", flush=True)
    t_gen = time.time() - t1
    grezzo = os.path.join(cartella, "voce_grezza.wav")
    ta.save(grezzo, torch.from_numpy(np.concatenate(pezzi)).float().unsqueeze(0), sr)
    finale = os.path.join(cartella, "voce.wav")
    filtro = f"atempo={VELOCITA}"
    if RIFINITURA:  # taglia rimbombi bassi, compressione dolce, presenza leggera, stanza appena accennata
        filtro += (",highpass=f=75,equalizer=f=3500:t=q:w=1.2:g=1.5,"
                   "acompressor=threshold=-22dB:ratio=2.2:attack=15:release=180:makeup=2,"
                   "aecho=0.9:0.6:22|41:0.06|0.04")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", grezzo, "-filter:a", filtro,
                    "-ar", str(sr), "-c:a", "pcm_s16le", finale], check=True)
    os.remove(grezzo)
    for t in tempi:
        t["inizio"] = round(t["inizio"] / VELOCITA, 3); t["fine"] = round(t["fine"] / VELOCITA, 3)
    json.dump(tempi, open(os.path.join(cartella, "tempi.json"), "w"), ensure_ascii=False, indent=1)
    misure = {"secondi_caricamento": round(t_carica), "secondi_generazione": round(t_gen),
              "secondi_audio": round(pos / VELOCITA, 1),
              "rapporto_calcolo_audio": round(t_gen / max(pos, 1), 2), "riferimento": RIF,
              "esagerazione": ESAGERAZIONE, "cfg": CFG, "temperatura": TEMPERATURA,
              "velocita": VELOCITA, "blocco": BLOCCO, "seme": SEME,
              "candidati": CANDIDATI, "blocchi_riusati": riusati, "blocchi_totali": len(bl), "rifinitura": RIFINITURA, "voti": punteggi}
    json.dump(misure, open(os.path.join(cartella, "misure.json"), "w"), indent=1)
    print(misure)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
