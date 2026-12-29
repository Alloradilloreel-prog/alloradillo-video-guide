"""Short «Parole in viaggio» – DOLLARO (Fabbrica video, giro 21, 28/12/2026; v5 giro 22: «$» in apertura, moneta grande 7-22 s, chiusa senza rotte). Copione v6 (cieca 8, Q-01 8,5)
in agenti-gemini/rubriche/fabbrica_video/short_dollaro_v6.md. Voce Zephyr: ramo voci-short_dollaro (cartella VOCE).
Disegni nostri (mappa world-atlas, dominio pubblico Natural Earth; moneta inventata, nessuna foto).
Uso: VOCE=/percorso/voci ATL=/percorso/countries-50m.json python3 dollaro.py s|r"""
import sys, os, json, math
_H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_H, '..', 'motore_short'))
from base import *
from allinea import Parlato
VOCE = os.environ.get('VOCE', '/home/claude/lav/voce_mix')  # prese B (voci-short_dollaro_b) r0-r2, r4, r5 + B r3 0-2,0 s (b3) + A narr 31,0-37,4 s (a3)
vo = Parlato(VOCE, [
 ('r0', ["La parola dollaro|non è americana.", "Viene da una cittadina|di montagna|della Boemia,|oggi Repubblica Ceca."]),
 ('r1', ["Lì, più di|cinquecento anni fa,", "tra le miniere d'argento|della sua valle,", "i conti Schlick|coniano|una moneta nuova."]),
 ('r2', ["Quella cittadina,|in tedesco,|si chiamava Joachimsthal:", "valle di Gioacchino.", "La moneta?", "Joachimsthaler.", "Troppo lungo:|diventa taler."]),
 ('b3', ["La moneta|gira l'Europa."]),
 ('a3', ["Taler|diventa daler,", "e a metà Cinquecento|arriva in inglese:", "dollar."]),
 ('r4', ["Nel 1792|gli Stati Uniti", "scelgono quel nome|per la loro|moneta ufficiale:", "il dollaro."]),
 ('r5', ["Ogni volta|che dici dollaro,", "nomini una valle|della Boemia.", "E caffè?", "E pigiama?", "Il loro viaggio,|tappa per tappa,", "è sulla mappa|di alloradillo.com"])],
 v=1.08, gap=.16, coda=.7)
def I(n): return vo.I(n if n <= 3 else n + 1)
def T(n, j=0, g=0):
    if n == 3: return vo.T(3, 0, g) if j == 0 else vo.T(4, j - 1, g)
    return vo.T(n if n < 3 else n + 1, j, g)
G = vo.gruppi(); FIN = vo.dur
SEA, LAND, BORD, INK = '#10213f', '#33486e', '#10213f', '#0b1426'
ARG, ORO, CZ, US, GB = '#d7dde6', '#ffd98a', '#e2464f', '#35b98a', '#f28c3a'
# ---- mappa (stessa costruzione di esempi/te.py)
A = json.load(open(os.environ.get('ATL', '/home/claude/atl/package/countries-50m.json'))); sx, sy = A['transform']['scale']; tx, ty = A['transform']['translate']; ARC = []
for a in A['arcs']:
    x = y = 0; r = []
    for d in a: x += d[0]; y += d[1]; r.append((x * sx + tx, y * sy + ty))
    ARC.append(r)
def pr(lo, la):
    la = max(-60, min(84, la)); return lo, -math.degrees(1.25 * math.log(math.tan(math.pi / 4 + .4 * math.radians(la))))
def ring(ids):
    r = []
    for i in ids:
        q = ARC[i] if i >= 0 else ARC[~i][::-1]; r += q[1:] if r else q
    return r
