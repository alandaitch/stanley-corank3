# Evidencia del autor: W <= floor(x/2) + C(J,2) en espacios reales. Catálogo hasta 10, PG al azar, redes.
import pickle, random, time, sys
from math import comb
from rv_core import dprima
from rv_geo import completar, perfil, pg2, ag2_red
def W_de(K, x, ms):
    run = dprima(K, x, ms)
    return sum(w - e for (e, w, c) in run["casilleros"]), run["nres"]
peor = None; tot = 0
cat = pickle.load(open("../../../catalog3_10.pkl", "rb"))
for m in cat:
    for largas in cat[m]:
        if any(len(y) == m for y in largas): continue
        L = completar(m, largas); big = max(len(y) for y in L)
        for L0 in [y for y in L if len(y) == big]:
            K, x, ms = perfil(m, L, L0); J = max(max(ms) - 1, 0)
            W, nr = W_de(K, x, ms); tot += 1
            v = W - (x // 2 + comb(J, 2))
            if peor is None or v > peor[0]: peor = (v, "cat", m, largas, nr, J)
rng = random.Random(int(sys.argv[1])); t0 = time.time()
planos = {q: pg2(q) for q in (5, 7, 11)}
while time.time() - t0 < float(sys.argv[2]):
    q = rng.choice((5, 7, 11)); pts, lines = planos[q]
    k = rng.randint(10, min(len(pts), 80)); sub = sorted(rng.sample(range(len(pts)), k))
    idx = {p: i for i, p in enumerate(sub)}
    LS = [frozenset(idx[p] for p in y if p in idx) for y in lines]; LS = [y for y in LS if len(y) >= 2]
    if any(len(y) == k for y in LS): continue
    big = max(len(y) for y in LS)
    for L0 in [y for y in LS if len(y) == big][:2]:
        K, x, ms = perfil(k, LS, L0); J = max(max(ms) - 1, 0)
        W, nr = W_de(K, x, ms); tot += 1
        v = W - (x // 2 + comb(J, 2))
        if v > peor[0]: peor = (v, "pg", q, k, nr, J)
print("casos", tot, "máximo de W - (floor(x/2)+C(J,2)):", peor)
