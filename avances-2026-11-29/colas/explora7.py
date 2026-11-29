# Casos ajustados de la Conjetura 10.2 (holgura <= 1) al azar. Imprime estructura.
import sys, random
from collections import Counter
from base import *

rng = random.Random(int(sys.argv[2]))
vistos = set()
st = Counter()
for it in range(int(sys.argv[1])):
    q, sub, r = azar(rng, qs=(3, 5, 7), nmin=6, nmax=34)
    if r is None:
        continue
    m, L = r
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
            st["casos"] += 1
            if A - obj <= int(sys.argv[3]) and obj > 0:
                key = (m, K, tuple(sorted(sec)), u0, bext)
                if key in vistos:
                    continue
                vistos.add(key)
                J = max(sec) - 2 if sec else 0
                print("hol", A - obj, "m", m, "K", K, "x", x, "J", J, "u0", u0, "A", A, "B", B, "C", C, "bext", bext, "b", b, "bmid", b - bext)
                print("   cadenas", ch)
                print("   r", rs)
                print("   U", Us)
print(st)
