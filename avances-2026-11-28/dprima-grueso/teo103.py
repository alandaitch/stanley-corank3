# Alcance del Teorema 10.3: regla de orden, etiquetas < x distintas y u0 >= max_j min(r_j, r_{j-1}).
# Cada caso que cumple las hipótesis se construye y se verifica contra h.
import sys, json, random, pickle
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import Geo, pg_lines, restrict, check_ideal, stack_ideal, target_h
from g0b import hipotesis, pisos_con_cola
from dprima import dprime_chains
from perfiles import lineas
from collections import Counter
st = Counter()
def uno(G):
    L0 = hipotesis(G)
    if L0 is None: return
    U = [p for p in L0 if G.w[p] == 1]; u0 = len(U)
    Lp = [L - set(U) for L in G.lines if len(L - set(U)) >= 2 and L != L0]
    Sp = [p for p in G.pts if p not in U]; n1 = len(Sp); K1 = len(L0) - u0; x = n1 - K1
    ch, why = dprime_chains(n1, K1, [len(L) for L in Lp if len(L) >= 3])
    fl = pisos_con_cola(n1, K1, ch, orden=True)
    st["hipotesis 9.1"] += 1
    lab = [l for c in ch for l in c if l < x]
    if len(lab) != len(set(lab)): return
    rs = [r for c, r in fl]
    v = [min(r, rp) for r, rp in zip(rs, [10**9] + rs[:-1])]
    if u0 < max(v): return
    st["hipotesis 10.3"] += 1
    E = sum(1 for L in G.lines if L != L0 and G.wl(L) == 5)
    pis, resto, rp = [], E, 10**9
    for comp, r in fl:
        s = min(r, rp, u0, resto); resto -= s; rp = r
        c = [2*y for y in comp]
        for i in range(s): c[len(c) - 1 - i] = 3
        pis.append((2, c + [1]*(u0 - s)))
    assert resto == 0
    st["ideal ok"] += check_ideal(stack_ideal(pis), target_h(G))[0]
cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
for m in range(5, 10):
    for trip in cat[m]:
        L = lineas(m, trip)
        if any(len(y) == m for y in L): continue
        for bits in range(1 << m):
            uno(Geo(range(m), [set(y) for y in L], {p: 1 + ((bits >> p) & 1) for p in range(m)}))
rng = random.Random(9)
for it in range(3000):
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    inf = [i for i, p in enumerate(P) if p[0] == 0]; af = [i for i, p in enumerate(P) if p[0] == 1]
    X = rng.sample(af, rng.randint(5, min(len(af), 14)))
    dirs = rng.sample(inf, rng.randint(3, len(inf))); nu = rng.randint(1, len(dirs) - 2)
    pts = X + dirs; w = {p: 2 for p in pts}
    for d in dirs[:nu]: w[d] = 1
    try: uno(Geo(pts, restrict(pts, lines), w))
    except AssertionError: pass
print(json.dumps(st))
