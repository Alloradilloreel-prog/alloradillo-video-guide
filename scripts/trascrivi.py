"""Trascrive un audio con parole e tempi (faster-whisper), per scegliere i pezzi di riferimento."""
import json, sys
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else "medium", device="cpu", compute_type="int8")
segs, _ = m.transcribe(sys.argv[1], language="it", word_timestamps=True, vad_filter=False)
out = [{"inizio": round(s.start, 2), "fine": round(s.end, 2), "testo": s.text.strip(),
        "parole": [[round(w.start, 2), round(w.end, 2), w.word] for w in s.words]} for s in segs]
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
for s in out: print(f"{s['inizio']:7.2f}-{s['fine']:7.2f} {s['testo']}")
