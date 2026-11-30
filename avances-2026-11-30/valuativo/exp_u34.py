"""U_{3,4} con pesos (1,2,2,2): degeneracion valuativa de K."""
import random, sys
from valuativo import *

p = 101
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
a = [1, 2, 2, 2]
n = sum(a)
encontrados = 0
for intento in range(20):
    c = [[random.randint(0, 4) for _ in range(3)] for _ in range(4)]
    V = [[p ** c[i][k] * random.randint(1, p - 1) for k in range(3)] for i in range(4)]
    h, L = hvec(V, a)
    if len(L) != 6:
        continue
    Kt = K_por_grado(V, a, L, n)
    assert all(len(Kt[t]) == T(t) - (h[t] if t < len(h) else 0) for t in range(n - 1)), "Hilbert"
    res = {}
    for w1 in range(-6, 7):
        for w2 in range(-6, 7):
            w = (w1, w2, 0)
            ok, ini = ideal_inicial(Kt, w, p, n)
            if not ok:
                res[w] = 'nm'
                continue
            est = estandar(ini, n)
            mal = defecto(est, n)
            res[w] = len(mal)
    puros = [w for w, x in res.items() if x == 0]
    nm = sum(1 for x in res.values() if x == 'nm')
    print(intento, 'apices', c, 'w puros:', len(puros), 'no monomiales:', nm, 'muestra:', puros[:4], flush=True)
    encontrados += bool(puros)
print('realizaciones con algun w puro:', encontrados)
