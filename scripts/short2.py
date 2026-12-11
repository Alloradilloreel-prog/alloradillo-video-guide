"""Short v2 (10/12/2026, revisione squadra: social, art director, regista, controllo qualità, lettore tipo).
- Sottotitoli a 2-4 parole, grandi, bianchi con bordo scuro, parola detta in ocra, sincronizzati parola per parola
  (tempi da Whisper sull'audio finale, testo con le grafie giuste del copione).
- Scheda in alto (icona + titolo), sottotitoli nella zona sicura centrale-bassa, linee più spesse.
- Schede ferme con dissolvenza breve (deciso 10/12 15:30: troppe scritte in movimento); si muovono solo i sottotitoli.
Uso: python scripts/short2.py spec.json piano.json parole.json audio.wav out.mp4
"""
import difflib, json, os, re, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bandiere  # bandierine: per Alloradillo SOLO accanto alla parola a rischio (regola 11/12/2026 03:20)

W, H = 1080, 1920
INK = (28, 30, 38); PAPER = (240, 232, 216); OCHRE = (196, 140, 62); HL = (236, 178, 84); GREY = (150, 145, 140)
FD = "/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/"
SERIF, ITAL = FD + "CrimsonText-SemiBold.ttf", FD + "CrimsonText-Italic.ttf"
SANS_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SANS = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F = lambda p, s: ImageFont.truetype(p, s)
# MARCHIO FISSO (deciso Andrea 11/12/2026 02:36): al posto di «ALLORADILLO» grigio, in alto al centro di
# ogni scheda e copertina, sempre nello stesso punto: icona tonda con le labbra (= immagine profilo
# YouTube/Facebook, dal logo del sito) + «Allora dillo» in Fraunces dentro un filo rosso, come il logo.
RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONA = os.path.join(RADICE, "grafica", "icona_labbra.png")
FRAUNCES = os.path.join(RADICE, "fonts", "fraunces", "Fraunces-Variable.ttf")
ROSSO = (242, 43, 12)
MARCHIO_Y = 96   # centro verticale del marchio (px su 1080x1920)


def fraunces(size, peso=400):
    f = ImageFont.truetype(FRAUNCES, size)
    try:
        vals = []
        for a in f.get_variation_axes():
            n = a["name"].decode() if isinstance(a["name"], bytes) else a["name"]
            vals.append({"Weight": peso, "Optical size": 36}.get(n, a["default"]))
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    return f


def marchio(im, y=MARCHIO_Y):
    d = ImageDraw.Draw(im)
    ic = Image.open(ICONA).convert("RGBA").resize((76, 76), Image.LANCZOS)
    f = fraunces(40); t = "Allora dillo"; tw = d.textlength(t, font=f)
    pad, gap = 16, 18
    larg = 76 + gap + tw + 2 * pad
    x = int(W / 2 - larg / 2)
    im.paste(ic, (x, y - 38), ic)
    bx0 = x + 76 + gap; bx1 = bx0 + tw + 2 * pad
    d.rectangle([bx0, y - 30, bx1, y + 30], outline=ROSSO, width=3)
    d.text(((bx0 + bx1) / 2, y + 1), t, font=f, fill=PAPER, anchor="mm")
CAP_Y, CAP_SIZE, CAP_MAXW = 1320, 66, 840
# v5 (10/12/2026, Andrea: salti più incisivi senza cambiare grafica): a ogni cambio di scheda la scheda
# entra con un breve zoom che si assesta (PUNCH = ingrandimento iniziale, PUNCH_F = fotogrammi).
PUNCH, PUNCH_F = float(os.environ.get("PUNCH", "0.08")), int(os.environ.get("PUNCH_F", "9"))


def wrap(d, testo, f, maxw):
    out, cur = [], ""
    for p in testo.split():
        t = (cur + " " + p).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: out.append(cur); cur = p
    if cur: out.append(cur)
    return out


