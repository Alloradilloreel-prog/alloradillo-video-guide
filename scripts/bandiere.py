"""Bandierine «paese» nell'angolo dei video e delle copertine (regola Andrea 11/12/2026).
Etichetta geografica, non simbolo: piatte, piccole, sempre nello stesso angolo (in alto a sinistra),
sotto la barra dei comandi di Shorts/Reels. Uso: disegna(im, ["cz", "it"]) oppure da riga di comando
  python bandiere.py cz,it out.png   -> PNG trasparente 1080x1920 da sovrapporre con ffmpeg.
"""
import sys
from PIL import Image, ImageDraw

W, H = 1080, 1920
FW, FH, GAP, X0, Y0, R = 96, 64, 16, 60, 236, 7   # misure in px sul formato 1080x1920

def _cz(w, h):
    im = Image.new("RGB", (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, h // 2, w, h], fill=(215, 20, 26))
    d.polygon([(0, 0), (w // 2, h // 2), (0, h)], fill=(17, 69, 126))
    return im

def _it(w, h):
    im = Image.new("RGB", (w, h), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w // 3, h], fill=(0, 146, 70))
    d.rectangle([2 * w // 3, 0, w, h], fill=(206, 43, 55))
    return im

FLAG = {"cz": _cz, "it": _it}

def disegna(im, codici, x0=X0, y0=Y0, scala=1.0):
    """Disegna le bandierine su un'immagine PIL (RGB o RGBA) di qualsiasi formato."""
    k = scala * im.width / W
    fw, fh, gap, r = int(FW * k), int(FH * k), int(GAP * k), max(int(R * k), 2)
    x, y = int(x0 * k), int(y0 * k)
    for c in codici:
        f = FLAG[c](fw * 4, fh * 4).resize((fw, fh), Image.LANCZOS)
        m = Image.new("L", (fw * 4, fh * 4), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, fw * 4 - 1, fh * 4 - 1], radius=r * 4, fill=255)
        m = m.resize((fw, fh), Image.LANCZOS)
        # filo chiaro sottile attorno, leggibile su fondo scuro e chiaro
        # colore del filo scelto dallo sfondo: chiaro su fondo scuro, grigio su fondo chiaro (carta)
        px = im.convert("RGB").getpixel((max(x - 6, 0), max(y - 6, 0)))
        filo = (120, 112, 100, 170) if sum(px) / 3 > 140 else (240, 232, 216, 200)
        bordo = Image.new("RGBA", (fw + 4, fh + 4), (0, 0, 0, 0))
        ImageDraw.Draw(bordo).rounded_rectangle([0, 0, fw + 3, fh + 3], radius=r + 2, fill=filo)
        im.paste(bordo, (x - 2, y - 2), bordo)
        im.paste(f, (x, y), m)
        x += fw + gap
    return im

def overlay(codici, out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); disegna(im, codici); im.save(out)

if __name__ == "__main__":
    overlay(sys.argv[1].split(","), sys.argv[2])
