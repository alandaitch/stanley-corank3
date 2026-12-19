# Pruebas simbólicas (Lema de cámara) para el núcleo de G1 y para la herencia de cámaras.
import random, sys, itertools, time
sys.path.insert(0, __import__('os').path.dirname(__file__))
from revision_ins import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 7
rng = random.Random(seed)
T0 = time.time()

def nonneg(v):
    """v[i] = coeficiente de a(sig[i]). Cámara a(sig[1]) >= ... >= a(sig[k-1]) > 0, a(sig[0]) libre."""
    if v[0] != 0:
        return False
    s = 0
    for x in v[1:]:
        s += x
        if s < 0:
            return False
    return True

def check_sym(c, sig, om):
    k = len(sig); st = stages(c, sig); idx = {q: i for i, q in enumerate(om)}
    pos_in_sig = {x: i for i, x in enumerate(sig)}
    def unit(i):
        v = [0] * k; v[i] = 1; return v
    okF = okNA = True
    for s in range(k - 1):
        delta = [[0] * k for _ in om]
        for x, q in st[s].items(): delta[idx[q]][pos_in_sig[x]] += 1
        for x, q in st[s + 1].items(): delta[idx[q]][pos_in_sig[x]] -= 1
        pref = [[0] * k]
        for d in delta: pref.append([u + w for u, w in zip(pref[-1], d)])
        dn = unit(s + 1)
        for i in range(1, len(om) + 1):
            if not nonneg(pref[i]) or not nonneg([u - w for u, w in zip(dn, pref[i])]):
                okF = False
        for t in range(s + 2, k):
            D = pref[idx[st[s][sig[t]]]]
            if not nonneg([u - w - z for u, w, z in zip(dn, D, unit(t))]):
                okNA = False
    return okF, okNA

def search_sym(c, sig, budget=100000):
    k = len(sig); st = stages(c, sig); pis = {x: i for i, x in enumerate(sig)}
    ps = sorted(positions_in_use(c, sig)); m = len(ps); ix = {q: i for i, q in enumerate(ps)}
    delta = [[[0] * k for _ in range(k - 1)] for _ in range(m)]
    anc = [[] for _ in range(m)]
    for s in range(k - 1):
        for x, q in st[s].items(): delta[ix[q]][s][pis[x]] += 1
        for x, q in st[s + 1].items(): delta[ix[q]][s][pis[x]] -= 1
        for t in range(s + 2, k): anc[ix[st[s][sig[t]]]].append((s, t))
    def unit(i):
        v = [0] * k; v[i] = 1; return v
    dead = set(); order = []; cnt = [0]
    def ok(Ds, s):
        return nonneg(Ds) and nonneg([u - w for u, w in zip(unit(s + 1), Ds)])
    def rec(mask, D):
        if mask == (1 << m) - 1: return True
        if mask in dead or cnt[0] > budget: return False
        cnt[0] += 1
        cand = [i for i in range(m) if not mask >> i & 1]; rng.shuffle(cand)
        for i in cand:
            if any(not nonneg([u - w - z for u, w, z in zip(unit(s + 1), D[s], unit(t))]) for s, t in anc[i]):
                continue
            ND = [[u + w for u, w in zip(D[s], delta[i][s])] for s in range(k - 1)]
            if all(ok(ND[s], s) for s in range(k - 1)):
                order.append(i)
                if rec(mask | 1 << i, ND): return True
                order.pop()
        dead.add(mask); return False
    if rec(0, [[0] * k for _ in range(k - 1)]):
        return [ps[i] for i in order]
    return None

# ---------- 1. núcleo de G1, simbólico ----------
c = Conf(); p, q, r, s = 0, 1, 2, 3; c.pts = [p, q, r, s]
A = c.newid(True); c.pos[P(p, q)] = A; c.pos[P(r, s)] = A
u = {}
for x, y in [(p, s), (q, s), (q, r), (p, r)]:
    u[(x, y)] = c.newid(True); c.pos[P(x, y)] = u[(x, y)]
om_g1 = [u[(p, s)], u[(q, s)], A, u[(q, r)], u[(p, r)]]
print('G1 núcleo simbólico (F, NA):', check_sym(c, [p, q, r, s], om_g1))
# valores de D, a mano vs programa
for sname, wts in [('pesos (q,r,s)=(9,5,2)', {p: 1, q: 9, r: 5, s: 2})]:
    st = stages(c, [p, q, r, s]); idx = {x: i for i, x in enumerate(om_g1)}
    for t in range(3):
        delta = [0] * 5
        for x, qq in st[t].items(): delta[idx[qq]] += wts[x]
        for x, qq in st[t + 1].items(): delta[idx[qq]] -= wts[x]
        print('  transición', t, list(itertools.accumulate(delta)), sname)