def icona(d, nome, cx, cy):
    L = 18
    if nome == "ancora":
        d.ellipse([cx-34, cy-220, cx+34, cy-152], outline=OCHRE, width=L)
        d.line([cx, cy-152, cx, cy+100], fill=OCHRE, width=L+6)
        d.line([cx-110, cy-90, cx+110, cy-90], fill=OCHRE, width=L)
        d.arc([cx-170, cy-70, cx+170, cy+160], 20, 160, fill=OCHRE, width=L+4)
    elif nome == "canoa":
        d.polygon([(cx-290, cy), (cx+290, cy), (cx+200, cy+70), (cx-200, cy+70)], fill=OCHRE)
        d.line([cx+50, cy-190, cx-70, cy+130], fill=PAPER, width=16)
        d.ellipse([cx-110, cy+110, cx-40, cy+180], fill=PAPER)
        for i in range(3):
            y = cy + 120 + i * 40
            d.arc([cx-340, y, cx+340, y+60], 200, 340, fill=GREY, width=9)
    elif nome == "pellicola":
        d.rectangle([cx-290, cy-150, cx+290, cy+150], outline=OCHRE, width=14)
        for i in range(7):
            x = cx - 250 + i * 83
            d.rectangle([x, cy-132, x+40, cy-102], fill=OCHRE); d.rectangle([x, cy+102, x+40, cy+132], fill=OCHRE)
        d.text((cx, cy), "1957", font=F(SERIF, 140), fill=PAPER, anchor="mm")
    elif nome == "robot":
        cy += 90  # testa squadrata con antenna, occhi e bocca a griglia
        d.line([cx, cy-250, cx, cy-170], fill=OCHRE, width=L)
        d.ellipse([cx-26, cy-286, cx+26, cy-234], fill=OCHRE)
        d.rounded_rectangle([cx-170, cy-170, cx+170, cy+110], 36, outline=OCHRE, width=L)
        d.ellipse([cx-105, cy-100, cx-35, cy-30], fill=PAPER); d.ellipse([cx+35, cy-100, cx+105, cy-30], fill=PAPER)
        d.rounded_rectangle([cx-90, cy+15, cx+90, cy+60], 10, outline=OCHRE, width=10)
        for k in range(1, 4): d.line([cx-90+k*45, cy+15, cx-90+k*45, cy+60], fill=OCHRE, width=8)
        d.line([cx-215, cy-60, cx-170, cy-60], fill=OCHRE, width=L); d.line([cx+170, cy-60, cx+215, cy-60], fill=OCHRE, width=L)
    elif nome == "sipario":
        cy += 90  # teatro: arco e due tende
        d.arc([cx-300, cy-260, cx+300, cy+40], 180, 360, fill=OCHRE, width=L)
        d.line([cx-300, cy-110, cx-300, cy+150], fill=OCHRE, width=L); d.line([cx+300, cy-110, cx+300, cy+150], fill=OCHRE, width=L)
        d.polygon([(cx-280, cy-190), (cx-80, cy-190), (cx-200, cy+150), (cx-280, cy+150)], fill=(120, 40, 40))
        d.polygon([(cx+280, cy-190), (cx+80, cy-190), (cx+200, cy+150), (cx+280, cy+150)], fill=(120, 40, 40))
        d.line([cx-330, cy+150, cx+330, cy+150], fill=OCHRE, width=L)
    elif nome == "pennello":
        cy += 90
        d.line([cx-230, cy+170, cx+90, cy-150], fill=OCHRE, width=30)
        d.polygon([(cx+70, cy-170), (cx+110, cy-130), (cx+230, cy-250), (cx+200, cy-280)], fill=PAPER)
        d.ellipse([cx+170, cy-300, cx+250, cy-230], fill=(160, 60, 50))
    elif nome == "catena":
        for k in range(4):
            x = cx - 270 + k * 150
            box = [x, cy-70, x+190, cy+50] if k % 2 == 0 else [x+15, cy-45, x+175, cy+25]
            d.rounded_rectangle(box, 55, outline=OCHRE if k % 2 == 0 else PAPER, width=L)
    elif nome == "onde":
        for i in range(4):
            y = cy - 70 + i * 52
            for k in range(6):
                x = cx - 330 + k * 110
                d.arc([x, y, x + 110, y + 56], 200, 340, fill=GREY, width=10)


