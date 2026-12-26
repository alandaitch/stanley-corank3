import random, sys
from valuativo import *
from collections import Counter
a = [int(x) for x in sys.argv[1].split(',')]; p = int(sys.argv[2]); NR = int(sys.argv[3]); R = int(sys.argv[4])
n = sum(a); rng = random.Random(11)
tot = Counter()
for intento in range(NR):
    E = [[rng.randint(0, 3) for _ in range(3)] for _ in range(4)]
    V = [[p ** E[i][k] * (rng.randint(0, 40) * p + rng.randint(1, p - 1)) for k in range(3)] for i in range(4)]
    h, L = hvec(V, a)
    if len(L) != 6: continue
    Kt = K_por_grado(V, a, L, n)
    for w1 in range(-R, R + 1):
        for w2 in range(-R, R + 1):
            ok, ini = ideal_inicial(Kt, (w1, w2, 0), p, n)
            if not ok: tot['nm'] += 1; continue
            assert controles(ini, h, n) == 'ok'
            tot[len(defecto(estandar(ini, n), n))] += 1
print(a, 'p', p, 'h', h, dict(sorted(tot.items(), key=lambda x: str(x[0]))), flush=True)
