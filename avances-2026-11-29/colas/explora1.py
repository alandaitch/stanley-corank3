# Reproduce la evidencia de 10.2 y 10.9 y mide holguras mínimas.
import sys, random, json
from collections import Counter
from base import *

st = Counter()
minh = {}   # holgura mínima de 10.2 por (orden)
ejem = {}

def probar(m, L, todas=True):
    big = max(len(y) for y in L)
    for L0 in L:
        if len(L0) != big:
            continue
        K, x, sec, b, bext = datos(m, L, L0)
        ch = dprima(m, K, sec)
        if ch is None:
            st["D' falla"] += 1
            continue
        for orden in (False, True):
            fl = pisos(m, K, ch, orden=orden)
            if fl is None:
                st["sin pisos"] += 1
                continue
            rs = [r for c, r, U in fl]
            Us = [U for c, r, U in fl]
            perd = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
            st[("casos", orden)] += 1
            if perd > x - 1:
                st[("falla 10.9", orden)] += 1
                if ("p", orden) not in ejem:
                    ejem[("p", orden)] = (m, sorted(map(sorted, L)), sorted(L0), ch, perd, x)
            st[("perdida = x-1", orden)] += perd == x - 1
            for u0 in range(1, x + 2):
                A = sum(min(r, rp, u0) for r, rp in zip(rs, [10**9] + rs[:-1]))
                obj, B, C = objetivo(x, u0, bext)
                st[("u0", orden)] += 1
                h = A - obj
                if h < 0:
                    st[("falla 10.2", orden)] += 1
                    if ("c", orden) not in ejem:
                        ejem[("c", orden)] = (m, sorted(map(sorted, L)), sorted(L0), ch, u0, A, obj)
                key = (orden, "B" if obj == B else ("C" if obj == C else "bext"))
                if key not in minh or h < minh[key][0]:
                    minh[key] = (h, m, K, x, u0, A, B, C, bext, ch, rs, Us)
                st[("holgura", orden, min(h, 5))] += 1
        if not todas:
            break

modo = sys.argv[1]
if modo == "catalogo":
    for m, L in catalogo(4, int(sys.argv[2])):
        probar(m, L)
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q, sub, r = azar(rng)
        if r is None:
            continue
        probar(*r)
for kk in sorted(st, key=str):
    print(kk, st[kk])
for kk in sorted(minh):
    print("min", kk, minh[kk])
for kk in ejem:
    print("ejemplo", kk, ejem[kk])