PA = {}
for g in A['objects']['countries']['geometries']:
    n = g['properties']['name']; P = g['arcs'] if g['type'] == 'MultiPolygon' else [g['arcs']]
    for poly in P:
        pts = [pr(*p) for p in ring(poly[0])]; xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        if max(xs) - min(xs) > 300: continue
        ar = (max(xs) - min(xs)) * (max(ys) - min(ys))
        if ar < .05 or n == 'Antarctica': continue
        o = [pts[0]]; tol = .03 if ar < 900 else .1
        for p in pts[1:]:
            if abs(p[0] - o[-1][0]) + abs(p[1] - o[-1][1]) > tol: o.append(p)
        PA.setdefault(n, []).append((o, min(xs), min(ys), max(xs), max(ys)))
JA = pr(12.91, 50.37)            # Jáchymov
LON = pr(-0.13, 51.5); NY = pr(-74, 40.7); WA = pr(-77, 38.9)
def curva(ps, n=30):
    q = [pr(*p) for p in ps]; q = [q[0]] + q + [q[-1]]; r = []
    for i in range(1, len(q) - 2):
        for j in range(n):
            u = j / n; a, b, d, e = q[i - 1:i + 3]; r.append(tuple(.5 * (2 * b[k] + (d[k] - a[k]) * u + (2 * a[k] - 5 * b[k] + 4 * d[k] - e[k]) * u * u + (3 * b[k] - a[k] - 3 * d[k] + e[k]) * u ** 3) for k in (0, 1)))
    r.append(q[-1]); return r
# la moneta gira l'Europa (rotte dimostrative, non commerciali precise: il copione dice solo «gira l'Europa»)
GIRI = [curva([(12.91, 50.37), (14.8, 49.4), (16.4, 48.2)]), curva([(12.91, 50.37), (11.6, 49.2), (10.9, 48.4)]), curva([(12.91, 50.37), (15, 53), (18.6, 54.4)]),
        curva([(12.91, 50.37), (8.5, 51.5), (4.9, 52.4)])]
MANICA = curva([(10.5, 51.3), (5, 51.9), (1.5, 51.8), (-0.13, 51.5)])  # dalla Germania (Q-01: non dall'Olanda)
OCEANO = curva([(2, 47.5), (-8, 46.5), (-30, 44), (-55, 41.5), (-74, 40.7)])  # dall'Europa occidentale in generale: né da Jáchymov (Q-01 giro 22) né dal Regno Unito (Q-01 giro 21)
CAFFE = curva([(44.2, 15.3), (39, 27), (32, 37), (29, 41), (20, 42), (12.3, 45.4)]); PIG1 = curva([(77.2, 28.6), (66, 23), (52, 25), (34, 31.5), (18, 34.5), (2, 37.5), (-9, 40), (-6, 47.5), (-0.13, 51.5)])  # illustrazione: India → Londra per mare (Q-01 v3: non sopra la Boemia); PIG2 = curva([(-0.13, 51.5), (3, 47.5), (8, 45.5), (12.5, 44.5)])  # pigiama: hindi/urdu pāy-jāma → inglese pyjamas → italiano (Q-01 giro 21)
PIG2 = curva([(-0.13, 51.5), (3, 47.5), (8, 45.5), (12.5, 44.5)])
def L(a, b, q):
    q = ease(q); z = math.exp(lerp(math.log(a[2]), math.log(b[2]), q)); return lerp(a[0], b[0], q), lerp(a[1], b[1], q), z
# inquadrature (lon, y-mappa, zoom)
MONDO = (-30, -50, 7.0); EUR = (9, -56.5, 17); BOH = (13.9, -55.4, 62); EUR2 = (6, -56.5, 26); ATL = (-36, -50, 7.6)
def blk(t):
    i = 0
    for j in range(6):
        if t >= I(j) - .05: i = j
    a = I(i); b = I(i + 1) if i < 5 else FIN; return i, t - a, b - a
def camera(t):
    i, e, d = blk(t)
    if i == 0:
        s = T(0, 1)
        if t < s: return L((-80, -50, 7.5), MONDO, (t) / max(.1, s))
        return L(MONDO, EUR, (t - s) / 1.4) if t < s + 1.4 else L(EUR, BOH, (t - s - 1.4) / 1.6)
    if i == 1: return L(BOH, (13.0, -55.25, 110), e / d)
    if i == 2: return L((13.0, -55.25, 110), BOH, e / 1.2)
    if i == 3: return L(BOH, EUR2, e / 1.3)
    if i == 4: return L(EUR2, ATL, e / 1.6)
    return L(ATL, EUR, e / 1.4) if e < 1.4 else L(EUR, (12, -56.8, 21), (e - 1.4) / max(.1, d - 1.4))
