"""Un volto disegnato che parla seguendo una voce (LivePortrait, licenza MIT, su CPU). Fabbrica video 23/12/2026.
Bocca dal volume della voce, palpebre e testa con movimenti nostri: nessun video di persone vere come guida,
niente InsightFace (i suoi modelli sono solo per ricerca non commerciale).
Uso (dentro la cartella di LivePortrait): python parla.py VOLTO_QUADRATO.png VOCE.wav CARTELLA_USCITA [fps]"""
import os, sys, time, wave
import cv2, numpy as np, torch
sys.path.insert(0, os.getcwd())
from src.config.inference_config import InferenceConfig
from src.live_portrait_wrapper import LivePortraitWrapper
from src.utils.camera import get_rotation_matrix
src, voce, out = sys.argv[1:4]; FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 30
os.makedirs(out, exist_ok=True); torch.set_num_threads(os.cpu_count())
w = wave.open(voce); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
N = int(len(x) / sr * FPS)
X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); X[(f < 180) | (f > 3500)] = 0; b = np.fft.irfft(X, len(x))  # solo la voce
r = np.array([np.sqrt(np.mean(b[max(0, int((i - .6) / FPS * sr)):int((i + .9) / FPS * sr)] ** 2) + 1e-12) for i in range(N)])
db = 20 * np.log10(r); alto = np.percentile(db, 95); a = np.clip((db - (alto - 20)) / 20, 0, 1) ** 1.3
a = np.convolve(np.pad(a, 1, "edge"), [.2, .6, .2], "valid")
np.save(out + "/bocca.npy", a)
W = LivePortraitWrapper(inference_cfg=InferenceConfig(flag_force_cpu=True, flag_use_half_precision=False))
img = cv2.cvtColor(cv2.resize(cv2.imread(src), (256, 256), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2RGB)
blink = [int(FPS * s) for s in (.9, 2.6, 2.85, 4.4, 5.6)]
solo = [int(k) for k in os.environ.get("SOLO", "").split(",") if k]
with torch.no_grad():
    I = W.prepare_source(img); inf = W.get_kp_info(I); fs = W.extract_feature_3d(I); xs = W.transform_keypoint(inf)
    t0 = time.time()
    for i in (solo or range(N)):
        t = i / FPS; e = float(np.mean(a[max(0, i - 6):i + 7]))
        pitch = inf["pitch"] + 2.2 * np.sin(2 * np.pi * .55 * t) + 3.5 * e
        yaw = inf["yaw"] + 7 * np.sin(2 * np.pi * .27 * t + .4)
        roll = inf["roll"] + 3.2 * np.sin(2 * np.pi * .36 * t)
        R = get_rotation_matrix(pitch, yaw, roll)
        xd = inf["scale"][..., None] * (inf["kp"] @ R + inf["exp"]) + inf["t"][:, None, :]
        xd = xd + W.retarget_lip(xs, torch.tensor([[.02, .02 + .42 * float(a[i])]]).float())
        c = max([max(0, 1 - abs(i - k) / 3) for k in blink])
        if c > 0: xd = xd + W.retarget_eye(xs, torch.tensor([[.33, .33, .33 * (1 - c)]]).float())
        xd = W.stitching(xs, xd)
        o = W.parse_output(W.warp_decode(fs, xs, xd)["out"])[0]
        cv2.imwrite(f"{out}/{i:04d}.jpg", cv2.cvtColor(o, cv2.COLOR_RGB2BGR), [1, 96])
        if i % 20 == 0: print(i, N, round(time.time() - t0), "s", flush=True)
