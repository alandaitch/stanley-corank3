# Teorema 10.5': con u0 >= r_1, A(u0) >= b_ext + 1 (S' con L0' máxima, a0 >= 2). Catálogo y PG al azar.
import pickle, random, time, sys
from rv_core import dprima, pisos, medidas, A
from rv_geo import completar, perfil, pg2
def caso(m, L, L0, o):
    K, x, ms = perfil(m, L, L0)
    if K < 2 or x < 2: return None
    run = dprima(K, x, ms); ch = run["cadenas"]
    orden = list(range(len(ch))) if o == 0 else sorted(range(len(ch)), key=lambda i: (-ch[i][0], -i))
    med = medidas(K, x, run, pisos(K, x, ch, orden))
    be = sum(1 for y in L if y != L0 and not (y & L0))
    return A(med, med["r"][1]) >= be + 1
tot = mal = 0
cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
for m in cat:
    for largas in cat[m]:
        if any(len(y) == m for y in largas): continue
        L = completar(m, largas); big = max(len(y) for y in L)
        for L0 in [y for y in L if len(y) == big]:
            for o in (0, 1):
                r = caso(m, L, L0, o)
                if r is None: continue
                tot += 1; mal += not r
rng = random.Random(1); t0 = time.time(); planos = {q: pg2(q) for q in (5, 7, 11)}
while time.time() - t0 < 40:
    q = rng.choice((5, 7, 11)); pts, lines = planos[q]
    k = rng.randint(10, min(len(pts), 80)); sub = sorted(rng.sample(range(len(pts)), k))
    idx = {p: i for i, p in enumerate(sub)}
    LS = [frozenset(idx[p] for p in y if p in idx) for y in lines]; LS = [y for y in LS if len(y) >= 2]
    if any(len(y) == k for y in LS): continue
    big = max(len(y) for y in LS); L0 = rng.choice([y for y in LS if len(y) == big])
    r = caso(k, LS, L0, rng.randint(0, 1))
    if r is None: continue
    tot += 1; mal += not r
print("10.5': casos", tot, "fallas", mal)