def acceso(k, t):
    i, e, d = blk(t)
    if k == 'Czechia':  # pieno solo su «oggi Repubblica Ceca»; dal 1520 in poi tenue (Q-01 giro 22: lo Stato di oggi non c'era)
        if i == 0: return ease((t - T(0, 1) - .3) / .5)
        if i == 1: return 1 - .7 * ease(e / .6)
        return .3 if i < 5 else .3 * (1 - ease(e / .5))
    if k == 'United States of America':
        if i == 0: return 0
        return ease((t - T(4, 1)) / .6) if i == 4 else (1 - ease(e / .5) if i == 5 else 0)
    if k == 'United Kingdom': return ease((t - T(3, 2)) / .5) if i == 3 else (1 - ease(e / .5) if i == 4 else 0)
    return 0
COL = {'Czechia': CZ, 'United States of America': US, 'United Kingdom': GB, 'Italy': '#2f9e8f'}
def bandiera(c, x, y, s, p=1.):
    """bandierina ceca disegnata (regola 11/12: solo accanto alla parola a rischio)"""
    if p <= 0: return
    c.save(); c.translate(x, y); c.scale(s * p, s * p)
    rr(c, -45, -30, 90, 60, 6); col(c, '#ffffff'); c.fill()
    c.rectangle(-45, 0, 90, 30); col(c, '#d7141a'); c.fill()
    c.move_to(-45, -30); c.line_to(0, 0); c.line_to(-45, 30); c.close_path(); col(c, '#11457e'); c.fill()
    rr(c, -45, -30, 90, 60, 6); col(c, INK); c.set_line_width(5); c.stroke(); c.restore()
def carta(c, x, y, s, k, p=1., sz=60, sotto=None):
    if p <= 0: return
    c.save(); c.translate(x, y); c.scale(p, p); font(c, 'Inter ExtraBold', sz); w = wid(c, s) + sz * .9
    if sotto: font(c, 'Inter ExtraBold', sz * .68); w = max(w, wid(c, sotto) + sz * .9)
    hh = sz * 1.4 + (sz * .95 if sotto else 0)
    col(c, '#ffffff'); rr(c, -w / 2, -sz * .75, w, hh, sz * .35); c.fill_preserve(); col(c, k); c.set_line_width(sz * .13); c.stroke(); txt(c, s, 0, sz * .32, sz, k)
    if sotto: txt(c, sotto, 0, sz * 1.18, sz * .68, '#55607a', f='Inter ExtraBold')
    c.restore()
def moneta(c, x, y, r, t, p=1., gira=True):
    """moneta d'argento inventata: bordo perlinato, corona e scudo (nessuna moneta vera copiata)"""
    if p <= 0: return
    c.save(); c.translate(x, y); s = abs(math.cos(t * 2.2)) * .75 + .25 if gira else 1; c.scale(p * s, p)
    c.arc(0, 0, r + 10, 0, 7); col(c, '#8d96a6'); c.fill()
    g = C.RadialGradient(-r * .35, -r * .35, r * .1, 0, 0, r); g.add_color_stop_rgb(0, .97, .98, 1); g.add_color_stop_rgb(1, .66, .70, .77)
    c.arc(0, 0, r, 0, 7); c.set_source(g); c.fill_preserve(); col(c, INK); c.set_line_width(r * .06); c.stroke()
    for j in range(36): a = j * math.pi / 18; c.arc(math.cos(a) * r * .86, math.sin(a) * r * .86, r * .035, 0, 7); col(c, '#7d8696'); c.fill()
    k = r / 100.; c.scale(k, k); col(c, '#6b7486')
    c.move_to(-38, -18); c.line_to(-38, 22); c.curve_to(-38, 52, 0, 62, 0, 62); c.curve_to(0, 62, 38, 52, 38, 22); c.line_to(38, -18); c.close_path(); c.set_line_width(7); c.stroke()
    c.move_to(-30, -28); c.line_to(-36, -62); c.line_to(-16, -44); c.line_to(0, -68); c.line_to(16, -44); c.line_to(36, -62); c.line_to(30, -28); c.close_path(); c.fill()
    c.move_to(0, -8); c.line_to(0, 44); c.move_to(-22, 14); c.line_to(22, 14); c.set_line_width(9); c.stroke()
    c.restore()
