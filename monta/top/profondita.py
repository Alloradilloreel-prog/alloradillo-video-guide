"""Mappa di profondità con Depth Anything V2 Small (licenza Apache-2.0), su CPU.
Uso: python3 profondita.py IMMAGINE USCITA.png   (chiaro = vicino)"""
import sys
import numpy as np
from PIL import Image
from transformers import pipeline

src, out = sys.argv[1:3]
pipe = pipeline("depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=-1)
im = Image.open(src).convert("RGB")
d = np.array(pipe(im)["predicted_depth"].squeeze(), dtype=np.float32)
d = (d - d.min()) / max(1e-6, d.max() - d.min())
Image.fromarray((d * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC).save(out)
print("profondità", out, im.size)
