"""Riascolta i wav di un ramo e scrive che cosa dicono e quando (faster-whisper medium, gratis)."""
import glob, json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("medium", device="cpu", compute_type="int8"); d = {}
for f in sorted(glob.glob(sys.argv[1] + "/*.wav")):
    s, _ = m.transcribe(np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]), np.float32), language="it", word_timestamps=True)
    d[f.split("/")[-1]] = [[round(x.start, 2), round(x.end, 2), x.text.strip()] for x in s]
json.dump(d, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
