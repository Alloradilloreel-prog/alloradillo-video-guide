"""Camera 3D (livello TOP, Fabbrica video 21/12/2026): da un'immagine piatta a una ripresa con profondità.
Uso: python3 parallasse.py IMMAGINE PROFONDITA.png USCITA.mp4 [secondi] [movimento]
PROFONDITA.png: mappa in grigi (chiaro = vicino), da Depth Anything V2 (profondita.py).
movimento: 'avanti' (carrello in avanti) | 'lato' (carrello laterale) | 'entrambi'. Formato 1080x1920 (reel).
"""
import sys, subprocess
import numpy as np, cv2

img_p, dep_p, out = sys.argv[1:4]
SEC = float(sys.argv[4]) if len(sys.argv) > 4 else 4.0
MOV = sys.argv[5] if len(sys.argv) > 5 else "entrambi"
W, H, FPS = 1080, 1920, 30

img = cv2.imread(img_p)
dep = cv2.imread(dep_p, cv2.IMREAD_GRAYSCALE).astype(np.float32) / 255.0
dep = cv2.resize(dep, (img.shape[1], img.shape[0]))
dep = cv2.GaussianBlur(dep, (0, 0), 6)  # bordi morbidi: meno strappi

# ritaglio verticale 9:16 al centro, con margine per il movimento
h, w = img.shape[:2]
cw = min(w, int(h * W / H))
x0 = (w - cw) // 2
img, dep = img[:, x0:x0 + cw], dep[:, x0:x0 + cw]
scala = H / h * 1.12  # 12% di margine
img = cv2.resize(img, None, fx=scala, fy=scala, interpolation=cv2.INTER_CUBIC)
dep = cv2.resize(dep, (img.shape[1], img.shape[0]))
ih, iw = img.shape[:2]
cx, cy = iw / 2, ih / 2
gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
gx += (iw - W) / 2; gy += (ih - H) / 2

p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                      "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                      "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
N = int(SEC * FPS)
d_s = cv2.resize(dep, (iw, ih))
for i in range(N):
    t = i / max(1, N - 1)
    t = t * t * (3 - 2 * t)  # partenza e arrivo dolci
    zoom = 0.07 * t if MOV in ("avanti", "entrambi") else 0.0
    lato = (t - 0.5) * 60.0 if MOV in ("lato", "entrambi") else 0.0
    # due passate: stima della profondità nel punto di arrivo, poi mappa inversa
    mx, my = gx.copy(), gy.copy()
    for _ in range(2):
        d = cv2.remap(d_s, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        f = 1.0 + zoom * (0.4 + d)          # i piani vicini crescono di più
        mx = cx + (gx - cx) / f - lato * (d - 0.5)
        my = cy + (gy - cy) / f
    fr = cv2.remap(img, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
print("fatto", out, N, "fotogrammi")
