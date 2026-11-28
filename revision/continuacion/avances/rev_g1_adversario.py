# Grupo 1, adversario: (1) composición distinta en cada fila de una torre (rompe la regla de apoyo);
# (2) el ideal de torres aplicado a un TD con un punto quitado (rayos desiguales, fuera del teorema).
import os, sys, random
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from rev_nucleo import *
import rev_g1 as G1
from collections import Counter
rng = random.Random(1)
st = Counter()
for (t, g) in [(3, 3), (3, 4), (4, 4), (3, 5), (4, 5), (5, 5)]:
    pts, lines, c = td_affine(t, g)
    for a in (1, 2):
        w = {p: 1 for p in pts}; w[c] = a
        h = hvec_count(w, lines)
        N = G1.matriz(t - 1, g)
        for rep in range(20):
            W = t * g
            E = G1.escalera([g] * t)
            U = set()
            for y in range((t - 1) * g):
                j = y // g + 1
                for aa in range(t - j):
                    parts = []
                    for ww in range(1, g + 1):
                        parts += [ww] * N.get((ww, t - 1 - aa), 0)
                    rng.shuffle(parts)
                    x0 = aa * g
                    for ww in parts:
                        x0 += ww; U.add((x0 - 1, y))
            d = G1.dist_def(E, U)
            ok, why = verify(G1.gamma(E, d, W, a), h)
            st["filas libres: " + ("ok" if ok else "falla")] += 1
print(dict(st))
# (2) quitar un punto no central: el ideal de torres(t,g) ya no puede servir (otro n); se prueba
# el de la proposición 2 con el perfil real: no aplica. Se informa sólo la diferencia de h.
pts, lines, c = td_affine(3, 4)
w = {p: 1 for p in pts if p != 0}; w[c] = 2
Ls = restrict(list(w), lines)
print("TD(3,4) menos un punto: h", hvec_count(w, Ls)[:5], "(la proposición 2 no aplica: g no divide b_w)")