def monti(c, X, z, a=1.):
    """Monti Metalliferi stilizzati attorno a Jáchymov"""
    for (lo, la, s) in ((12.2, 50.42, 1), (12.6, 50.50, 1.3), (13.1, 50.52, 1.1), (13.5, 50.45, .9), (12.95, 50.60, .8), (11.9, 50.30, .8)):
        x, y = X(pr(lo, la)); h = s * z * 1.25
        c.move_to(x - h * .9, y + h * .35); c.line_to(x, y - h * .6); c.line_to(x + h * .9, y + h * .35); c.close_path(); col(c, '#4f6b52', a); c.fill_preserve(); col(c, INK, a); c.set_line_width(4); c.stroke()
        c.move_to(x - h * .27, y - h * .3); c.line_to(x, y - h * .6); c.line_to(x + h * .27, y - h * .3); c.close_path(); col(c, '#eef2f7', a); c.fill()
def piccone(c, x, y, s, p, r=0):
    if p <= 0: return
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s * p, s * p)
    c.move_to(-8, 60); c.line_to(8, -50); c.set_line_width(16); col(c, INK); c.stroke(); c.move_to(-8, 60); c.line_to(8, -50); c.set_line_width(9); col(c, '#9a5b2e'); c.stroke()
    c.move_to(-60, -40); c.curve_to(-20, -72, 30, -72, 64, -36); c.curve_to(30, -56, -20, -56, -60, -40); col(c, '#c9ced8'); c.fill_preserve(); col(c, INK); c.set_line_width(6); c.stroke(); c.restore()
def dl(c, x, y, p, q):
    """apertura (giro 22): grande «$» d'oro disegnato da noi, poi barrato in rosso su «non è americana»"""
    if p <= 0: return
    c.save(); c.translate(x, y); c.scale(p, p)
    c.arc(0, 0, 300, 0, 7); col(c, INK, .55); c.fill()
    font(c, 'Inter ExtraBold', 520); txt(c, '$', 0, 185, 520, ORO, st=INK, sw=40)
    if q > 0:
        c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(-230, -230); c.line_to(-230 + 460 * q, -230 + 460 * q)
        if q > .5: c.move_to(230, -230); c.line_to(230 - 460 * (q - .5) * 2, -230 + 460 * (q - .5) * 2)
        col(c, '#ffffff'); c.set_line_width(58); c.stroke_preserve(); col(c, CZ); c.set_line_width(40); c.stroke()
    c.restore()
def titolo(c, ls, y, s, p, ks):
    if p <= 0: return
    c.save(); c.translate(540, y); c.scale(p, p)
    for j, l in enumerate(ls):
        q = s; font(c, 'Inter ExtraBold', q)
        while wid(c, l) > 900: q -= 2; font(c, 'Inter ExtraBold', q)
        txt(c, l, 0, (j - (len(ls) - 1) / 2) * s * 1.14 + s * .35, q, ks[j], st=INK, sw=q * .28)
    c.restore()
def rotta(c, X, ps, p, k, w=8, punta=False):
    if p <= 0: return None
    n = max(2, int(len(ps) * cl(p))); c.move_to(*X(ps[0])); [c.line_to(*X(q)) for q in ps[1:n]]
    c.set_line_cap(C.LINE_CAP_ROUND); col(c, '#ffffff'); c.set_line_width(w + 7); c.stroke_preserve(); c.set_dash([24, 18]); col(c, k); c.set_line_width(w); c.stroke(); c.set_dash([])
    if punta and p >= 1:
        (ax, ay), (bx, by) = X(ps[-4]), X(ps[-1]); a = math.atan2(by - ay, bx - ax); c.save(); c.translate(bx, by); c.rotate(a)
        c.move_to(8, 0); c.line_to(-26, -17); c.line_to(-26, 17); c.close_path(); col(c, k); c.fill_preserve(); col(c, '#ffffff'); c.set_line_width(4); c.stroke(); c.restore()
    return X(ps[n - 1])
