# Control del núcleo propio: h por fórmula contra h por definición; D' propio en el catálogo.
import random, sys
from r2_nucleo import *
rng = random.Random(1)
dif = 0; tot = 0
for m in range(3, 8):
    for pts, lines in catalogo(m):
        for _ in range(3):
            w = {p: rng.choice([1, 2]) for p in pts}
            G = Geo(pts, lines, w)
            if G.n > 13: continue
            tot += 1
            if hvec(G) != hvec_def(G): dif += 1
print("h fórmula vs definición:", tot, "geometrías,", dif, "diferencias")
mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
ok = bad = 0
for m in range(3, mmax + 1):
    for pts, lines in catalogo(m):
        G = Geo(pts, lines, {p: 1 for p in pts})
        I = gamma_simple(G)
        if I is not None and verificar(I, hvec(G))[0]: ok += 1
        else: bad += 1
print("D' propio en catálogo m<=%d:" % mmax, ok, "correctos,", bad, "fallas")
for q in (3, 5, 7):
    pts, lines = pg(q)
    for _ in range(40):
        sub = rng.sample(pts, rng.randint(4, len(pts)))
        G = Geo(sub, lines, {p: 1 for p in sub})
        if not G.rank3(): continue
        I = gamma_simple(G)
        r = I is not None and verificar(I, hvec(G))[0]
        ok += r; bad += (not r)
print("con PG(2,q) al azar:", ok, "correctos,", bad, "fallas")
