"""Voce clonata di Andrea con Chatterbox Multilingual (Resemble AI, licenza MIT).

Uso: python scripts/tts.py copioni/NOME.txt uscite/NOME

Il copione ha una frase per riga. Righe vuote e righe che iniziano con # sono ignorate.
Una riga «[pausa 0.8]» inserisce silenzio. Per ogni riga salva un wav numerato,
poi unisce tutto in NOME/voce.wav e scrive NOME/tempi.json (inizio/fine di ogni riga,
servono al montaggio e ai sottotitoli) e NOME/misure.json (tempo di calcolo).
"""
import json, os, re, sys, time

import torch
import torchaudio as ta

# I pesi sono salvati da GPU: sul runner GitHub (solo processore) vanno caricati su CPU.
_orig_load = torch.load
def _cpu_load(*a, **k):
    k.setdefault("map_location", torch.device("cpu"))
    return _orig_load(*a, **k)
torch.load = _cpu_load

from chatterbox.mtl_tts import ChatterboxMultilingualTTS

RIF = os.environ.get("VOCE_RIF", "voce/riferimento_20s.wav")
ESAGERAZIONE = float(os.environ.get("ESAGERAZIONE", "0.45"))
CFG = float(os.environ.get("CFG", "0.5"))
TEMPERATURA = float(os.environ.get("TEMPERATURA", "0.7"))


def main(copione, cartella):
    os.makedirs(cartella, exist_ok=True)
    t0 = time.time()
    torch.manual_seed(int(os.environ.get("SEME", "42")))
    model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
    t_carica = time.time() - t0
    sr = model.sr
    pezzi, tempi, pos = [], [], 0.0
    righe = [r.strip() for r in open(copione, encoding="utf-8")]
    righe = [r for r in righe if r and not r.startswith("#")]
    t1 = time.time()
    for i, riga in enumerate(righe):
        m = re.fullmatch(r"\[pausa ([\d.]+)\]", riga)
        if m:
            n = int(float(m.group(1)) * sr)
            pezzi.append(torch.zeros(1, n)); pos += n / sr
            continue
        wav = model.generate(riga, language_id="it", audio_prompt_path=RIF,
                             exaggeration=ESAGERAZIONE, cfg_weight=CFG,
                             temperature=TEMPERATURA)
        ta.save(os.path.join(cartella, f"riga_{i:03d}.wav"), wav, sr)
        dur = wav.shape[-1] / sr
        tempi.append({"riga": i, "testo": riga, "inizio": round(pos, 3), "fine": round(pos + dur, 3)})
        pezzi.append(wav); pos += dur
        pezzi.append(torch.zeros(1, int(0.18 * sr))); pos += 0.18  # respiro tra le frasi
        print(f"[{i+1}/{len(righe)}] {dur:.1f}s audio in {time.time()-t1:.0f}s totali", flush=True)
    t_gen = time.time() - t1
    ta.save(os.path.join(cartella, "voce.wav"), torch.cat(pezzi, dim=-1), sr)
    json.dump(tempi, open(os.path.join(cartella, "tempi.json"), "w"), ensure_ascii=False, indent=1)
    misure = {"secondi_caricamento": round(t_carica), "secondi_generazione": round(t_gen),
              "secondi_audio": round(pos, 1), "rapporto_calcolo_audio": round(t_gen / max(pos, 1), 2),
              "esagerazione": ESAGERAZIONE, "cfg": CFG, "temperatura": TEMPERATURA}
    json.dump(misure, open(os.path.join(cartella, "misure.json"), "w"), indent=1)
    print(misure)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
