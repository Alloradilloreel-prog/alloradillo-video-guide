"""Aggancia il copione ai tempi veri delle parole (controllo.json del riascolto). Nato il 28/12/2026, Agente YouTube.
Uso: vo = Parlato(cartella_voci, [('a', ['Frase uno|a pezzi', 'frase due']), ...], v=1.15, gap=.15, coda=.8)
'|' = cambio di sottotitolo; ogni tupla è un blocco continuo di voce; ('muto', 6.5) = silenzio di 6,5 secondi.
vo.T(i, j) = istante della frase j del blocco i; vo.P('parola', n) = istante in cui si dice la parola (n-esima volta)."""
import sys, os, json, re, difflib, subprocess, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base import *
def _n(w): return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFD', w.lower()).encode('ascii', 'ignore').decode())
def silenzi(f, soglia=-42, minimo=.12):
    """[(inizio, fine, durata del file)] dei silenzi veri"""
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    h = 160; n = len(x) // h; r = 20 * np.log10(1e-6 + np.sqrt(np.mean(x[:n * h].reshape(n, h) ** 2, 1))); z = []; i = 0; D = len(x) / 16000
    while i < n:
        if r[i] < soglia:
            j = i
            while j < n and r[j] < soglia: j += 1
            if (j - i) * .01 >= minimo: z.append((i * .01, D if j >= n else j * .01, D))
            i = j
        else: i += 1
    return z or [(D, D, D)]
def tempi_parole(bl, a, b, sil):
    """Il riascolto sbaglia i tempi vicino alle pause (28/12/2026: «Quale?» a 3 secondi dal vero). Qui il tempo di ogni parola viene
    dal ritmo della voce (lettere dette per secondo parlato) e, dopo la punteggiatura, dal silenzio vero piu' vicino."""
    par = [w for L in bl for g in L for w in g[1].split()]; Z = [(u, w) for u, w, _ in sil if u > a and w < b]
    def suono(x): return x - a - sum(max(0, min(w, x) - u) for u, w in Z if u < x)
    def reale(q):
        x = a + q
        for u, w in Z:
            if u < x - 1e-6: x += w - u
        return x
    peso = [0.]
    for w in par: peso.append(peso[-1] + sum(9 if c.isdigit() else 1 for c in w) * (1 if len(w) < 12 else .95) + 1.2)
    tot = suono(b); A = [(0, 0.)]
    cand = [i for i in range(1, len(par)) if par[i - 1][-1] in ',.?!:…»']; fine = [(suono(w), w - u) for u, w in Z]
    # programmazione dinamica: punteggiatura -> silenzi, in ordine, il meno lontano possibile dal ritmo
    INF = 1e9; m, k = len(cand), len(fine); D = [[(INF, None)] * (k + 1) for _ in range(m + 1)]; D[0] = [(sum(f[1] for f in fine[:j]) * 3, ('s', 0, j - 1) if j else None) for j in range(k + 1)]
    for i in range(1, m + 1):
        for j in range(k + 1):
            forte = par[cand[i - 1] - 1][-1] in '.?!…:'; o = (D[i - 1][j][0] + (.9 if forte else .35), ('p', i - 1, j))
            if j:
                q = D[i][j - 1][0] + fine[j - 1][1] * 3; o = min(o, (q, ('s', i, j - 1)), key=lambda z: z[0])
                e = abs(fine[j - 1][0] - peso[cand[i - 1]] / peso[-1] * tot); o = min(o, (D[i - 1][j - 1][0] + e * 1.3, ('m', i - 1, j - 1)), key=lambda z: z[0])
            D[i][j] = o
    i, j = m, k
    while D[i][j][1]:
        z, i2, j2 = D[i][j][1]
        if z == 'm': A.append((cand[i2], fine[j2][0]))
        i, j = i2, j2
    A = sorted(A) + [(len(par), tot)]
    def t(n):
        for (x, u), (y, w) in zip(A, A[1:]):
            if x <= n < y: r = reale(u + (w - u) * (peso[n] - peso[x]) / (peso[y] - peso[x])); return next((w_ for u_, w_ in Z if abs(u_ - r) < .02), r)
        return b
    for L in bl:
        for g in L: g[0] = t(g[2])
