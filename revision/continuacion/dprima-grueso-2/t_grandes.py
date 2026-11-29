# Conjeturas 10.2 y 10.9 en subconjuntos inducidos grandes de PG(2,q), q = 7, 8, 9 (20 a 60 puntos),
# sesgados hacia uniones de rectas de muchas direcciones.
import sys, json, random
from collections import Counter
from geo import pg2, restringir
from t_conj import lineas_todas, todas_L0, evaluar
rng = random.Random(int(sys.argv[1])); st = Counter(); tes = []
pgs = {q: pg2(q) for q in (7, 8, 9)}
for it in range(int(sys.argv[2])):
    q = rng.choice(list(pgs)); F, pts, idx, lines = pgs[q]
    if rng.random() < 0.5:
        S = set()
        for _ in range(rng.randint(3, q)): S |= set(rng.choice(lines))
        S = set(rng.sample(sorted(S), max(11, int(len(S) * rng.uniform(0.7, 1)))))
    else:
        S = set(rng.sample(range(len(pts)), rng.randint(20, min(60, len(pts) - 5))))
    sub = sorted(S)
    L = lineas_todas(len(sub), restringir(sub, lines))
    if any(len(y) == len(sub) for y in L): continue
    L0s = todas_L0(len(sub), L)
    for L0 in rng.sample(L0s, min(2, len(L0s))):
        evaluar(len(sub), L, L0, st, tes, f"PG{q}", combos=[("recorte", True, "primera")])
print(json.dumps(dict(sorted(st.items())), indent=0))
for t in tes[:6]:
    if t["c"] in ("10.2", "10.9"): print(json.dumps(t))
