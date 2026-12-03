# Revisión independiente del Lema INS. Solo biblioteca estándar.
# Escrito desde las definiciones de RESULTADO.md y H4R, sin leer los .py de la carpeta.
import random, sys, itertools

def P(x, y):
    return (x, y) if x < y else (y, x)

# ---------- configuraciones ----------
class Conf:
    """Puntos de R, posición de cada par, tipo de cada posición (L o fantasma)."""
    def __init__(self):
        self.pos = {}      # par -> id
        self.isL = {}      # id -> bool
        self.free = []     # ids de puntos libres de L
        self.nid = 0
        self.pts = []
    def newid(self, isL):
        i = self.nid; self.nid += 1; self.isL[i] = isL; return i
    def p(self, x, y):
        return self.pos[P(x, y)]

def gen_conf(n, nfus, triple=False, rng=random):
    c = Conf(); c.pts = list(range(n))
    pairs = [P(x, y) for x, y in itertools.combinations(range(n), 2)]
    used = set(); groups = []
    sizes = [2] * nfus
    if triple:
        sizes = [3] + [2] * (nfus - 1)
    for sz in sizes:
        for _ in range(200):
            g = rng.sample(pairs, sz)
            pts = [v for pr in g for v in pr]
            if len(set(pts)) == 2 * sz and not any(pr in used for pr in g):
                groups.append(g); used.update(g); break
        else:
            return None
    for g in groups:
        i = c.newid(True)
        for pr in g:
            c.pos[pr] = i
    for pr in pairs:
        if pr not in c.pos:
            c.pos[pr] = c.newid(rng.random() < 0.6)
    for _ in range(rng.randint(0, 3)):
        c.free.append(c.newid(True))
    return c

def add_private(c, e, reuse_free=False, rng=random):
    """Agrega el punto e con rectas privadas. Puede reusar puntos libres de L como f_x."""
    c.pts = c.pts + [e]
    for x in c.pts:
        if x == e:
            continue
        if reuse_free and c.free and rng.random() < 0.5:
            i = c.free.pop(rng.randrange(len(c.free)))
        else:
            i = c.newid(rng.random() < 0.6)
        c.pos[P(e, x)] = i

def positions_in_use(c, pts):
    s = set()
    for x, y in itertools.combinations(pts, 2):
        s.add(c.p(x, y))
    return s

# ---------- chequeo numérico de (F) y (NA) ----------
def stages(c, sig):
    k = len(sig)
    return [{sig[t]: c.p(sig[s], sig[t]) for t in range(s + 1, k)} for s in range(k)]

def check(c, sig, om, a):
    """Devuelve (okF, okNA, lista de fallas). om contiene todas las posiciones usadas."""
    k = len(sig); st = stages(c, sig); idx = {x: i for i, x in enumerate(om)}
    assert len(idx) == len(om)
    for s in range(k):
        for x, q in st[s].items():
            assert q in idx, ("posición faltante", q)
    okF = okNA = True; fails = []
    for s in range(k - 1):
        delta = [0] * len(om)
        for x, q in st[s].items():
            delta[idx[q]] += a[x]
        for x, q in st[s + 1].items():
            delta[idx[q]] -= a[x]
        pref = [0]
        for d in delta:
            pref.append(pref[-1] + d)
        dn = a[sig[s + 1]]
        for i in range(1, len(om) + 1):
            if not (0 <= pref[i] <= dn):
                okF = False; fails.append(("F", s, i, pref[i], dn))
        for t in range(s + 2, k):
            x = sig[t]; anc = st[s][x]
            if pref[idx[anc]] + a[x] > dn:
                okNA = False; fails.append(("NA", s, x, pref[idx[anc]], a[x], dn))
    return okF, okNA, fails

def check_gap_NA(c, sig, om, a, s):
    k = len(sig); st = stages(c, sig); idx = {x: i for i, x in enumerate(om)}
    delta = [0] * len(om)
    for x, q in st[s].items(): delta[idx[q]] += a[x]
    for x, q in st[s + 1].items(): delta[idx[q]] -= a[x]
    pref = [0]
    for d in delta: pref.append(pref[-1] + d)
    dn = a[sig[s + 1]]
    return all(pref[idx[st[s][sig[t]]]] + a[sig[t]] <= dn for t in range(s + 2, k))

# ---------- búsqueda de omega para sigma fijo ----------
def search_omega(c, sig, a, na=True, rng=random, budget=200000, want=None):
    """DFS sobre subconjuntos. want(om) filtra soluciones (para buscar casos con NA fallando)."""
    k = len(sig); st = stages(c, sig)
    ps = sorted(positions_in_use(c, sig)); m = len(ps); ix = {q: i for i, q in enumerate(ps)}
    delta = [[0] * (k - 1) for _ in range(m)]
    anc = [[] for _ in range(m)]   # (s, t)
    for s in range(k - 1):
        for x, q in st[s].items(): delta[ix[q]][s] += a[x]
        for x, q in st[s + 1].items(): delta[ix[q]][s] -= a[x]
        for t in range(s + 2, k):
            anc[ix[st[s][sig[t]]]].append((s, a[sig[t]]))
    dn = [a[sig[s + 1]] for s in range(k - 1)]
    dead = set(); cnt = [0]; order = []
    def rec(mask, D):
        if mask == (1 << m) - 1:
            om = [ps[i] for i in order]
            return want is None or want(om)
        if mask in dead or cnt[0] > budget:
            return False
        cnt[0] += 1
        cand = [i for i in range(m) if not mask >> i & 1]; rng.shuffle(cand)
        for i in cand:
            if na and any(D[s] + w > dn[s] for s, w in anc[i]):
                continue
            ND = [D[s] + delta[i][s] for s in range(k - 1)]
            if all(0 <= ND[s] <= dn[s] for s in range(k - 1)):
                order.append(i)
                if rec(mask | 1 << i, ND):
                    return True
                order.pop()
        if want is None:
            dead.add(mask)
        return False
    if rec(0, [0] * (k - 1)):
        return [ps[i] for i in order]
    return None

# ---------- construcción del Lema INS ----------
def ins(c, sigp, omp, e, j):
    """sigp = (r_1..r_n), e se inserta después de r_j (1 <= j <= n)."""
    n = len(sigp); f = {x: c.p(e, x) for x in sigp}
    fs = set(f.values())
    base = [q for q in omp if q not in fs]
    rj = sigp[j - 1]
    before = {c.p(rj, sigp[t]): f[sigp[t]] for t in range(j, n)}
    assert len(before) == n - j
    om = [f[sigp[i]] for i in range(j)]
    for q in base:
        if q in before:
            om.append(before[q])
        om.append(q)
    sig = sigp[:j] + [e] + sigp[j:]
    return sig, om

# ---------- chequeo directo del Lema 4 (pila de mismo orden) ----------
def lema4(c, sig, om, a, aL):
    k = len(sig); st = stages(c, sig)
    def comp(s):
        if s >= k:
            m = {}
        else:
            m = {q: a[x] for x, q in st[s].items()}
        out = []
        for q in om:
            w = m.get(q, 0) + (aL[q] if c.isL.get(q) else 0)
            if w > 0:
                out.append(w)
        return out
    for s in range(k - 1):
        A = comp(s); B = comp(s + 1); dl = a[sig[s + 1]]
        assert sum(A) - sum(B) == dl
        cutsA = set(itertools.accumulate(A[:-1]))
        for lp in itertools.accumulate(B[:-1]):
            if not any(lp <= l <= lp + dl for l in cutsA):
                return False
    return True