def draw(c, t, W, H):
    i, e, d = blk(t); cx, cy, z = camera(t); ox, oy = 540, 860
    X = lambda p: (ox + (p[0] - cx) * z, oy + (p[1] - cy) * z)
    col(c, SEA); c.paint(); col(c, '#1a3059'); c.set_line_width(3)
    for k in range(-90, 90, 5):
        y = oy + (k - cy) * z
        if 0 < y < H and z * 5 > 40: c.move_to(0, y); c.line_to(W, y)
    for k in range(-210, 240, 5):
        x = ox + (k - cx) * z
        if 0 < x < W and z * 5 > 40: c.move_to(x, 0); c.line_to(x, H)
    c.stroke(); c.set_line_join(C.LINE_JOIN_ROUND)
    for k, ps in PA.items():
        p = acceso(k, t); base = rgb(LAND); tg = rgb(COL.get(k, LAND)); q = tuple(lerp(base[j], tg[j], p) for j in range(3)); any_ = False
        for o, x0, y0, x1, y1 in ps:
            if ox + (x1 - cx) * z < 0 or ox + (x0 - cx) * z > W or oy + (y1 - cy) * z < 0 or oy + (y0 - cy) * z > H: continue
            stp = 1 if z > 14 else 2; c.move_to(*X(o[0])); any_ = True
            for u in o[1::stp]: c.line_to(ox + (u[0] - cx) * z, oy + (u[1] - cy) * z)
            c.close_path()
        if any_: col(c, q); c.fill_preserve(); col(c, BORD); c.set_line_width(cl(z * .1, 1.2, 4)); c.stroke()
    # ---- scene
    if i == 0:
        p = back(t / .3)
        titolo(c, ['LA PAROLA «DOLLARO»', 'NON È AMERICANA'], 300, 84, p if t < T(0, 1) + .2 else 1 - ease((t - T(0, 1) - .2) / .3), ['#ffffff', ORO])
        if t < T(0, 1):
            dl(c, 540, 860, back(t / .35) * (1 + .03 * math.sin(t * 6)), ease((t - T(0, 0, 1)) / .35) if t > T(0, 0, 1) else 0)
        else:
            if t > T(0, 1, 1): monti(c, X, z, ease((t - T(0, 1, 1)) / .5))
            x, y = X(JA); pp = back((t - T(0, 1, 2)) / .3)
            if pp > .03: c.arc(x, y, 16 * pp, 0, 7); col(c, '#ffffff'); c.fill_preserve(); col(c, CZ); c.set_line_width(7); c.stroke()
            if t > T(0, 1, 3): carta(c, 540, 300, 'REPUBBLICA CECA', CZ, back((t - T(0, 1, 3)) / .3), 62); bandiera(c, 540, 450, 1.7, back((t - T(0, 1, 3) - .15) / .3))
    elif i in (1, 2):
        monti(c, X, z); x, y = X(JA); c.arc(x, y, 16, 0, 7); col(c, '#ffffff'); c.fill_preserve(); col(c, CZ); c.set_line_width(7); c.stroke()
        if i == 1:
            carta(c, 540, 300, 'JÁCHYMOV, 1520', CZ, back(e / .3), 70)
            piccone(c, x - 170, y - 150, 1.4, back((t - T(1, 1)) / .3), -.4 + .35 * max(0, math.sin((t - T(1, 1)) * 9)))
            if t > T(1, 1): txt(c, 'ARGENTO', x - 170, y - 255, 58, ARG, st=INK, sw=12, a=cl((t - T(1, 1)) / .3))
            if t > T(1, 2, 1):
                q = ease((t - T(1, 2, 1)) / .5); c.arc(540, 1120, 260 * q, 0, 7); col(c, ORO, .18 * q); c.fill()
                for n in range(10):
                    a = n * .628 + t * .8; rr_ = 200 + 90 * q; c.move_to(540 + math.cos(a) * rr_ * .8, 1120 + math.sin(a) * rr_ * .8); c.line_to(540 + math.cos(a) * rr_, 1120 + math.sin(a) * rr_)
                c.set_line_width(8); col(c, ORO, .7 * q); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
            moneta(c, 540, 1120, 165, t, back((t - T(1, 2, 1)) / .35))
            for n, (dx, dy) in enumerate(((-330, 200), (330, 150), (-250, -40))):
                u = cl((t - T(1, 2, 2) - .2 - n * .3) / .6)
                if u > 0: moneta(c, lerp(x, 540 + dx, ease(u)), lerp(y, 1120 + dy, ease(u)) - 120 * math.sin(math.pi * u), 58, t + n, 1)
        else:
            moneta(c, 540, 1120, 150 + 6 * math.sin(t * 3), t * .8, 1)
            if t < T(2, 2):
                carta(c, 540, 300, 'JOACHIMSTHAL', CZ, back((t - T(2, 0, 2)) / .3), 64, sotto='in tedesco')
                if t > T(2, 1): carta(c, 540, 470, 'VALLE DI GIOACCHINO', '#2f7a5b', back((t - T(2, 1)) / .3), 52)
            else:
                pa = back((t - T(2, 3)) / .3)
                if t < T(2, 4, 1):
                    carta(c, 540, 330, 'JOACHIMSTHALER', '#55607a', pa, 66)
                    if t > T(2, 4): q = ease((t - T(2, 4)) / .4); font(c, 'Inter ExtraBold', 66); wf = wid(c, 'JOACHIMSTHALER'); wj = wid(c, 'JOACHIMS'); x0 = 540 - wf / 2 - 8; c.move_to(x0, 330); c.line_to(x0 + (wj + 16) * q, 330); col(c, CZ); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
                else: carta(c, 540, 330, 'TALER', '#55607a', back((t - T(2, 4, 1)) / .3), 96)
    elif i == 3:
        monti(c, X, z, 1 - ease(e / .5)); moneta(c, lerp(540, X(JA)[0], ease(e / .5)), lerp(1120, X(JA)[1], ease(e / .5)), lerp(150, 30, ease(e / .5)), t, 1 - ease((e - .3) / .3), gira=False)
        x0, y0 = X(JA); c.arc(x0, y0, 14, 0, 7); col(c, '#ffffff'); c.fill_preserve(); col(c, CZ); c.set_line_width(6); c.stroke()
        for n, g in enumerate(GIRI):
            pt = rotta(c, X, g, (e - .3 - n * .2) / 1.2, '#c9d4ea', 6)
            if pt: moneta(c, pt[0], pt[1], 34, t + n, 1)
        if t > T(3, 1): carta(c, 540, 290, 'TALER  →  DALER', '#55607a', back((t - T(3, 1)) / .3), 66)
        if t > T(3, 2):
            pt = rotta(c, X, MANICA, (t - T(3, 2)) / .9, GB, 8)
            if pt: moneta(c, pt[0], pt[1], 40, t, 1)
        if t > T(3, 3) - .1: carta(c, 540, 450, 'DOLLAR', GB, back((t - T(3, 3) + .1) / .3), 92, sotto='in inglese, da metà Cinquecento')
    elif i == 4:
        rotta(c, X, OCEANO, (e - .5) / 1.6, US, 8)  # filo del nome, senza moneta che viaggia (Q-01 giro 22)
        carta(c, 540, 300, '1792', US, back(e / .3) * (1 + .03 * math.sin(e * 4)), 92)
        if t > T(4, 1): carta(c, 540, 470, 'STATI UNITI: DOLLAR', US, back((t - T(4, 1)) / .3), 56)
    else:
        if t < T(5, 2) + .4:
            monti(c, X, max(z, 30), cl(e / .4) * (1 - ease((t - T(5, 2)) / .4)))
            x, y = X(JA); c.arc(x, y, 16, 0, 7); col(c, '#ffffff', 1 - ease((t - T(5, 2)) / .4)); c.fill_preserve(); col(c, CZ, 1 - ease((t - T(5, 2)) / .4)); c.set_line_width(7); c.stroke()
        if t < T(5, 2):
            titolo(c, ['DOLLARO = UNA VALLE', 'DELLA BOEMIA'], 320, 76, back((t - T(5, 1)) / .3), ['#ffffff', ORO])
        else:
            titolo(c, ['E «CAFFÈ»?', 'E «PIGIAMA»?'], 300, 96, back((t - T(5, 2)) / .3), ['#ffffff', ORO])
            if t > T(5, 4): q = ease((t - T(5, 4)) / .4); col(c, INK, .35 * q); c.paint(); titolo(c, ['E «CAFFÈ»?', 'E «PIGIAMA»?'], 300, 96, 1, ['#ffffff', ORO])
            for n, (w, k, xx) in enumerate((('caffè?', '#a0522d', 290), ('pigiama?', '#7a5cc7', 770))):
                tt0 = T(5, 2 + n)
                if t > tt0: carta(c, xx, 720 + 14 * math.sin((t - tt0) * 3 + n), w, k, back((t - tt0) / .3), 84)
            if t > T(5, 4): carta(c, 540, 1060, 'alloradillo.com', '#c8313e', back((t - T(5, 4)) / .3) * (1 + .035 * math.sin((t - T(5, 4)) * 5)), 84, sotto='la mappa delle parole')
    firma(c, W, 60, 150)
    captions(c, G, t, 540, 1430, 74, 900, ORO, {'dollaro', 'dollar', 'taler', 'daler', 'boemia', 'joachimsthal', 'joachimsthaler', 'argento', 'caffè', 'pigiama', '1792', 'schlick', 'gioacchino'})
