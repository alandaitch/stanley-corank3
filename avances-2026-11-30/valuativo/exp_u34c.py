"""U_{3,4}(1,2,2,2): w cerca de 0 con ternas 2,3,4 arcoiris en 0 (condicion necesaria)."""
import random, sys
from valuativo import *
from collections import Counter
p = 101
random.seed(int(sys.argv[1]))
a = [1, 2, 2, 2]; n = 7
tot = Counter(); ejemplos = []
for intento in range(int(sys.argv[2])):
    # v2 domina en x, v3 en y, v4 en z (en w = 0); v1 domina en x
    E = [[0, random.randint(1, 4), random.randint(1, 4)],
         [0, random.randint(1, 4), random.randint(1, 4)],
         [random.randint(1, 4), 0, random.randint(1, 4)],
         [random.randint(1, 4), random.randint(1, 4), 0]]
    V = [[p ** E[i][k] * random.randint(1, p - 1) for k in range(3)] for i in range(4)]
    h, L = hvec(V, a)
    if len(L) != 6: continue
    Kt = K_por_grado(V, a, L, n)
    for w in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (-1, 0, 0), (0, -1, 0), (2, 1, 0), (1, 2, 0)]:
        ok, ini = ideal_inicial(Kt, w, p, n)
        if not ok:
            tot['nm'] += 1; continue
        d = len(defecto(estandar(ini, n), n))
        tot[d] += 1
        if d == 0 and len(ejemplos) < 3:
            ejemplos.append((E, w, sorted(ini[4])))
print(dict(tot))
for e in ejemplos: print(e)
