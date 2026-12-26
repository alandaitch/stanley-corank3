"""U_{3,4}(1,2,2,2) con valuacion 2-adica: hay in_w(K) puro?"""
import random, sys
from valuativo import *
from collections import Counter
p = int(sys.argv[3]) if len(sys.argv) > 3 else 2
random.seed(int(sys.argv[1]))
a = [1, 2, 2, 2]; n = 7
tot = Counter(); ejemplos = []
for intento in range(int(sys.argv[2])):
    E = [[random.randint(0, 3) for _ in range(3)] for _ in range(4)]
    V = [[p ** E[i][k] * (2 * random.randint(0, 40) + 1 if p == 2 else random.randint(1, p - 1)) for k in range(3)] for i in range(4)]
    h, L = hvec(V, a)
    if len(L) != 6: continue
    Kt = K_por_grado(V, a, L, n)
    for w1 in range(-4, 5):
        for w2 in range(-4, 5):
            w = (w1, w2, 0)
            ok, ini = ideal_inicial(Kt, w, p, n)
            if not ok:
                tot['nm'] += 1; continue
            d = len(defecto(estandar(ini, n), n))
            tot[d] += 1
            if d == 0 and len(ejemplos) < 4:
                ejemplos.append((E, w, sorted(set(monos(4)) - ini[4])))
print('p', p, dict(tot))
for e in ejemplos: print(e)