eff = [(0, 'thud'), (T(0, 0, 1), 'pop'), (T(0, 1), 'whoosh'), (T(0, 1, 3), 'pop'), (I(1), 'pop'), (T(1, 1), 'tick'), (T(1, 2, 1), 'ding'), (T(2, 0, 2), 'pop'), (T(2, 1), 'pop'),
       (T(2, 3), 'pop'), (T(2, 4), 'whoosh'), (T(2, 4, 1), 'pop'), (I(3), 'whoosh'), (T(3, 1), 'pop'), (T(3, 2), 'whoosh'), (T(3, 3) - .1, 'ding'), (I(4), 'whoosh'), (T(4, 1), 'pop'),
       (I(5), 'whoosh'), (T(5, 2), 'pop'), (T(5, 3), 'pop'), (T(5, 4), 'ding')]
BR = (os.path.join(os.environ.get('BRANI', '/home/claude/reel-alloradillo/brani_yt'), 'Running Errands.mp3'), 8)
if __name__ == '__main__':
    print(round(vo.dur, 2), [round(I(j), 2) for j in range(6)])
    O = os.environ.get('OUT', '.')
    if sys.argv[1] == 's':
        tt = [.3, T(0, 0, 1) + .4, T(0, 1, 3) + .5, T(1, 0) + .5, T(1, 2, 1) + .5, T(2, 1) + .4, T(2, 4) + .3, T(2, 4, 1) + .5]
        tt2 = [I(3) + 1.2, T(3, 1) + .4, T(3, 3) + .5, I(4) + 1, T(4, 1) + .8, T(5, 1) + .5, T(5, 2) + .5, T(5, 5) + .5]
        stills(draw, tt, 1080, 1920, O + '/d1.jpg', .25); stills(draw, tt2, 1080, 1920, O + '/d2.jpg', .25)
    else:
        mix(vo, eff, *BR, O + '/dollaro.wav'); render(draw, vo.dur, 1080, 1920, O + '/dollaro_v.mp4', O + '/dollaro.wav')
