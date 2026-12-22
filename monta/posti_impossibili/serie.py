"""Serie «Posti impossibili» – pezzi comuni (22/12/2026). Usa ../motore_short."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'motore_short'))
from personaggi import *
from base import *
import base
VOCI = os.environ.get('VOCI', '/home/claude/lav/v'); BRANI = os.environ.get('BRANI', '/home/claude/reel-alloradillo/brani_yt')
class Racconto(Voce):
    """righe: [(file, [(inizio, fine, testo), ...]), ...]; ogni frase ha i suoi tempi veri: sottotitoli precisi."""
    def __init__(s, righe, v=1.08, gap=.24, coda=.55):
        s.righe = righe; s.v = v
        Voce.__init__(s, [(f, fr[0][0], fr[-1][1], ' '.join(x[2] for x in fr), gap, v) for f, fr in righe], coda=coda)
    def T(s, i, j=0, q=0.):
        """istante nel video della frase j della riga i (q = quota dentro la frase)"""
        fr = s.righe[i][1]; a, b, _ = fr[j]; return s.seg[i][0] + (lerp(a, b, q) - fr[0][0]) / s.v
    def gruppi(s, corto=17):
        g = []
        for i, (f, fr) in enumerate(s.righe):
            for a, b, tx in fr:
                gr, cur = [], []
                for w in tx.split():
                    cur.append(w)
                    if len(' '.join(cur)) >= corto or w[-1] in ',?!:…': gr.append(' '.join(cur)); cur = []
                if cur:
                    if gr and len(' '.join(cur)) < 6: gr[-1] += ' ' + ' '.join(cur)
                    else: gr.append(' '.join(cur))
                pes = [len(x) + 2 for x in gr]; k = s.seg[i][0] + (a - fr[0][0]) / s.v; d = (b - a) / s.v
                for x, q in zip(gr, pes):
                    e = k + d * q / sum(pes); g.append([k, e, x]); k = e
        for n in range(len(g) - 1):
            if g[n + 1][0] - g[n][1] < .6: g[n][1] = g[n + 1][0] - (.13 if any(abs(g[n + 1][0] - z[0]) < .001 for z in s.seg) else 0)
        return g
def _piatta(c, k, w, h):
    def r(x, y, a, b, q): col(c, q); c.rectangle(x, y, a, b); c.fill()
    if k == 'fr': [r(i * w / 3, 0, w / 3 + 1, h, q) for i, q in enumerate(('#2546a0', '#ffffff', '#e23a45'))]
    if k == 'be': [r(i * w / 3, 0, w / 3 + 1, h, q) for i, q in enumerate(('#1a1a1a', '#f7cf3c', '#e0333f'))]
    if k == 'es': r(0, 0, w, h, '#c8222f'); r(0, h * .25, w, h * .5, '#f8c630')
    if k == 'se': r(0, 0, w, h, '#1f6ab0'); r(w * .3, 0, w * .13, h, '#fdcb2e'); r(0, h * .4, w, h * .2, '#fdcb2e')
    if k == 'fi': r(0, 0, w, h, '#ffffff'); r(w * .28, 0, w * .17, h, '#1f4e9c'); r(0, h * .36, w, h * .28, '#1f4e9c')
def bandiera(c, x, y, w, h, k, t, onda=7):
    n = 16; o = lambda u: onda * u * math.sin(t * 5 - u * 5)
    for i in range(n):
        c.save(); c.translate(x, y + o((i + .5) / n)); c.rectangle(i * w / n - .5, -2, w / n + 1.2, h + 4); c.clip(); _piatta(c, k, w, h); c.restore()
    c.move_to(x, y)
    for i in range(n + 1): c.line_to(x + i * w / n, y + o(i / n))
    for i in range(n, -1, -1): c.line_to(x + i * w / n, y + h + o(i / n))
    c.close_path(); st(c, 6)
def asta(c, x, y, h, k, t, su=1., w=170, fh=112):
    c.move_to(x, y); c.line_to(x, y - h); st(c, 16); c.move_to(x, y); c.line_to(x, y - h); st(c, 8, '#e8e2d2'); c.arc(x, y - h - 8, 11, 0, 7); col(c, '#f7c948'); c.fill_preserve(); st(c, 5)
    if k: bandiera(c, x + 6, y - lerp(fh + 16, h, su), w, fh, k, t)
def persona(c, x, piedi, s, t, vest, br=(0, 0), pelle=SK, spec=1, **k):
    c.save(); c.translate(x, piedi - 640 * s); c.scale(s * spec, s); corpo(c, pelle, vest, br); c.translate(0, -150 + 4 * math.sin(t * 3)); testa(c, pelle, t, **k); c.restore()
def sulla_testa(c, x, piedi, s, f, spec=1, t=0):
    c.save(); c.translate(x, piedi - 640 * s); c.scale(s * spec, s); c.translate(0, -150 + 4 * math.sin(t * 3)); f(c); c.restore()
def corona(c, s=1.):
    c.save(); c.scale(s, s); c.move_to(-92, 0); c.line_to(-108, -92); c.line_to(-52, -44); c.line_to(0, -116); c.line_to(52, -44); c.line_to(108, -92); c.line_to(92, 0); c.close_path(); col(c, '#f7c948'); c.fill_preserve(); st(c, 9)
    for x, y in ((-108, -98), (0, -124), (108, -98)): c.arc(x, y, 13, 0, 7); col(c, '#e23a45'); c.fill_preserve(); st(c, 6)
    for x in (-48, 0, 48): c.arc(x, -20, 9, 0, 7); col(c, '#2f9e8f'); c.fill()
    c.restore()
def cartello(c, x, y, l1, l2, p=1., k='#fff6df', kt=INK, w=330, h=190, palo=0):
    if p <= 0: return
    c.save(); c.translate(x, y); 
    if palo: c.rectangle(-11, h / 2 - 4, 22, palo); col(c, '#8a5a33'); c.fill_preserve(); st(c, 7)
    c.scale(p, p); rr(c, -w / 2, -h / 2, w, h, 22); col(c, k); c.fill_preserve(); st(c, 9)
    txt(c, l1, 0, -h / 2 + 62, 40, kt); txt(c, l2, 0, h / 2 - 28, 92, kt); c.restore()
def grad(c, y0, y1, ks, x=-2500, w=6000):
    g = C.LinearGradient(0, y0, 0, y1)
    for i, k in enumerate(ks): g.add_color_stop_rgb(i / (len(ks) - 1), *rgb(k))
    c.rectangle(x, y0 - 2500 if y0 < 100 else y0, w, y1 - y0 + (2500 if y0 < 100 else 0)); c.set_source(g); c.fill()
def onde(c, t, y0, y1, k='#ffffff', a=.28, passo=74):
    n = int((y1 - y0) / passo)
    for j in range(n):
        y = y0 + 30 + j * passo
        for i in range(-1, 6):
            x = i * 230 + (j % 2) * 115 + 40 * math.sin(t * .9 + j) ; c.move_to(x, y); c.curve_to(x + 22, y - 14, x + 44, y - 14, x + 62, y); c.curve_to(x + 80, y - 14, x + 102, y - 14, x + 124, y)
            col(c, k, a); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def tratti(c, pts, p=1., w=20, k='#ffffff'):
    """confine a trattini lungo una linea di punti"""
    L = [0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    for lw, q in ((w + 12, INK), (w, k)):
        c.move_to(*pts[0]); [c.line_to(*z) for z in pts[1:]]
        c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); d = w * 2.0; c.set_dash([.1 if 0 else d * .55, d * 1.15]); 
        if p < 1: c.set_dash([L[-1] * max(p, .001), L[-1] * 2])
        col(c, q); c.set_line_width(lw); c.stroke(); c.set_dash([])
def entra(c, e, cx=540, cy=900, q=.07):
    z = 1 + q * (1 - out(e / .4)); c.translate(cx, cy); c.scale(z, z); c.translate(-cx, -cy)
def poof(c, x, y, u, r=120, k='#ffffff'):
    if 0 < u < 1:
        for i in range(9): a = i * .7; c.arc(x + math.cos(a) * r * out(u), y + math.sin(a) * r * out(u), 40 * (1 - u) + 4, 0, 7); col(c, k, 1 - u * .6); c.fill()
def monta(nome, draw, vo, eff, brano, ss, tempi, ks, gmus=.22):
    G = vo.gruppi()
    def tutto(c, t, W, H):
        c.save(); draw(c, t); c.restore()
        (firma(c, W, 60, 200) if t >= vo.seg[1][0] else None); captions(c, G, t, 520, 1455, 76, 900, '#ffe08a', ks)
    print(nome, round(vo.dur, 2), [round(s[0], 2) for s in vo.seg])
    if sys.argv[1] == 's':
        T = tempi if len(sys.argv) < 3 else [float(x) for x in sys.argv[2:]]
        for n in range(0, len(T), 6): stills(tutto, T[n:n + 6], 1080, 1920, f'/home/claude/lav/{nome}_{n // 6}.jpg', .3)
    else:
        o = f'/home/claude/lav/{nome}.wav'; mix(vo, eff, f'{BRANI}/{brano}.mp3', ss, o, gmus); render(tutto, vo.dur, 1080, 1920, f'/home/claude/lav/{nome}_v.mp4', o)
        mix(vo, eff, f'{BRANI}/{brano}.mp3', ss, o, 0.); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'/home/claude/lav/{nome}_v.mp4', '-i', o, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', f'/home/claude/lav/{nome}_sm.mp4'], check=True)