# ---------- 2. G1 completo, numérico, con Lema 4 ----------
g1c = g1f = g1l = 0
while g1c < 3000:
    n = rng.randint(4, 12)
    c = Conf(); c.pts = list(range(n))
    A = c.newid(True); c.pos[P(0, 1)] = A; c.pos[P(2, 3)] = A
    for x, y in itertools.combinations(range(n), 2):
        if P(x, y) not in c.pos: c.pos[P(x, y)] = c.newid(rng.random() < 0.6)
    for _ in range(rng.randint(0, 3)): c.free.append(c.newid(True))
    hi = rng.choice([3, 10, 1000])
    a = {x: rng.randint(1, hi) for x in c.pts}
    # nombres: q el más pesado de los cuatro, p su pareja, a(r) >= a(s)
    four = [0, 1, 2, 3]; rng.shuffle(four)
    qq = max(four, key=lambda x: a[x]); pp = {0: 1, 1: 0, 2: 3, 3: 2}[qq]
    rr, ss = sorted([x for x in four if x not in (pp, qq)], key=lambda x: -a[x])
    sig = [pp, qq, rr, ss]
    om = [c.p(pp, ss), c.p(qq, ss), A, c.p(qq, rr), c.p(pp, rr)]
    privs = list(range(4, n)); rng.shuffle(privs)
    for e in privs:
        # rango: después de los r_i (i>=2) más pesados, antes de los más livianos
        j = 1
        while j < len(sig) and a[sig[j]] >= a[e] and not (a[sig[j]] == a[e] and rng.random() < 0.5):
            j += 1
        sig, om = ins(c, sig, om, e, j)
    for fq in c.free: om.insert(rng.randrange(len(om) + 1), fq)
    okF, okNA, fl = check(c, sig, om, a)
    rest = [a[x] for x in sig[1:]]
    assert sig[0] == pp and all(rest[i] >= rest[i + 1] for i in range(len(rest) - 1))
    g1c += 1; g1f += not (okF and okNA)
    aL = {x: rng.randint(1, 30) for x in om if c.isL.get(x)}
    g1l += not lema4(c, sig, om, a, aL)
print('G1 numérico: casos', g1c, 'fallas', g1f, 'fallas Lema 4', g1l)

# ---------- 3. herencia de cámara con varias inserciones ----------
def rand_core():
    while True:
        n = rng.randint(4, 6); nf = rng.choice([0, 1, 2, 2]); tr = (n == 6 and rng.random() < 0.2)
        c = gen_conf(n, nf, tr, rng)
        if c: return c
hc = hf = hs = 0; distinct = 0
while time.time() - T0 < 80 and hc < 20000:
    c = rand_core(); nc = len(c.pts)
    nq = rng.randint(1, 4)
    order = list(range(nc + nq)); rng.shuffle(order)     # orden total de pesos, de mayor a menor
    rank = {x: i for i, x in enumerate(order)}
    r1 = rng.choice(c.pts)
    sigp = [r1] + sorted([x for x in c.pts if x != r1], key=lambda x: rank[x])
    omp = search_sym(c, sigp, budget=30000)
    if omp is None: hs += 1; continue
    assert check_sym(c, sigp, omp) == (True, True)
    privs = list(range(nc, nc + nq))
    for e in privs: add_private(c, e, rng=rng)
    finals = set()
    for rep in range(3):
        sig, om = list(sigp), list(omp)
        pv = list(privs); rng.shuffle(pv)
        for e in pv:
            j = 1
            while j < len(sig) and rank[sig[j]] < rank[e]: j += 1
            sig, om = ins(c, sig, om, e, j)
        okF, okNA = check_sym(c, sig, om)
        hc += 1; hf += not (okF and okNA)
        finals.add(tuple(om))
    distinct += len(finals) > 1
print('Herencia de cámara: casos', hc, 'fallas', hf, 'núcleos sin fila en el presupuesto', hs,
      'núcleos donde el orden de inserción cambia omega', distinct)
print('tiempo', round(time.time() - T0, 1))
