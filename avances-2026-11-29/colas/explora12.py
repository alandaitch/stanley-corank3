# Versión con b2_ext (rectas exteriores de dos puntos). Candidato adverso: PG(2,q) más t puntos genéricos.
import sys, itertools
from base import *

def mas_puntos(m, L, t):
    """Agrega t puntos en posición general: cada par nuevo forma una recta de dos puntos."""
    L = list(L)
    for i in range(t):
        y = m + i
        for z in range(m + i):
            L.append(frozenset((z, y)))
    return m + t, L

def evalua(nombre, m, L, solo_L0=None):
    big = max(len(y) for y in L)
    peor = None
    for L0 in L:
        if len(L0) != big:
            continue
        K, x, sec, b, bext = datos(m, L, L0)
        bext2 = sum(1 for y in L if len(y) == 2 and not (y & L0))
        ch = dprima(m, K, sec)
        fl = pisos(m, K, ch, orden=True)
        rs = [r for c, r, U in fl]
        vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
        for u0 in range(1, x + 2):
            A = sum(min(v, u0) for v in vs)
            B = sum(min(u0, i) for i in range(x))
            C = u0*(x//2)
            obj = min(B, C, bext2)
            if peor is None or A - obj < peor[0]:
                peor = (A - obj, u0, A, B, C, bext2, bext, K, x, b, rs)
        break
    print(nombre, "m", m, "peor (hol,u0,A,B,C,bext2,bext,K,x,b)", peor[:10])
    print("    r", peor[10])

for q in (3, 5, 7):
    P, lines = pg_lines(q)
    m0, L0s = len(P), [frozenset(y) for y in lines]
    for t in (1, 2, 3):
        m, L = mas_puntos(m0, L0s, t)
        evalua("PG(2,%d)+%d puntos" % (q, t), m, L)
