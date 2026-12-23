"""«La storia vera, con le prove» – ep. 1, maratona di St. Louis 1904 (23/12/2026).
Uso: python3 maratona.py s [secondi…] = provini; python3 maratona.py r = video finale + versione senza musica (_sm)."""
import sys, os, math, subprocess, numpy as np, cv2, cairocffi as C
Q = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(Q, '..', 'motore_short'))
from base import *
VOCE = os.environ.get('VOCE', '/home/claude/lav/v/narr.flac'); BRANO = os.environ.get('BRANO', '/home/claude/reel-alloradillo/brani_yt/Mas Cafe.mp3')
OUT = os.environ.get('OUT', '/home/claude/lav/maratona.mp4'); W, H = 1080, 1920; V = 1.16; AMB = '#f2b63c'; ROS = '#c8321f'
# ---- voce: righe con i tempi veri (secondi nel file), frasi per i sottotitoli
R = [
 [(0.0,3.80,"Quest’uomo sta per vincere la *maratona *olimpica."),(4.24,5.40,"Ma quando arriverà,"),(5.62,7.30,"avranno già festeggiato *un *altro…"),(7.52,8.70,"venuto *in *macchina.")],
 [(9.14,10.05,"Saint Louis,"),(10.24,12.0,"*1904."),(12.26,13.62,"*Trentadue alla partenza,"),(13.88,15.2,"più di *trenta gradi,"),(15.46,17.2,"*un *solo punto ufficiale per bere.")],
 [(17.68,19.10,"Dopo 14 chilometri,"),(19.10,21.0,"*Fred *Lorz ha i crampi."),(21.14,21.95,"Si ferma…"),(21.95,23.72,"e sale su *un’automobile."),(24.0,26.0,"Passando, saluta gli altri corridori.")],
 [(26.1,28.0,"Quasi *18 *chilometri dopo,"),(28.0,29.24,"torna a correre."),(29.24,30.5,"Ed entra nello stadio…"),(30.5,31.25,"*per *primo.")],
 [(31.56,32.3,"*Applausi!"),(32.56,34.9,"La figlia del *presidente sta per premiarlo,"),(35.04,36.75,"quando qualcuno *lo *smaschera."),(37.08,37.95,"Lui risponde:"),(38.16,39.38,"«Era uno *scherzo».")],
 [(39.66,41.12,"E il *vincitore *vero?"),(41.2,41.7,"Eccolo."),(41.9,43.44,"Per tenerlo in piedi gli hanno dato"),(43.44,44.05,"albume,"),(44.2,44.72,"brandy…"),(44.72,45.7,"e *stricnina."),(46.02,46.8,"Un *veleno.")],
 [(47.14,49.05,"Lorz viene *squalificato *a *vita."),(49.4,50.4,"Poi lo perdonano."),(50.4,52.75,"E l’anno dopo vince la *maratona *di *Boston…"),(53.14,54.45,"stavolta, *a *piedi.")]]
vo = Voce([(VOCE, r[0][0], r[-1][1], ' '.join(x[2] for x in r), .3, V) for r in R], coda=.9); DUR = vo.dur
def T(s):
    """dal tempo nel file della voce al tempo nel video"""
    for i, r in enumerate(R):
        if s <= r[-1][1] + .001 or i == len(R) - 1: return vo.seg[i][0] + max(0, s - r[0][0]) / V if s >= r[0][0] - .4 else vo.seg[i][0]
CAP = [(T(a), T(b), t) for r in R for a, b, t in r]
CAP = [(a, (CAP[i + 1][0] if i + 1 < len(CAP) and CAP[i + 1][0] - b < .5 else b + .3), t) for i, (a, b, t) in enumerate(CAP)]
# ---- foto
def carica(n, gam=1.):
    g = cv2.cvtColor(cv2.imread(f'{Q}/foto/{n}.jpg'), cv2.COLOR_BGR2GRAY); lo, hi = np.percentile(g, (1, 99))
    x = np.arange(256); y = np.clip((x - lo) / (hi - lo), 0, 1) ** gam; y = y * y * (3 - 2 * y) * .45 + y * .55
    lut = np.stack([y ** 1.16 * 214 + 8, y ** 1.05 * 236 + 9, y * 247 + 12], 1).clip(0, 255).astype(np.uint8)   # BGR caldo
    return cv2.merge([cv2.LUT(g, lut[:, k]) for k in range(3)])
