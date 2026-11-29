# Ejemplos estructurados: planos afines y afines con puntos en el infinito.
import sys
from base import *

def caso(nombre, m, L, L0):
    K, x, sec, b, bext = datos(m, L, L0)
    tr = []
    ch = dprima(m, K, sec, tr)
    fl = pisos(m, K, ch, orden=True)
    rs = [r for c, r, U in fl]
    Us = [U for c, r, U in fl]
    vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
    print(nombre, "m", m, "K", K, "x", x, "b", b, "bext", bext, "bmid", b - bext)
    print("  cadenas", ch)
    print("  r", rs)
    print("  U", Us)
    print("  libres finales", tr[-1].get("final_libres"))
    peor = None
    for u0 in range(1, x + 2):
        A = sum(min(v, u0) for v in vs)
        obj, B, C = objetivo(x, u0, bext)
        if peor is None or A - obj < peor[0]:
            peor = (A - obj, u0, A, B, C, bext)
    print("  peor (holgura, u0, A, B, C, bext)", peor)

for q in (3, 5, 7):
    P, lines = pg_lines(q)
    afin = [i for i, p in enumerate(P) if p[0] == 1]
    r = subespacio(q, afin)
    m, L = r
    L0 = [y for y in L if len(y) == q][0]
    caso("AG(2,%d)" % q, m, L, L0)
    # afín más un punto del infinito; L0 por ese punto
    for s in (1, 2):
        inf = [i for i, p in enumerate(P) if p[0] == 0][:s]
        r = subespacio(q, afin + inf)
        m, L = r
        big = max(len(y) for y in L)
        for L0 in [y for y in L if len(y) == big][:1]:
            caso("AG(2,%d)+%d" % (q, s), m, L, L0)
