# Control del Teorema 10.5': en todo espacio real con recta máxima L0,
#   b_mid >= floor(x/2) + C(J+1,2) + 1   y   área libre F = b - W >= b_ext + 1.
# Con u0 >= r_1 resulta A(u0) = suma_j min(r_j, r_{j-1}) >= F >= b_ext + 1.
# Modos: catalogo M | azar N semilla
import sys, random
from math import comb
from collections import Counter
from base import *

st = Counter()

def control(m, L, L0):
    K, x, sec, b, bext = datos(m, L, L0)
    bmid = b - bext
    J = max(sec) - 2 if sec else 0
    tr = []
    ch = dprima(m, K, sec, tr)
    libres = tr[-1]["final_libres"] if tr else sorted([x]*K + list(range(1, x)))
    F = sum(libres)
    W = b - F
    st["casos"] += 1
    if bmid < x//2 + comb(J + 1, 2) + 1:
        st["FALLA b_mid"] += 1
    if F < bext + 1:
        st["FALLA F >= b_ext + 1"] += 1
    fl = pisos(m, K, ch, orden=True)
    rs = [r for c, r, U in fl]
    vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
    assert rs[0] == len(libres)
    u0 = rs[0]
    A = sum(min(v, u0) for v in vs)
    if A < F:
        st["FALLA A(r_1) >= F"] += 1
    if A < bext + 1:
        st["FALLA A(r_1) >= b_ext + 1"] += 1

if sys.argv[1] == "catalogo":
    for m, L in catalogo(4, int(sys.argv[2])):
        big = max(len(y) for y in L)
        for L0 in L:
            if len(L0) == big:
                control(m, L, L0)
else:
    rng = random.Random(int(sys.argv[3]))
    for it in range(int(sys.argv[2])):
        q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
        if r is None:
            continue
        m, L = r
        big = max(len(y) for y in L)
        control(m, L, rng.choice([y for y in L if len(y) == big]))
for kk in sorted(st):
    print(kk, st[kk])