TESTATA = "ALLORADILLO · ARTE E VIAGGI"
BANDIERE = []  # bandiere fisse nell'angolo: SOLO per progetti Ciao Brno / Bella Cesta ("bandiere" nel progetto)
# REGOLA (Andrea 11/12/2026 03:20): per Alloradillo la bandierina serve solo dove il paese straniero non si
# capisce subito, cioè accanto alla PRIMA menzione di «cechi/ceco/ceca/ceche» (che si legge «ciechi»).
# Nel testo delle schede si scrive {cz} (o {it}) subito dopo la parola: es. "i cechi {cz} si salutano".
TOKEN = re.compile(r"\{(cz|it)\}")
RISCHIO = re.compile(r"\b(ceco|ceca|cechi|ceche)\b", re.I)


def riga(im, d, cx, y, testo, font, fill):
    """Scrive una riga centrata; i segni {cz}/{it} diventano bandierine alte quanto le minuscole."""
    pezzi = TOKEN.split(testo)
    fh = int(font.size * 0.5); fw = int(fh * 1.5); sp = d.textlength(" ", font=font)
    larg = sum(d.textlength(p, font=font) if i % 2 == 0 else fw for i, p in enumerate(pezzi))
    x = cx - larg / 2
    for i, p in enumerate(pezzi):
        if i % 2 == 0:
            d.text((x, y), p, font=font, fill=fill, anchor="lm"); x += d.textlength(p, font=font)
        else:
            k = fh / bandiere.FH
            bandiere.disegna(im, [p], x0=x / k, y0=(y - fh * 0.45) / k, scala=k)
            x += fw


