"""U_{3,4}: distribucion de defectos con valuaciones finas, y control con pesos 1."""
import random, sys
from valuativo import *
from collections import Counter

p = 101
random.seed(7)
for a in ([1, 1, 1, 1], [1, 1, 1, 2], [1, 2, 2, 2], [2, 2, 2, 2]):
    n = sum(a)
    tot = Counter()
    for intento in range(4):
        c = [[random.randint(0, 30) for _ in range(3)] for _ in range(4)]
        V = [[p ** c[i][k] * random.randint(1, p - 1) for k in range(3)] for i in range(4)]
        h, L = hvec(V, a)
        Kt = K_por_grado(V, a, L, n)
        for _ in range(60):
            w = (random.randint(-60, 60), random.randint(-60, 60), 0)
            ok, ini = ideal_inicial(Kt, w, p, n)
            if not ok:
                tot['nm'] += 1
                continue
            est = estandar(ini, n)
            tot[len(defecto(est, n))] += 1
    print(a, 'h =', h, dict(tot), flush=True)
