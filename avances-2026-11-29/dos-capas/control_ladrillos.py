# Control del Lema M (movimiento general) con sistemas al azar (sin programa entero).
# Genera espesores, ladrillos monótonos con nacimiento y pérdidas <= espesor, y exige sólo que quepan.
# Arma los pisos con ladrillos.disponer y controla la regla de ventanas en cada par de pisos.
import sys, random
from base import *
from ladrillos import disponer, datos
semilla, cuantos = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(semilla)
ok = mal = 0
intentos = 0
while ok + mal < cuantos:
    intentos += 1
    k = rng.randint(2, 9)
    taus = [rng.choice([1, 2]) for _ in range(k)]
    K = rng.randint(2, 7)
    n = K + sum(taus)
    _, W, T = datos(n, K, taus)
    cadenas = []
    for _ in range(rng.randint(0, 6)):
        b = rng.randint(1, k)
        et = []
        s = k
        tope = {v: (taus[v] if v < k else 99) for v in range(1, k + 1)}   # repeticiones por valor
        for v in range(k, b - 1, -1):
            for _ in range(rng.randint(0, min(tope[v], 2 if v < k else 3))):
                et.append(v)
        if et:
            cadenas.append((b, et))
    def tam(c, s):
        b, et = c
        s = max(s, b)
        return 1 + sum(1 for l in et if l >= s)
    if any(sum(tam(c, s) for c in cadenas) > W[s - 1] for s in range(1, k + 1)):
        continue
    try:
        fl = disponer(n, K, taus, cadenas)
    except AssertionError as e:
        mal += 1
        print("FALLA de armado", taus, K, cadenas, e)
        continue
    bien = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
    bien = bien and all(sum(c) == W[i] for i, (t, c) in enumerate(fl))
    # tamaños de ladrillos presentes en cada piso
    for i, (t, comp) in enumerate(fl):
        esper = sorted(tam(c, i + 1) for c in cadenas if c[0] <= i + 1 and tam(c, i + 1) >= 2)
        bien = bien and sorted(x for x in comp if x >= 2) == esper
    if bien:
        ok += 1
    else:
        mal += 1
        print("FALLA", taus, K, cadenas, fl)
print("sistemas al azar:", ok + mal, "correctos:", ok, "fallas:", mal, "(descartados por no caber: %d)" % (intentos - ok - mal))
