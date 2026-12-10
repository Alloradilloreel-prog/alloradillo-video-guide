"""Monta uno Short verticale 1080x1920 da: scene JSON + voce (ramo uscite) + firma vera.

Uso: python scripts/short.py progetti/short_ahoj.json uscite/short_ahoj voce/firma_ahoj_ciao.wav out.mp4

Ogni scena ha: "righe" (indici delle righe del copione che copre, o "firma"), "grande", "piccolo",
"icona" (facoltativa). La durata della scena = durata audio delle sue righe (tempi.json).
Sotto ogni scena: sottotitolo con il testo detto (grafie vere da "sottotitoli" se date).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
INK = (28, 30, 38); PAPER = (240, 232, 216); OCHRE = (196, 140, 62); GREY = (150, 145, 140)
FD = "/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/"
SERIF = os.environ.get("FONT_SERIF", FD + "CrimsonText-SemiBold.ttf")
ITAL = os.environ.get("FONT_ITAL", FD + "CrimsonText-Italic.ttf")
SANS = os.environ.get("FONT_SANS", "/usr/share/fonts/opentype/inter/Inter-Medium.otf")


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, testo, f, maxw):
    righe, cur = [], ""
    for p in testo.split():
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: righe.append(cur); cur = p
    if cur: righe.append(cur)
    return righe


def icona(d, nome, cx, cy):
    if nome == "ancora":
        d.ellipse([cx-28, cy-190, cx+28, cy-134], outline=OCHRE, width=12)
        d.line([cx, cy-134, cx, cy+90], fill=OCHRE, width=16)
        d.line([cx-90, cy-80, cx+90, cy-80], fill=OCHRE, width=14)
        d.arc([cx-140, cy-60, cx+140, cy+140], 20, 160, fill=OCHRE, width=16)
    elif nome == "canoa":
        d.polygon([(cx-260, cy), (cx+260, cy), (cx+180, cy+60), (cx-180, cy+60)], fill=OCHRE)
        d.line([cx+40, cy-170, cx-60, cy+120], fill=PAPER, width=12)
        d.ellipse([cx-90, cy+100, cx-30, cy+160], fill=PAPER)
        for i in range(3):
            y = cy + 110 + i * 34
            d.arc([cx-320, y, cx+320, y+50], 200, 340, fill=GREY, width=5)
    elif nome == "pellicola":
        d.rectangle([cx-260, cy-130, cx+260, cy+130], outline=OCHRE, width=10)
        for i in range(7):
            x = cx - 225 + i * 75
            d.rectangle([x, cy-115, x+36, cy-90], fill=OCHRE); d.rectangle([x, cy+90, x+36, cy+115], fill=OCHRE)
        d.text((cx, cy), "1957", font=font(SERIF, 120), fill=PAPER, anchor="mm")
    elif nome == "onde":
        for i in range(4):
            y = cy - 60 + i * 45
            for k in range(6):
                x = cx - 300 + k * 100
                d.arc([x, y, x + 100, y + 50], 200, 340, fill=GREY, width=6)


def scena(sc, sottotitolo, path):
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    if sc.get("icona"): icona(d, sc["icona"], W // 2, 520)
    y = 820
    fg = font(SERIF, sc.get("taglia", 170))
    for r in wrap(d, sc.get("grande", ""), fg, W - 140):
        d.text((W // 2, y), r, font=fg, fill=PAPER, anchor="mm"); y += int(fg.size * 1.05)
    if sc.get("piccolo"):
        y += 30; d.rectangle([W//2-50, y-20, W//2+50, y-16], fill=OCHRE); y += 30
        fp = font(ITAL, 64)
        for r in wrap(d, sc["piccolo"], fp, W - 180):
            d.text((W // 2, y), r, font=fp, fill=OCHRE, anchor="mm"); y += 76
    # sottotitolo (zona sicura Shorts: sopra i 380 px finali)
    fs = font(SANS, 46); righe = wrap(d, sottotitolo, fs, W - 160)[:3]
    ys = 1430 - len(righe) * 60
    for r in righe:
        tw = d.textlength(r, font=fs)
        d.rounded_rectangle([W/2 - tw/2 - 18, ys - 34, W/2 + tw/2 + 18, ys + 30], 12, fill=(0, 0, 0))
        d.text((W // 2, ys), r, font=fs, fill=PAPER, anchor="mm"); ys += 66
    fpie = font(SANS, 30)
    d.text((W // 2, 150), "ALLORADILLO · ARTE E VIAGGI", font=fpie, fill=GREY, anchor="mm")
    im.save(path)


def main(spec_p, voce_dir, firma, out):
    spec = json.load(open(spec_p, encoding="utf-8"))
    tempi = {t["riga"]: t for t in json.load(open(os.path.join(voce_dir, "tempi.json"), encoding="utf-8"))}
    sub = {int(k): v for k, v in spec.get("sottotitoli", {}).items()}
    dur_firma = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                               "-of", "csv=p=0", firma]).decode())
    tmp = tempfile.mkdtemp()
    voce = os.path.join(voce_dir, "voce.flac")
    # audio: firma + 0.25 s + voce + 0.4 s + firma
    audio = os.path.join(tmp, "audio.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", firma, "-i", voce, "-filter_complex",
                    "[0]aresample=48000,aformat=channel_layouts=mono[a0];[1]aresample=48000,aformat=channel_layouts=mono,adelay=250[a1];"
                    "[0]aresample=48000,aformat=channel_layouts=mono,adelay=400[a2];"
                    "[a0][a1][a2]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,apad=pad_dur=1.2[a]", "-map", "[a]", audio], check=True)
    voce_start = dur_firma + 0.25
    lista, files = [], []
    for i, sc in enumerate(spec["scene"]):
        if sc["righe"] == "firma_inizio":
            durata, testo = voce_start, "Ahoj, ciao!"
        elif sc["righe"] == "firma_fine":
            durata, testo = 0.4 + dur_firma + 1.2, "Ahoj, ciao!"
        else:
            rr = sc["righe"]
            a, b = tempi[rr[0]]["inizio"], tempi[rr[-1]]["fine"]
            succ = [t["inizio"] for k, t in tempi.items() if k > rr[-1]]
            fine = succ[0] if succ else b + 0.18
            durata = fine - a
            testo = " ".join(sub.get(r, tempi[r]["testo"]) for r in rr)
        p = os.path.join(tmp, f"s{i:02d}.png"); scena(sc, testo, p)
        files.append(p); lista.append(durata)
    # concat con durate esatte
    conc = os.path.join(tmp, "lista.txt")
    with open(conc, "w") as f:
        for p, du in zip(files, lista): f.write(f"file '{p}'\nduration {du:.3f}\n")
        f.write(f"file '{files[-1]}'\n")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", conc, "-i", audio,
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    print(out, sum(lista), "s")


if __name__ == "__main__":
    main(*sys.argv[1:5])
