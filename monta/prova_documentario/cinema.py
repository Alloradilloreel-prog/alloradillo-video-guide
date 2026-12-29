"""Trattamento «da documentario» di una voce, gratis e tutto nostro (nessun suono altrui).
Uso: python3 cinema.py voce.wav uscita.mp3 [--tensione SECONDO] [--nuda]
Voce: 48 kHz, corpo in basso, meno scatola, presenza, compressione dolce, una stanza piccola. Sotto: vento e una nota bassa che cresce da --tensione."""
import subprocess, sys
import numpy as np
from scipy.signal import butter, fftconvolve, sosfiltfilt
SR = 48000; rng = np.random.default_rng(7)
f, out = sys.argv[1:3]; nuda = "--nuda" in sys.argv
ten = float(sys.argv[sys.argv.index("--tensione") + 1]) if "--tensione" in sys.argv else None
CAT = ("highpass=f=60,equalizer=f=130:t=q:w=0.9:g=2.5,equalizer=f=380:t=q:w=1.1:g=-2.5,equalizer=f=3200:t=q:w=1:g=1.5,highshelf=f=9000:g=1.5,"
       "deesser=i=0.25,acompressor=threshold=-22dB:ratio=2.6:attack=12:release=180:makeup=2")
v = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", f, "-af", CAT, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).astype(float)
v /= np.abs(v).max() / 0.7
prima, dopo = (0.3, 0.5) if nuda else (2.0, 3.5)
n = int((prima + dopo) * SR) + len(v); s = np.zeros((n, 2)); i = int(prima * SR)


def banda(x, a, b): return sosfiltfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)


def lento(per, lo, hi):
    k = max(4, int(n / SR / per) + 3); p = rng.uniform(lo, hi, k)
    x = np.linspace(0, k - 1, n); j = np.minimum(x.astype(int), k - 2); w = (1 - np.cos((x - j) * np.pi)) / 2
    return p[j] * (1 - w) + p[j + 1] * w


t = np.arange(int(.32 * SR)) / SR
for c in (0, 1):
    ir = banda(rng.standard_normal(len(t)), 250, 5000) * np.exp(-t / .07); ir /= np.sqrt((ir ** 2).sum())
    s[i:i + len(v), c] += v + 0.055 * fftconvolve(v, ir)[: len(v)]
if not nuda:
    for c in (0, 1):
        w = banda(rng.standard_normal(n), 140, 700) * lento(4.5, .25, 1) + .35 * banda(rng.standard_normal(n), 900, 3200) * lento(3, 0, 1) ** 2
        s[:, c] += .010 * w / w.std()
    if ten is not None:
        x = np.arange(n) / SR; e = np.clip((x - prima - ten + 5) / 5, 0, 1) ** 2
        d = sum(a * np.sin(2 * np.pi * h * x + 1.5 * np.sin(2 * np.pi * r * x)) for a, h, r in ((1, 55, .07), (.55, 82.4, .11), (.3, 110.3, .05), (.12, 164.8, .09)))
        s += (.022 * e * d)[:, None]
    a = np.minimum(1, np.arange(n) / (1.5 * SR)) * np.minimum(1, np.arange(n)[::-1] / (2.5 * SR)); s *= a[:, None]
s *= .8 / np.abs(s).max()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-b:a", "256k", out], input=s.astype(np.float32).tobytes(), check=True)
