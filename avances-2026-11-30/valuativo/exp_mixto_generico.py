"""U_{3,5}(1,2,2,3,3): valuaciones y pesos w mas genericos (menos paredes)."""
import random, sys, time
from valuativo import *
from collections import Counter
a = [1, 2, 2, 3, 3]; p = int(sys.argv[1]); NR = int(sys.argv[2]); NW = int(sys.argv[3])
m = len(a); n = sum(a); rng = random.Random(p * 977)
tot = Counter(); t0 = time.time()
for intento in range(NR):
    E = [[rng.randint(0, 12) for _ in range(3)] for _ in range(m)]
    V = [[p ** E[i][k] * (rng.randint(0, 40) * p + rng.randint(1, p - 1)) for k in range(3)] for i in range(m)]
    h, L = hvec(V, a)
    if len(L) != m * (m - 1) // 2: continue
    Kt = K_por_grado(V, a, L, n)
    for _ in range(NW):
        w = (rng.randint(-20, 20), rng.randint(-20, 20), 0)
        ok, ini = ideal_inicial(Kt, w, p, n)
        if not ok: tot['nm'] += 1; continue
        assert controles(ini, h, n) == 'ok'
        d = len(defecto(estandar(ini, n), n)); tot[d] += 1
        if d == 0: print('PURO', p, E, w, flush=True)
    print('p', p, 'real', intento, dict(sorted(tot.items(), key=lambda x: str(x[0]))), '%.0fs' % (time.time() - t0), flush=True)
print('RESUMEN p', p, 'min defecto', min([k for k in tot if k != 'nm'], default=None), dict(tot))
