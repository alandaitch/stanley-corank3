# Testigos de la versión numérica (Psi en lugar de b_ext). Mide b_ext, Psi y la traza.
import sys, random
from math import comb
from collections import Counter
from base import *

rng = random.Random(int(sys.argv[2]))
vistos = set()
n = 0
for it in range(int(sys.argv[1])):
    q, sub, r = azar(rng, qs=(5, 7), nmin=8, nmax=34)
    if r is None:
        continue
    m, L = r
    big = max(len(y) for y in L)
    for L0 in L:
        if len(L0) != big:
            continue
        K, x, sec, b, bext = datos(m, L, L0)
        psi = comb(x, 2) - sum(comb(len(y) - 1, 2) for y in L if y != L0)
        tr = []
        ch = dprima(m, K, sec, tr)
        if ch is None:
            continue
        fl = pisos(m, K, ch, orden=True)
        rs = [r_ for c, r_, U in fl]
        vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
        for u0 in range(1, x + 2):
            A = sum(min(v, u0) for v in vs)
            obj, B, C = objetivo(x, u0, psi)
            if A < obj:
                key = (m, K, tuple(sorted(sec)), u0)
                if key in vistos:
                    continue
                vistos.add(key)
                n += 1
                if n <= int(sys.argv[3]):
                    ext = sorted(len(y) for y in L if not (y & L0))
                    print("m", m, "K", K, "x", x, "u0", u0, "A", A, "B", B, "C", C, "psi", psi, "bext", bext, "b", b, "ext", Counter(ext))
                    print("   cadenas", ch)
                    print("   r", rs)
                    print("   libres finales", tr[-1].get("final_libres"))
print("testigos", n)
