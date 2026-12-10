"""Voce clonata di Andrea con Chatterbox Multilingual (Resemble AI, licenza MIT).

Uso: python scripts/tts.py copioni/NOME.txt uscite/NOME

Copione: una frase per riga; righe vuote e righe con # ignorate; «[pausa 0.8]» = silenzio voluto.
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
import json, os, random, re, subprocess, sys, time

import numpy as np
import torch
import torchaudio as ta
import librosa

from chatterbox.mtl_tts import ChatterboxMultilingualTTS

RIF = os.environ.get("VOCE_RIF", "voce/riferimento_20s.wav")
ESAGERAZIONE = float(os.environ.get("ESAGERAZIONE", "0.55"))
CFG = float(os.environ.get("CFG", "0.3"))
TEMPERATURA = float(os.environ.get("TEMPERATURA", "0.8"))
VELOCITA = float(os.environ.get("VELOCITA", "1.07"))
BLOCCO = int(os.environ.get("BLOCCO", "260"))
SEME = int(os.environ.get("SEME", "42"))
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


def main(copione, cartella):
    os.makedirs(cartella, exist_ok=True)
    random.seed(SEME); torch.manual_seed(SEME)
    t0 = time.time()
    model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    t_carica = time.time() - t0
    sr = model.sr
    righe = [r.strip() for r in open(copione, encoding="utf-8")]
    righe = [r for r in righe if r and not r.startswith("#")]
    testo = {i: r for i, r in enumerate(righe)}
    pezzi, tempi, pos = [], [], 0.0
    fade = int(0.012 * sr)
    t1 = time.time()
    bl = blocchi(list(enumerate(righe)))
    for k, (frase, idx, extra) in enumerate(bl):
        wav = model.generate(frase, language_id="it", audio_prompt_path=RIF,
                             exaggeration=ESAGERAZIONE, cfg_weight=CFG, temperature=TEMPERATURA)
        y = wav.squeeze(0).numpy()
        y, _ = librosa.effects.trim(y, top_db=40, frame_length=1024, hop_length=128)
        if len(y) > 2 * fade:
            y[:fade] *= np.linspace(0, 1, fade); y[-fade:] *= np.linspace(1, 0, fade)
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
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", grezzo, "-filter:a", f"atempo={VELOCITA}",
                    "-ar", str(sr), "-c:a", "pcm_s16le", finale], check=True)
    os.remove(grezzo)
    for t in tempi:
        t["inizio"] = round(t["inizio"] / VELOCITA, 3); t["fine"] = round(t["fine"] / VELOCITA, 3)
    json.dump(tempi, open(os.path.join(cartella, "tempi.json"), "w"), ensure_ascii=False, indent=1)
    misure = {"secondi_caricamento": round(t_carica), "secondi_generazione": round(t_gen),
              "secondi_audio": round(pos / VELOCITA, 1),
              "rapporto_calcolo_audio": round(t_gen / max(pos, 1), 2), "riferimento": RIF,
              "esagerazione": ESAGERAZIONE, "cfg": CFG, "temperatura": TEMPERATURA,
              "velocita": VELOCITA, "blocco": BLOCCO, "seme": SEME}
    json.dump(misure, open(os.path.join(cartella, "misure.json"), "w"), indent=1)
    print(misure)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