def scheda(sc, path):
    im = Image.new("RGB", (W, H), INK); d = ImageDraw.Draw(im)
    if sc.get("rubrica"):  # copertina: nome della rubrica ben visibile
        marchio(im)
        fr = F(SANS_B, 46); t = sc["rubrica"].upper(); tw = d.textlength(t, font=fr)
        d.text((W // 2, 172), t, font=fr, fill=OCHRE, anchor="mm")
        d.rectangle([W//2 - tw/2, 205, W//2 + tw/2, 209], fill=OCHRE)
    else:
        marchio(im)
        sez = re.sub(r"^\s*ALLORADILLO\s*·\s*", "", TESTATA, flags=re.I)
        if sez: d.text((W // 2, 172), sez.upper(), font=F(SANS, 30), fill=GREY, anchor="mm")
    y = 800 if sc.get("icona") else 640
    if sc.get("icona"): icona(d, sc["icona"], W // 2, 420)
    fg = F(SERIF, sc.get("taglia", 170))
    righe = wrap(d, sc.get("grande", ""), fg, W - 140)
    for r in righe:
        riga(im, d, W // 2, y, r, fg, PAPER); y += int(fg.size * 1.02)
    if sc.get("piccolo"):
        y += 10; d.rectangle([W//2-50, y-30, W//2+50, y-25], fill=OCHRE)
        fp = F(ITAL, 62)
        for r in (sc["piccolo"].split("\n") if "\n" in sc["piccolo"] else wrap(d, sc["piccolo"], fp, W - 180)):
            riga(im, d, W // 2, y + 20, r, fp, OCHRE); y += 72
    if BANDIERE: bandiere.disegna(im, BANDIERE)
    im.save(path)


def norm(t):
    t = t.lower().replace("ò", "o").replace("č", "c").replace("à", "a").replace("è", "e").replace("ù", "u")
    t = re.sub(r"[^\w]", "", t)
    return {"ahoi": "ahoj", "oi": "ahoj", "aoi": "ahoj", "ahoy": "ahoj", "ciau": "cau", "sciao": "sciao", "ciapek": "capek", "iosef": "josef", "ciao": "cau", "chau": "cau"}.get(t, t)


def allinea(rif, parole):
    """rif: lista token del copione; parole: [[inizio, fine, parola]] da Whisper -> [(token, inizio, fine)]"""
    a = [norm(t) for t in rif]; b = [norm(p[2]) for p in parole]
    tempi = [None] * len(rif)
    for blk in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(blk.size):
            tempi[blk.a + k] = (parole[blk.b + k][0], parole[blk.b + k][1])
    # riempi i buchi interpolando
    noti = [i for i, t in enumerate(tempi) if t]
    for i in range(len(tempi)):
        if tempi[i]: continue
        prima = max([j for j in noti if j < i], default=None); dopo = min([j for j in noti if j > i], default=None)
        s = tempi[prima][1] if prima is not None else 0.0
        e = tempi[dopo][0] if dopo is not None else s + 0.4 * (i - (prima or 0))
        n = (dopo if dopo is not None else i + 1) - (prima if prima is not None else -1)
        k = i - (prima if prima is not None else -1)
        tempi[i] = (s + (e - s) * (k - 1) / max(n - 1, 1), s + (e - s) * k / max(n - 1, 1))
    return [(t, s, e) for t, (s, e) in zip(rif, tempi)]


DEBOLI = {"e", "di", "a", "da", "in", "con", "su", "per", "tra", "fra", "un", "una", "uno", "il", "lo", "la", "i",
          "gli", "le", "che", "del", "della", "dei", "dal", "dall'", "nel", "al", "si", "ci", "non", "come", "sono"}


def blocchi(tok):
    """2-4 parole su una riga; mai chiudere un blocco con una parola debole (di, un, che...)."""
    out, cur = [], []
    for i, t in enumerate(tok):
        cur.append(t)
        testo = " ".join(x[0] for x in cur)
        prossima = tok[i + 1][0] if i + 1 < len(tok) else ""
        fine_frase = re.search(r"[.,!?:;»]$", t[0])
        debole = t[0].lower().strip("«»") in DEBOLI
        if fine_frase or (not debole and (len(cur) >= 3 or len(testo) + 1 + len(prossima) > 19)) or len(cur) >= 5:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def sottotitolo(blocco, attiva, path):
    """Riquadro morbido scuro semitrasparente con filo ocra; testo bianco, parola detta in ocra."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(SANS_B, CAP_SIZE)
    parole = [t[0] for t in blocco]
    righe, cur = [], []
    for i, p in enumerate(parole):
        if cur and d.textlength(" ".join(parole[j] for j in cur + [i]), font=f) > CAP_MAXW:
            righe.append(cur); cur = []
        cur.append(i)
    righe.append(cur)
    passo = int(CAP_SIZE * 1.25)
    larg = max(d.textlength(" ".join(parole[i] for i in r), font=f) for r in righe)
    alt = passo * len(righe)
    y0 = CAP_Y - alt / 2
    d.rounded_rectangle([W/2 - larg/2 - 34, y0 - 18, W/2 + larg/2 + 34, y0 + alt + 10], 30,
                        fill=(20, 22, 28, 200), outline=(196, 140, 62, 150), width=3)
    y = y0 + passo / 2 - 4
    for r in righe:
        testo = " ".join(parole[i] for i in r); x = W / 2 - d.textlength(testo, font=f) / 2
        for i in r:
            col = HL if i == attiva else (246, 242, 234)
            d.text((x + 2, y + 3), parole[i], font=f, fill=(0, 0, 0, 120), anchor="lm")
            d.text((x, y), parole[i], font=f, fill=col, anchor="lm")
            x += d.textlength(parole[i] + " ", font=f)
        y += passo
    im.save(path)


def main(spec_p, piano_p, parole_p, audio, out):
    global TESTATA, BANDIERE
    spec = json.load(open(spec_p, encoding="utf-8")); piano = json.load(open(piano_p))
    TESTATA = spec.get("testata", TESTATA)
    BANDIERE = spec.get("bandiere", [])
    # controllo: la prima scheda che nomina «cechi/ceco/ceca» deve avere la bandierina {cz} accanto
    for sc in spec["scene"]:
        t = " ".join(str(sc.get(k, "")) for k in ("grande", "piccolo"))
        if RISCHIO.search(t):
            if not re.search(RISCHIO.pattern + r"\s*\{cz\}", t, re.I):
                sys.exit("ERRORE (regola 11/12/2026 03:20): alla prima menzione di «cechi/ceco/ceca» "
                         "scrivi {cz} subito dopo la parola (si legge «ciechi»): " + t)
            break
    tmp = tempfile.mkdtemp()
    # scene espanse come in short_chiusura (la chiusura vera occupa più voci del piano)
    sch = []
    for sc in spec["scene"]:
        n = len(spec["chiusura"]["sottotitoli"]) if sc["righe"] == "chiusura_vera" else 1
        sch += [sc] * n
    assert len(sch) == len(piano), (len(sch), len(piano))
    totale = piano[-1]["fine"]
    # sfondo: una clip con zoom lento per scena
    clips = []
    for i, (sc, p) in enumerate(zip(sch, piano)):
        png = os.path.join(tmp, f"c{i:02d}.png"); scheda(sc, png)
        d = p["fine"] - p["inizio"]; nf = max(int(round(d * 30)), 1)
        clip = os.path.join(tmp, f"c{i:02d}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", png, "-frames:v", str(nf),
                        "-vf", ("fps=30," + (f"zoompan=z='1+{PUNCH}*pow(max(0\\,1-on/{PUNCH_F})\\,2)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps=30,"
                                if i > 0 and PUNCH > 0 else "") + "fade=t=in:st=0:d=0.12:color=0x1C1E26,format=yuv420p"),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", clip], check=True)
        clips.append(clip)
    lst = os.path.join(tmp, "clip.txt")
    open(lst, "w").write("".join(f"file '{c}'\n" for c in clips))
    sfondo = os.path.join(tmp, "sfondo.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", sfondo], check=True)
    # sottotitoli parola per parola
    rif = " ".join(spec["testo_detto"]).split()
    parole = [w for s in json.load(open(parole_p, encoding="utf-8")) for w in s["parole"]]
    tok = allinea(rif, parole)
    stati = []  # (png, inizio, fine)
    bl = blocchi(tok)
    for bi, b in enumerate(bl):
        fine_blocco = bl[bi + 1][0][1] if bi + 1 < len(bl) else min(b[-1][2] + 0.8, totale)
        if fine_blocco - b[-1][2] > 0.9: fine_blocco = b[-1][2] + 0.5
        for wi, (t, s, e) in enumerate(b):
            fine = b[wi + 1][1] if wi + 1 < len(b) else fine_blocco
            png = os.path.join(tmp, f"s{len(stati):04d}.png"); sottotitolo(b, wi, png)
            stati.append((png, s, fine))
    vuoto = os.path.join(tmp, "vuoto.png"); Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(vuoto)
    lst2 = os.path.join(tmp, "sub.txt"); t = 0.0
    with open(lst2, "w") as f:
        for png, s, e in stati:
            if s > t + 0.01: f.write(f"file '{vuoto}'\nduration {s - t:.3f}\n")
            f.write(f"file '{png}'\nduration {max(e - s, 0.04):.3f}\n"); t = max(e, s + 0.04)
        f.write(f"file '{vuoto}'\nduration {max(totale - t, 0.1):.3f}\nfile '{vuoto}'\n")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sfondo, "-f", "concat", "-safe", "0", "-i", lst2, "-i", audio,
                    "-filter_complex", "[1]fps=30,format=rgba[s];[0][s]overlay=0:0:format=auto,format=yuv420p[v]",
                    "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    print(out, round(totale, 1), "s")


if __name__ == "__main__":
    main(*sys.argv[1:6])
