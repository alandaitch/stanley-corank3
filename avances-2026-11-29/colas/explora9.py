# Holgura mínima de 10.2 según qué término da el mínimo, con b_ext >= 1.
# Clave: (término estricto, u0 chico o grande). Guarda el mejor caso.
import sys, random
from collections import Counter, defaultdict
from base import *

mejor = {}
dist = defaultdict(Counter)

def probar(m, L):
    big = max(len(y) for y in L)
    for L0 in L:
        if len(L0) != big:
            continue
        K, x, sec, b, bext = datos(m, L, L0)
        ch = dprima(m, K, sec)
        if ch is None:
            continue
        fl = pisos(m, K, ch, orden=True)
        rs = [r_ for c, r_, U in fl]
        Us = [U for c, r_, U in fl]
        vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
        for u0 in range(1, x + 2):
            A = sum(min(v, u0) for v in vs)
            obj, B, C = objetivo(x, u0, bext)
            if bext < min(B, C):
                key = "bext"
            elif B < min(C, bext):
                key = "B"
            elif C < min(B, bext):
                key = "C"
            else:
                key = "empate"
            if key == "bext" and bext == 0:
                continue
            h = A - obj
            dist[key][min(h, 6)] += 1
            # holgura relativa para bext
            if key == "bext":
                dist["bext rel"][min(6, (2*h)//max(1, bext))] += 1
            if key not in mejor or h < mejor[key][0]:
                mejor[key] = (h, m, K, x, u0, A, B, C, bext, b, ch, rs)

if sys.argv[1] == "catalogo":
    for m, L in catalogo(4, int(sys.argv[2])):
        probar(m, L)
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q, sub, r = azar(rng, qs=(3, 5, 7), nmin=6, nmax=40)
        if r is None:
            continue
        probar(*r)
for k_ in dist:
    print(k_, sorted(dist[k_].items()))
for k_ in mejor:
    print("min", k_, mejor[k_])
