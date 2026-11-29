# Candidatos adversos: PG(2,q) menos c rectas en posición general (complemento de arco dual).
import sys, itertools
from base import *

def evalua(nombre, m, L):
    big = max(len(y) for y in L)
    peor = None
    for L0 in L:
        if len(L0) != big:
            continue
        K, x, sec, b, bext = datos(m, L, L0)
        tr = []
        ch = dprima(m, K, sec, tr)
        if ch is None:
            print(nombre, "D' falla")
            continue
        for orden in (True, False):
            fl = pisos(m, K, ch, orden=orden)
            rs = [r for c, r, U in fl]
            Us = [U for c, r, U in fl]
            vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
            for u0 in range(1, x + 2):
                A = sum(min(v, u0) for v in vs)
                obj, B, C = objetivo(x, u0, bext)
                if peor is None or A - obj < peor[0]:
                    peor = (A - obj, u0, A, B, C, bext, K, x, b, orden, rs, tr[-1].get("final_libres") if tr else None)
    print(nombre, "m", m, "peor (hol,u0,A,B,C,bext,K,x,b,orden)", peor[:10])
    print("    r", peor[10], "libres", peor[11])
    return peor[0]

if __name__ == "__main__":
    for q in (3, 5, 7, 11, 13):
        P, lines = pg_lines(q)
        for c in range(1, 6):
            # c rectas en posición general: duales de puntos de una cónica
            con = [(1, t, t*t % q) for t in range(q)] + [(0, 0, 1)]
            if c > len(con):
                continue
            idx = {p: i for i, p in enumerate(P)}
            quita = set()
            for u in con[:c]:
                for i, p in enumerate(P):
                    if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % q == 0:
                        quita.add(i)
            sub = [i for i in range(len(P)) if i not in quita]
            r = subespacio(q, sub)
            if r is None or len(sub) < 4:
                continue
            evalua("PG(2,%d) menos %d rectas" % (q, c), *r)
