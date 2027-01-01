# Pruebas de la revisión. Uso: python3 revision_pruebas.py [semilla]
import random, sys, itertools, time, copy
sys.path.insert(0, __import__('os').path.dirname(__file__))
from revision_ins import *

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)
T0 = time.time()

def rand_weights(pts, hi):
    return {x: rng.randint(1, hi) for x in pts}

def sigma_decr(r1, pts, a):
    rest = [x for x in pts if x != r1]
    rng.shuffle(rest)
    rest.sort(key=lambda x: -a[x])
    return [r1] + rest

def valid_js(sigp, a, ae):
    n = len(sigp); out = []
    for j in range(1, n + 1):
        i1 = all(ae <= a[sigp[i]] for i in range(1, j))
        i2 = all(ae >= a[sigp[t]] for t in range(j, n))
        if i1 and i2:
            out.append(j)
    return out

def with_free(c, om):
    om = list(om)
    for q in c.free:
        if q not in om:
            om.insert(rng.randrange(len(om) + 1), q)
    return om

def rand_core(nmin=4, nmax=7):
    while True:
        n = rng.randint(nmin, nmax)
        r = rng.random()
        if r < 0.2: nf, tr = 0, False
        elif r < 0.5: nf, tr = 1, False
        elif r < 0.85: nf, tr = 2, False
        elif r < 0.93: nf, tr = 1, True
        else: nf, tr = 2, True
        if tr and n < 6: continue
        if nf == 2 and tr and n < 6: continue
        c = gen_conf(n, nf, tr, rng)
        if c is not None:
            return c, (n, nf, tr)

stats = {}
def inc(k, v=1):
    stats[k] = stats.get(k, 0) + v

# ---------- A: hipótesis verdaderas, una inserción ----------
fallasA = []
while stats.get('A_casos', 0) < 1500 and time.time() - T0 < 50:
    c, tag = rand_core()
    a = rand_weights(c.pts, rng.choice([4, 10, 100]))
    r1 = rng.choice(c.pts)
    sigp = sigma_decr(r1, c.pts, a)
    omp = search_omega(c, sigp, a, na=True, rng=rng, budget=20000)
    if omp is None:
        inc('A_sin_fila'); continue
    omp = with_free(c, omp)
    okF, okNA, _ = check(c, sigp, omp, a)
    assert okF and okNA
    e = len(c.pts)
    add_private(c, e, reuse_free=True, rng=rng)
    a[e] = rng.randint(1, max(a.values()) + 2)
    js = valid_js(sigp, a, a[e])
    assert js
    j = rng.choice(js)
    sig, om = ins(c, sigp, omp, e, j)
    om = with_free(c, om)
    okF, okNA, fl = check(c, sig, om, a)
    inc('A_casos')
    if j == 1: inc('A_j1')
    if j == len(sigp): inc('A_jn')
    if not (okF and okNA):
        fallasA.append((tag, sigp, j, fl[:3]))
    aL = {q: rng.randint(1, 30) for q in om if c.isL.get(q)}
    if not lema4(c, sig, om, a, aL):
        inc('A_lema4_falla')
print('A', stats.get('A_casos'), 'fallas', len(fallasA), 'j=1', stats.get('A_j1'), 'j=n', stats.get('A_jn'),
      'sin fila', stats.get('A_sin_fila', 0), 'lema4 fallas', stats.get('A_lema4_falla', 0))
for x in fallasA[:5]: print('  ', x)

# ---------- B: cada hipótesis violada por separado ----------
def run_viol(kind, ncases, tlim):
    t1 = time.time(); cas = fF = fNA = 0; ej = None
    while cas < ncases and time.time() - t1 < tlim:
        c, tag = rand_core(4, 6)
        a = rand_weights(c.pts, rng.choice([10, 100]))
        r1 = rng.choice(c.pts)
        sigp = sigma_decr(r1, c.pts, a); n = len(sigp)
        if kind == 'I3':
            # (F) sí, (NA) falla en algún hueco j
            omp = None
            for _ in range(3):
                bad = []
                def want(om):
                    g = [s for s in range(n - 2) if not check_gap_NA(c, sigp, om, a, s)]
                    if g: bad[:] = g; return True
                    return False
                omp = search_omega(c, sigp, a, na=False, rng=rng, budget=4000, want=want)
                if omp: break
            if omp is None: continue
            s = rng.choice(bad); j = s + 1   # hueco j (1-based) = s (0-based)
            lo = a[sigp[j]]; hi = a[sigp[j - 1]] if j >= 2 else lo + 5
            ae = rng.randint(lo, hi)
        else:
            omp = search_omega(c, sigp, a, na=True, rng=rng, budget=20000)
            if omp is None: continue
            # elegir ae y j que violen solo una hipótesis
            ae = rng.randint(1, max(a.values()) + 2)
            cand = []
            for j in range(1, n + 1):
                i1 = all(ae <= a[sigp[i]] for i in range(1, j))
                i2 = all(ae >= a[sigp[t]] for t in range(j, n))
                if kind == 'I1' and not i1 and i2: cand.append(j)
                if kind == 'I2' and i1 and not i2: cand.append(j)
            if not cand: continue
            j = rng.choice(cand)
        e = n; add_private(c, e, rng=rng); a[e] = ae
        if kind != 'I3':
            assert check(c, sigp, omp, a)[1]
        sig, om = ins(c, sigp, omp, e, j)
        okF, okNA, fl = check(c, sig, om, a)
        cas += 1; fF += (not okF); fNA += (not okNA)
        if not okF and ej is None:
            ej = dict(tag=tag, sigp=sigp, omp=omp, a=dict(a), j=j, falla=fl[0],
                      pos={k: v for k, v in c.pos.items()})
    return cas, fF, fNA, ej