F = {'strada': carica('hicks_strada', 1.25), 'partenza': carica('partenza', 1.05), 'auto': carica('uscita_auto', .95), 'hicks': carica('hicks_auto', 1.2), 'carvajal': carica('carvajal', 1.1), 'lorz': carica('lorz', 1.0), 'pista': carica('pista', 1.15)}
if os.path.exists(f'{Q}/foto/alice.jpg'): F['alice'] = carica('alice', 1.)
F['pista'] = F['pista'][:396]   # solo cielo e tribune: sotto ci sono altri corridori
MASK = cv2.GaussianBlur(cv2.imread(f'{Q}/foto/hicks_strada_maschera.png', 0), (0, 0), 5)
SFO = {}
for k, im in F.items():
    h, w = im.shape[:2]; s = max(W / w, H / h) * 1.15; b = cv2.resize(im, None, fx=s, fy=s); b = b[(b.shape[0] - H) // 2:][:H, (b.shape[1] - W) // 2:][:, :W]
    b = cv2.resize(cv2.GaussianBlur(cv2.resize(b, (W // 4, H // 4)), (0, 0), 14), (W, H)); SFO[k] = cv2.convertScaleAbs(b, alpha=.30)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = 1 - .5 * np.clip((((xx - W / 2) / (W * .78)) ** 2 + ((yy - H * .46) / (H * .66)) ** 2), 0, 1) ** 1.6
vig *= 1 - .50 * np.clip((yy - 1130) / 260, 0, 1); VIG = cv2.merge([(vig * 255).astype(np.uint8)] * 3)
rng = np.random.default_rng(7); GR = [cv2.merge([cv2.resize(rng.integers(0, 11, (H // 2, W // 2), np.uint8), (W, H))] * 3) for _ in range(6)]
CY = 800
def scatto(k, cx, cy, s, par=0.):
    """la foto k con il suo punto (cx,cy) al centro dello schermo, scala s; par = profondità"""
    im = F[k]; M = np.float32([[s, 0, W / 2 - cx * s], [0, s, CY - cy * s]]); h, w = im.shape[:2]
    x0, y0, x1, y1 = M[0, 2], M[1, 2], M[0, 2] + w * s, M[1, 2] + h * s; it = cv2.INTER_CUBIC if s > 1 else cv2.INTER_LINEAR
    o = cv2.warpAffine(im, M, (W, H), flags=it, borderMode=cv2.BORDER_REFLECT_101)   # a tutto schermo: oltre il bordo la foto continua, sfumata
    for su, y in ((1, y0), (0, y1)):
        lim = int(round(y + (14 if su else -14)))
        if (lim > 0 if su else lim < H):
            z = slice(0, lim + 70) if su else slice(max(0, lim - 70), H); r = o[z]; f = cv2.resize(cv2.GaussianBlur(cv2.resize(r, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), 7), (W, r.shape[0]))
            q = np.clip((np.arange(z.start, z.stop) - (lim - 70)) / 70, 0, 1) if not su else np.clip(((lim + 70) - np.arange(z.start, z.stop)) / 70, 0, 1)
            m = cv2.merge([np.repeat((q * 255).astype(np.uint8)[:, None], W, 1)] * 3); o[z] = cv2.add(cv2.multiply(f, m, scale=1 / 255), cv2.multiply(r, 255 - m, scale=1 / 255))
    if par:
        z = s * (1 + par); px, py = 1280, 1500   # cresce dai piedi: davanti si avvicina, lo sfondo resta
        N = np.float32([[z, 0, W / 2 - cx * s + px * (s - z)], [0, z, CY - cy * s + py * (s - z)]])
        f = cv2.warpAffine(im, N, (W, H), flags=it); m = cv2.merge([cv2.warpAffine(MASK, N, (W, H))] * 3)
        o = cv2.add(cv2.multiply(f, m, scale=1 / 255), cv2.multiply(o, 255 - m, scale=1 / 255))
    return o
# ---- inquadrature: (inizio, foto, (cx,cy,s) da, (cx,cy,s) a, profondità)
LX, LY = 367, 262   # Fred Lorz, n. 31, nella foto della partenza (ritagliata)
S = [
 (0, 'strada', (1275, 790, 1.32), (1275, 800, 1.40), .045),
 (T(2.95), 'strada', (1275, 680, 2.25), (1275, 670, 2.6), .0),
 (T(5.62), 'lorz', (425, 420, 1.75), (425, 360, 1.95), .0),
 (T(7.52), 'auto', (470, 370, 2.9), (490, 370, 3.1), .0),
 (T(9.14), 'partenza', (420, 290, 1.95), (700, 290, 2.05), 0),
 (T(12.26), 'partenza', (360, 290, 2.1), (860, 290, 2.1), 0),
 (T(15.46), 'carvajal', (400, 560, 1.75), (590, 600, 2.0), 0),
 (T(17.68), 'partenza', (520, 280, 1.9), (LX, LY, 3.0), 0),
 (T(21.95), 'auto', (500, 400, 1.45), (520, 385, 1.75), 0),
 (T(24.0), 'auto', (500, 370, 2.9), (560, 350, 2.6), 0),
 (T(26.1), 'auto', (520, 340, 1.5), (490, 350, 1.62), 0),
 (T(29.24), 'pista', (960, 335, 3.4), (880, 330, 3.6), 0),
 (T(30.5), 'lorz', (425, 420, 1.55), (425, 380, 1.7), 0),
 (T(31.56), 'pista', (745, 335, 3.4), (765, 330, 3.9), 0),
 (T(32.56), 'pista', (800, 325, 3.6), (750, 330, 3.4), 0),
 (T(35.04), 'lorz', (430, 480, 1.62), (425, 330, 2.05), 0),
 (T(39.66), 'hicks', (735, 500, 1.75), (745, 510, 2.2), 0),
 (T(41.2), 'hicks', (745, 520, 2.5), (745, 520, 2.75), 0),
 (T(43.44), 'strada', (1275, 520, 1.62), (1275, 510, 1.8), 0),
 (T(47.14), 'partenza', (LX, LY + 10, 2.7), (LX, LY, 3.3), 0),
 (T(50.4), 'lorz', (430, 290, 2.3), (435, 270, 1.75), 0),
 (T(53.0), 'lorz', (425, 300, 2.9), (425, 290, 3.3), 0)]
def _dentro(k, p):
    w = F[k].shape[1]; cx, cy, z = p; return (min(max(cx, W / 2 / z + 3), w - W / 2 / z - 3) if w * z >= W else w / 2, cy, max(z, W / w * 1.0) if k != 'partenza' else z)
S = [(a, k, _dentro(k, p), _dentro(k, q), d) for a, k, p, q, d in S]
def quale(t): return max(i for i, s in enumerate(S) if t >= s[0] - 1e-6)
def pos(i, t):
    a = S[i][0]; b = S[i + 1][0] if i + 1 < len(S) else DUR; q = (t - a) / (b - a); q = q * .55 + ease(q) * .45
    return [lerp(u, v, q) for u, v in zip(S[i][2], S[i][3])], q
# ---- scritte
def sul(i, t, x, y): (cx, cy, s), _ = pos(i, t); return W / 2 + (x - cx) * s, CY + (y - cy) * s, s
def cerchio(c, x, y, rx, ry, p, sw=9, k=AMB):
    if p <= 0: return
    c.save(); c.set_line_cap(C.LINE_CAP_ROUND); n = 70; e = p * 1.09
    for pas, (cc, l) in enumerate((('#1a120a', sw + 7), (k, sw))):
        for j in range(int(n * e) + 1):
            a = -2.2 + j / n * 2 * math.pi; r = 1 + .035 * math.sin(a * 2 + 1) + .05 * j / n
            (c.move_to if j == 0 else c.line_to)(x + rx * r * math.cos(a), y + ry * r * math.sin(a))
        col(c, cc, .55 if pas == 0 else 1); c.set_line_width(l); c.stroke()
    c.restore()
def etichetta(c, t1, t2, x, y, p, al='c'):
    if p <= 0: return
    c.save(); font(c, 'Fraunces', 54); w = wid(c, t1); font(c, 'Inter SemiBold', 37); w = max(w, wid(c, t2) if t2 else 0) + 56; h = 136 if t2 else 86
    x = cl(x, 40 + w / 2, W - 40 - w / 2); c.translate(x, y); c.scale(1, out(p)); c.rectangle(-w / 2, -h / 2, w, h); col(c, '#f3e7cd'); c.fill(); c.rectangle(-w / 2, -h / 2, 9, h); col(c, ROS); c.fill()
    txt(c, t1, 4, -h / 2 + 60, 54, '#1c140c', f='Fraunces'); 
    if t2: txt(c, t2, 4, -h / 2 + 110, 37, '#5d4a33', f='Inter SemiBold', b=False)
    c.restore()
def sottotitoli(c, t):
    for a, b, tx in CAP:
        if a <= t < b:
            s = 82; L = []; l = ''
            for w in tx.split():
                font(c, 'Fraunces', s); u = (l + ' ' + w).strip()
                if l and wid(c, u.replace('*', '')) > 880: L.append(l); l = w
                else: l = u
            L.append(l); q = 1. if a < .01 else out((t - a) / .16); y0 = 1330 - (len(L) - 1) * 47
            for j, l in enumerate(L):
                font(c, 'Fraunces', s); x = W / 2 - wid(c, l.replace('*', '')) / 2
                for w in l.split(' '):
                    k = '*' in w; w = w.replace('*', ''); txt(c, w, x, y0 + j * 96 + (1 - q) * 14, s, AMB if k else '#fffaf0', f='Fraunces', al='l', st='#120c06', sw=13, a=.35 + .65 * q)
                    font(c, 'Fraunces', s); x += wid(c, w + ' ')
            return
def targhetta(c, t):
    i = quale(t); k = S[i][1]
    if T(26.1) <= t < T(29.24): return
    d = {'strada': 'Thomas Hicks in gara', 'partenza': 'La partenza', 'auto': 'Un’auto dei giudici', 'hicks': 'Hicks, dopo l’arrivo', 'carvajal': 'Félix Carvajal in gara', 'lorz': 'Fred Lorz', 'pista': 'Il pubblico', 'alice': 'Alice Roosevelt, 1903'}[k]
    s = 'FOTO VERA  ·  ' + d + ('' if k == 'alice' else ', 1904' if k == 'lorz' else ', 30 agosto 1904'); font(c, 'Inter SemiBold', 35, b=False); w = wid(c, s)
    c.rectangle(52, 192, w + 62, 62); col(c, '#120c06', .62); c.fill(); c.arc(76, 223, 7, 0, 7); col(c, ROS); c.fill(); txt(c, s, 94, 235, 35, '#f6ead2', f='Inter SemiBold', al='l', b=False)
def timbro(c, tx, x, y, p, s=92):
    if p <= 0: return
    c.save(); c.translate(x, y); c.rotate(-.12); z = 1 + 1.1 * (1 - out(p)); c.scale(z, z); font(c, 'Inter ExtraBold', s); w = wid(c, tx) + 60
    c.rectangle(-w / 2, -s * .78, w, s * 1.36); col(c, '#f3e7cd', .86 * cl(p * 2)); c.fill(); c.rectangle(-w / 2 + 6, -s * .78 + 6, w - 12, s * 1.36 - 12); col(c, ROS, cl(p * 2)); c.set_line_width(8); c.stroke(); txt(c, tx, 0, s * .3, s, ROS, a=cl(p * 2)); c.restore()
def strada_km(c, t):
    a = T(26.1); 
    if not a <= t < T(29.24): return
    x0, x1, y = 110, 970, 560; k = lambda v: lerp(x0, x1, v / 40); q = (t - a) / (T(28.0) - a); km = 14.5 + 17.7 * ease(q); km = km + 7.8 * ease((t - T(28.0)) / (T(29.24) - T(28.0))) if t > T(28.0) else km
    c.rectangle(0, 0, W, H); col(c, '#120c06', .74 * cl((t - a) / .2)); c.fill(); c.set_line_cap(C.LINE_CAP_ROUND); y = 760
    c.move_to(x0, y); c.line_to(x1, y); col(c, '#6b5c48'); c.set_line_width(26); c.stroke()
    for u, v, cc in ((0, 14.5, '#fffaf0'), (14.5, 32.2, ROS), (32.2, 40, '#fffaf0')):
        if km > u: c.move_to(k(u), y); c.line_to(k(min(km, v)), y); col(c, cc); c.set_line_width(26); c.stroke()
    c.arc(k(km), y, 30, 0, 7); col(c, AMB); c.fill()
    txt(c, 'La gara di Lorz', 540, 470, 76, '#fffaf0', f='Fraunces'); txt(c, '40 chilometri', 540, 530, 42, '#d9c9ab', f='Inter SemiBold', b=False)
    txt(c, 'a piedi', k(7.2), y + 96, 56, '#fffaf0', f='Fraunces'); txt(c, '14 km', k(7.2), y + 150, 42, '#d9c9ab', f='Inter SemiBold', b=False)
    txt(c, 'in automobile', k(23.3), y - 62, 70, '#ff8a70', f='Fraunces'); txt(c, '18 km', k(23.3), y + 96, 56, '#ff8a70', f='Inter SemiBold', b=False)
    if km > 32.3: txt(c, 'a piedi', k(36.1), y + 96, 56, '#fffaf0', f='Fraunces'); txt(c, '8 km', k(36.1), y + 150, 42, '#d9c9ab', f='Inter SemiBold', b=False)
def in_(t, a, b): return T(a) <= t < T(b)
def grafica(c, t):
    i = quale(t); targhetta(c, t); a0 = S[i][0]
    if i == 0:
        (cx, cy, s), q = pos(0, t); z = lambda y: y + (y - 1500) * S[0][4] * ease(q); cerchio(c, W / 2 + (1275 - cx) * s, CY + (z(792) - cy) * s, 165 * s, 285 * s, cl((t + .12) / .5), 10)
    if in_(t, 5.62, 7.52): etichetta(c, 'Fred Lorz', '', 200, 330, (t - a0 - .1) / .2)
    if in_(t, 12.26, 15.46): etichetta(c, '32 al via', 'più di 30 gradi', 540, 390, (t - T(12.5)) / .25)
    if in_(t, 15.46, 17.68): etichetta(c, 'Un pozzo in 40 km', 'l’unico punto d’acqua ufficiale', 540, 360, (t - T(15.7)) / .25)
    if in_(t, 17.68, 21.95): x, y, s = sul(i, t, LX, LY); cerchio(c, x, y + 25, 68 * s, 118 * s, cl((t - T(19.1)) / .45)); etichetta(c, 'Fred Lorz, n. 31', 'muratore di New York', x, 390, (t - T(19.4)) / .25)
    strada_km(c, t)
    if in_(t, 32.56, 35.04): etichetta(c, 'Premia Alice Roosevelt', 'figlia del presidente degli Stati Uniti', 540, 400, (t - T(32.9)) / .25)
    if in_(t, 39.66, 43.44): etichetta(c, 'Thomas Hicks, n. 20', 'qui riposa, a gara finita', 540, 400, (t - T(39.9)) / .25)
    if in_(t, 43.44, 47.14):
        for a, tx, y in ((43.44, 'albume d’uovo', 380), (44.2, 'brandy', 490)): etichetta(c, tx, '', 540, y, (t - T(a)) / .18)
        timbro(c, 'STRICNINA', 540, 645, cl((t - T(44.95)) / .22), 100)
    if in_(t, 47.14, 50.4): x, y, s = sul(i, t, LX, LY); cerchio(c, x, y + 25, 68 * s, 118 * s, 1); timbro(c, 'SQUALIFICATO', 540, 410, cl((t - T(47.75)) / .22) if t < T(49.4) else 0, 104)
    if in_(t, 50.4, 53.0): etichetta(c, 'Boston 1905: 1° posto', '2 ore, 38 minuti e 25 secondi', 540, 390, (t - T(51.2)) / .25)
def frame(t):
    i = quale(t); (cx, cy, s), q = pos(i, t); o = scatto(S[i][1], cx, cy, s, S[i][4] * ease(q) if S[i][4] else 0)
    a = S[i][0]
    if i and t - a < .2:
        (ux, uy, us), uq = pos(i - 1, a - .001); v = scatto(S[i - 1][1], ux, uy, us, S[i - 1][4]); k = ease((t - a) / .2); o = cv2.addWeighted(o, k, v, 1 - k, 0)
    o = cv2.multiply(o, VIG, scale=1 / 255); o = cv2.add(o, GR[int(t * 15) % 6]); o = cv2.convertScaleAbs(o, alpha=.985 + .012 * math.sin(t * 9) * math.sin(t * 23))
    b = cv2.cvtColor(o, cv2.COLOR_BGR2BGRA); b = np.ascontiguousarray(b); sf = C.ImageSurface.create_for_data(memoryview(b).cast('B'), C.FORMAT_RGB24, W, H, W * 4); c = C.Context(sf); grafica(c, t); sottotitoli(c, t); sf.flush(); return b[:, :, :3]
EFF = [(T(7.52), 'whoosh'), (T(12.5), 'tick'), (T(15.7), 'tick'), (T(19.1), 'tick'), (T(21.95) - .1, 'whoosh'), (T(30.5), 'ding'), (T(35.2), 'thud'), (T(41.2), 'thud'), (T(43.44), 'tick'), (T(44.2), 'tick'), (T(44.95), 'thud'), (T(47.75), 'thud'), (T(51.2), 'ding')]
if __name__ == '__main__':
    print('durata', round(DUR, 2), [round(s[0], 1) for s in S])
    if sys.argv[1] == 's':
        ts = [float(x) for x in sys.argv[2:]] or [(S[i][0] * .35 + (S[i + 1][0] if i + 1 < len(S) else DUR) * .65) for i in range(len(S))]
        im = [cv2.resize(frame(t), (324, 576), interpolation=cv2.INTER_AREA) for t in ts]
        while len(im) % 6: im.append(im[0] * 0)
        cv2.imwrite('/home/claude/lav/prov.jpg', np.vstack([np.hstack(im[j:j + 6]) for j in range(0, len(im), 6)]), [1, 88])
    else:
        mix(vo, EFF, BRANO, float(os.environ.get('SS', 0)), '/home/claude/lav/a.wav', gmus=float(os.environ.get('GM', .2)))
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', '/home/claude/lav/a.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '27', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
        for n in range(int(DUR * 30)): p.stdin.write(np.ascontiguousarray(frame(n / 30)).tobytes())
        p.stdin.close(); assert p.wait() == 0
        mix(vo, EFF, BRANO, 0, '/home/claude/lav/a0.wav', gmus=0)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT, '-i', '/home/claude/lav/a0.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT[:-4] + '_sm.mp4'], check=True)
