"""Teorema C en perfiles numéricos al azar (revisor). Foco en anchos pares >=4 con n impar."""
import random
import sys
from p2_core import *
from p2_num import full_check
from p2_cintas import cintas_parts, theorem_C_hyp, rho
from p2_cintas_big import greedy_franjas

rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 11)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
tot = bad = 0
stat = {}
for it in range(N):
    t = rnd.randint(3, 7)
    g = [rnd.randint(1, 10) for _ in range(t)]
    if rnd.random() < 0.5:
        g.sort()
    W = sum(g)
    E = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
    c = {}
    rem = E
    for _ in range(rnd.randint(1, 40)):
        lv = rnd.randint(3, min(t, 7))
        if lv * (lv - 1) // 2 <= rem:
            c[lv] = c.get(lv, 0) + 1
            rem -= lv * (lv - 1) // 2
    if not c:
        continue
    c[2] = rem
    if rem == 0:
        del c[2]
    es = [lv for lv in c for _ in range(c[lv])]
    x = {lv: rnd.randint(0, c.get(lv, 0)) for lv in range(3, max(es) + 1)}
    nfr = greedy_franjas(g, x, c, rnd)
    if not theorem_C_hyp(g, nfr, x, c):
        continue
    for wo in (None, 1):
        for to in (None, 'rev'):
            parts, msg = cintas_parts(g, nfr, x, c, to, wo)
            if parts is None:
                bad += 1
                print('MAL construcción', g, c, x, nfr, msg)
                continue
            al = (1, 2) if (W <= 30 and wo is None and to is None) else ()
            ok, cok, r, why = full_check(g, es, parts, al)
            tot += 1
            if not (ok and cok and all(z == 'ok' for z in r)):
                bad += 1
                print('MAL', g, c, x, nfr, ok, cok, r, why, flush=True)
    for (a, j) in nfr:
        n = (0 if a == 2 else x.get(a, 0)) + c.get(a + 1, 0) - x.get(a + 1, 0)
        stat[(a, n % 2)] = stat.get((a, n % 2), 0) + 1
print('controles', tot, 'mal', bad)
print('franjas por (ancho, paridad de n):', sorted(stat.items()))