for kind in ['I1', 'I2', 'I3']:
    cas, fF, fNA, ej = run_viol(kind, 400, 25)
    print('B', kind, 'casos', cas, 'falla (F)', fF, 'falla (NA)', fNA)
    if ej: print('   ejemplo:', ej)

# ---------- C: Hechos 1 y 3 sobre soluciones de (F) sin (NA) ----------
h1 = h3 = h1f = h3f = 0
t1 = time.time()
while time.time() - t1 < 15:
    c, tag = rand_core(4, 6)
    a = rand_weights(c.pts, 20)
    sig = sigma_decr(rng.choice(c.pts), c.pts, a)
    om = search_omega(c, sig, a, na=False, rng=rng, budget=5000)
    if om is None: continue
    st = stages(c, sig); idx = {q: i for i, q in enumerate(om)}; k = len(sig)
    for s in range(k - 1):
        delta = [0] * len(om)
        for x, q in st[s].items(): delta[idx[q]] += a[x]
        for x, q in st[s + 1].items(): delta[idx[q]] -= a[x]
        pref = [0]
        for d in delta: pref.append(pref[-1] + d)
        h3 += 1
        if pref[idx[st[s][sig[s + 1]]]] != 0: h3f += 1
        arrive = set(st[s + 1].values())
        for t in range(s + 2, k):
            q = st[s][sig[t]]
            if q not in arrive:
                h1 += 1
                if pref[idx[q]] + a[sig[t]] > a[sig[s + 1]]: h1f += 1
print('C Hecho3', h3, 'fallas', h3f, '| Hecho1', h1, 'fallas', h1f)

# ---------- D: varias inserciones por rango, orden al azar, Lema 4 ----------
dc = df = dl = 0
t1 = time.time()
while time.time() - t1 < 30:
    c, tag = rand_core(4, 6)
    ncore = len(c.pts)
    q = rng.randint(1, 5)
    allpts = list(range(ncore + q))
    a = rand_weights(allpts, rng.choice([5, 50]))
    r1 = rng.choice(c.pts)
    sigp = sigma_decr(r1, c.pts, a)
    omp = search_omega(c, sigp, a, na=True, rng=rng, budget=20000)
    if omp is None: continue
    sig, om = sigp, with_free(c, omp)
    privs = list(range(ncore, ncore + q)); rng.shuffle(privs)
    for e in privs:
        add_private(c, e, reuse_free=True, rng=rng)
        js = valid_js(sig, a, a[e])
        sig, om = ins(c, sig, om, e, rng.choice(js))
    om = with_free(c, om)
    okF, okNA, fl = check(c, sig, om, a)
    dc += 1; df += not (okF and okNA)
    aL = {x: rng.randint(1, 30) for x in om if c.isL.get(x)}
    dl += not lema4(c, sig, om, a, aL)
print('D casos', dc, 'fallas (F)/(NA)', df, 'fallas Lema 4', dl)
print('tiempo', round(time.time() - T0, 1))

# ---------- E: hueco (e, r_{j+1}) cuando el segmento anterior a f_{r_t} es B ----------
ec = eB = ef = 0
t1 = time.time()
while time.time() - t1 < 10:
    c, tag = rand_core(4, 6)
    a = rand_weights(c.pts, 10)
    sigp = sigma_decr(rng.choice(c.pts), c.pts, a); n = len(sigp)
    omp = search_omega(c, sigp, a, na=True, rng=rng, budget=5000)
    if omp is None: continue
    e = n; add_private(c, e, rng=rng); a[e] = rng.randint(1, 12)
    j = rng.choice(valid_js(sigp, a, a[e]))
    if j >= n - 1: continue
    sig, om = ins(c, sigp, omp, e, j)
    Bset = {c.p(e, sigp[i]) for i in range(j)}
    hit = any(om.index(c.p(e, sigp[t])) > 0 and om[om.index(c.p(e, sigp[t])) - 1] in Bset for t in range(j + 1, n))
    ec += 1
    if hit:
        eB += 1
        okF, okNA, _ = check(c, sig, om, a); ef += not (okF and okNA)
print('E casos', ec, 'con f_{r_t} precedida por B', eB, 'fallas en esos', ef)