class Parlato(Voce):
    def __init__(s, cart, righe, v=1.15, gap=.15, coda=.6, pausa=.42):
        ctrl = json.load(open(f'{cart}/controllo.json')); muto = '/home/claude/lav/muto.wav'
        if not os.path.exists(muto): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=24000:cl=mono', '-t', '20', muto], check=True)
        pos = {}; s.v = v; pezzi = []; s.bl = []
        for r in righe:
            if r[0] == 'muto': pezzi.append((muto, .0, r[1], '', 0., 1.)); s.bl.append([(0, 0, '')]); continue
            f, fr = r; W = ctrl[f]['parole']; S = [_n(w) for x in fr for w in x.replace('|', ' ').split()]; k0 = pos.get(f, 0)
            Wn = [_n(w[0]) for w in W[k0:k0 + len(S) + 6]]; m = {}
            for a, b, n in difflib.SequenceMatcher(None, S, Wn, autojunk=False).get_matching_blocks():
                for q in range(n): m[a + q] = k0 + b + q
            fine = max(m.values()); pos[f] = fine + 1 + max(0, len(S) - 1 - max(m)); fine = min(pos[f] - 1, len(W) - 1); i = 0; L = []
            def t0(i):
                if i in m: return W[m[i]][1]
                p = [q for q in m if q < i]; d = [q for q in m if q > i]
                if not p: return W[m[min(d)]][1]
                if not d: return W[min(m[max(p)] + i - max(p), len(W) - 1)][1]
                a, b = max(p), min(d); return lerp(W[m[a]][2], W[m[b]][1], (i - a - 1) / max(1, b - a - 1)) if b - a > 1 else W[m[a]][2]
            for x in fr:
                g = []
                for z in x.split('|'):
                    n = len(z.split()); g.append([t0(i), z, i]); i += n
                L.append(g)
            s.bl.append(L); pezzi.append([f'{cart}/{f}.flac', t0(0), W[fine][2], ' '.join(fr), gap, v])
        # 28/12/2026: i tempi del riascolto sbagliano anche di 1 secondo: i tagli si fanno SOLO nei silenzi veri dell'audio
        SI = {p[0]: silenzi(p[0]) for p in pezzi if p[3]}
        for n, p in enumerate(pezzi):
            if not p[3]: continue
            z = SI[p[0]]; pr = [q for q in pezzi[:n] if q[0] == p[0]]; do = [q for q in pezzi[n + 1:] if q[0] == p[0]]
            if not pr: p[1] = z[0][1] if z[0][0] < .05 else 0.
            if do:
                k = [x for x in z if x[1] > p[2] - 1.1 and x[0] < do[0][1] + 1.1 and x[0] > p[1] + .3]; k = max(k, key=lambda x: x[1] - x[0]); p[2] = k[0]; do[0][1] = k[1]
            else: p[2] = z[-1][0] if z[-1][1] > z[-1][2] - .05 else z[-1][2]
        for n, p in enumerate(pezzi):
            if p[3]: tempi_parole(s.bl[n], p[1], p[2], SI[p[0]])
        s.sil = SI; s.mappa = []; pz = []
        for n, p in enumerate(pezzi):
            if not p[3]: pz.append(tuple(p)); s.mappa.append([(p[1], len(pz) - 1)]); continue
            a = p[1]; M = []
            for u, w, _ in SI[p[0]]:
                if u > a + .2 and w < p[2] - .2 and w - u > pausa + .15: pz.append((p[0], a, u, 'x', pausa, v)); M.append((a, len(pz) - 1)); a = w
            pz.append((p[0], a, p[2], 'x', p[4], v)); M.append((a, len(pz) - 1)); s.mappa.append(M)
        Voce.__init__(s, pz, coda=coda); s.righe = righe; s.ctrl = ctrl
    def _q(s, n, x):
        for u, w, _ in s.sil.get(s.p[s.mappa[n][0][1]][0], []):
            if u - .05 <= x < w: x = w
        M = s.mappa[n]; a, k = [m for m in M if m[0] <= x + .03][-1] if x + .03 >= M[0][0] else M[0]; return s.seg[k][0] + max(0, x - a) / s.p[k][5]
    def I(s, n): return s.seg[s.mappa[n][0][1]][0]
    def F(s, n): return s.seg[s.mappa[n][-1][1]][1]
    def T(s, n, j=0, g=0): return s._q(n, s.bl[n][j][g][0])
    def P(s, parola, volta=1):
        c = 0
        for n, r in enumerate(s.righe):
            if r[0] == 'muto': continue
            a, b = s.mappa[n][0][0], None; k = s.mappa[n][-1][1]; b = s.p[k][2]; a -= .0
            for w in s.ctrl[r[0]]['parole']:
                if a - 1.1 <= w[1] <= b and _n(w[0]) == _n(parola):
                    c += 1
                    if c == volta: return s._q(n, w[1])
        raise KeyError(parola)
    def gruppi(s):
        g = []
        for n, r in enumerate(s.righe):
            if r[0] == 'muto': continue
            z = [(s._q(n, a), tx) for L in s.bl[n] for a, tx, _ in L]
            for q, (a, tx) in enumerate(z): g.append([a - .03, z[q + 1][0] - .03 if q + 1 < len(z) else s.F(n) + .1, tx])
        return g
