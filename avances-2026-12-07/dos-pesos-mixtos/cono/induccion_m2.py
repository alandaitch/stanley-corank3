"""Línea C: inducción en m con eje partido, sin anidar, con alto de cada cuadrícula (CONO.md, §4.5).

Igual que induccion_m.py, pero un vector J guarda el conjunto M2 de altos posibles de la cuadrícula 2.
La cuadrícula 1 tiene m - m2 filas.
Movimientos sobre un vector J con m2 en M2:
  - filas arriba (nula o franja) en la cuadrícula 1: m2 queda; en la cuadrícula 2: m2 + h;
  - bloque del Lema 2 (terna, par, columna nula) partido entre las dos cuadrículas: m2 queda;
  - bloque genérico de alto m - m2 en la cuadrícula 1 y columnas nulas en la 2: m2 queda;
  - bloque genérico de alto m2 en la cuadrícula 2 y columnas nulas en la 1: m2 queda.
Un vector S da J con eje1 (m2 = 1) o eje2 (m2 = 2). Un eje no se anida.
Los contenidos de bloques genéricos crecen con el alto: un bloque de alto h con filas nulas arriba
es un bloque de alto h + 1.

Uso:
  python3 induccion_m2.py MB M
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import sys
import time

import bloques as bq
import induccion as ind
import no_realizables as nr
from eje_filas import EXC, contenidos_filas

J, IRR = {}, {}
MB = 6


def info(v):
    """('S', None), ('J', M2) o (None, None)."""
    n, m = v[0], v[1]
    if m < 2 or n < 4 or min(v[2:]) < 0 or not ind.en_region(v):
        return None, None
    if n > 2 * m + 3:
        if nr.lema6(v):
            return None, None
        return info(ind.reducir(v)[1])
    if m <= MB:
        return (None, None) if v in EXC.get(m, ()) else ('S', None)
    if v in IRR[(n, m)]:
        return None, None
    if v in J[(n, m)]:
        return 'J', J[(n, m)][v]
    return 'S', None


def main(mb, M):
    global MB
    MB = mb
    t0 = time.time()
    for m in range(MB + 1, M + 1):
        fam = {h: set(c for k in range(1, 5) for c in bq.Familia(bq.GEN, h, 0, k, False).conteos)
               for h in range(2, m + 1)}
        fam_k = {}
        for k in range(1, 5):
            for c in bq.Familia(bq.GEN, m, 0, k, False).conteos:
                fam_k.setdefault(c, set()).add(k)
        lema2 = {(3, (m, 0, 0, m)), (2, (0, 0, 0, m)), (1, (0, 0, 0, 0))}
        nS = nJ = nI = 0
        for n in range(4, 2 * m + 4):
            J[(n, m)], IRR[(n, m)] = {}, set()
            f1 = [(k, 0, 0, l) for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)]
            f2 = [(D, W, a - W, w - D - W) for (D, W, a, w) in contenidos_filas(n, 2)]
            for v in ind.region(n, m):
                _, _, H3, C, H, V = v
                if info((n, m - 1, H3, C, H, V))[0] == 'S':
                    nS += 1
                    continue
                es_S, M2 = False, set()
                if info((n, m - 1, H3, C, H, V))[0] == 'J':
                    x2 = info((n, m - 1, H3, C, H, V))[1]
                    M2 |= set(x2) | {x + 1 for x in x2}
                for h in range(2, m - 1):
                    for t in range(0, min(V, n * (h // 2)) + 1):
                        c, x2 = info((n, m - h, H3, C, H, V - t))
                        if c == 'S':
                            es_S = True
                            break
                        if c == 'J':
                            M2 |= set(x2) | {x + h for x in x2}
                    if es_S:
                        break
                if not es_S:
                    for (D, W, a, w), ks in fam_k.items():
                        for k in ks:
                            if n - k < 4:
                                continue
                            c, x2 = info((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W)))
                            if c == 'S':
                                es_S = True
                                break
                            if c == 'J':
                                for x in x2:
                                    if (k, (D, W, a, w)) in lema2 or (D, W, a, w) in fam[max(x, m - x)]:
                                        M2.add(x)
                        if es_S:
                            break
                if es_S:
                    nS += 1
                    continue
                for (x, y, u, z) in f1:
                    if info((n, m - 1, H3 - x, C - y, H - z, V - u))[0] == 'S':
                        M2.add(1)
                        break
                if m >= 4:
                    for (x, y, u, z) in f2:
                        if info((n, m - 2, H3 - x, C - y, H - z, V - u))[0] == 'S':
                            M2.add(2)
                            break
                M2 = {x for x in M2 if 1 <= x <= m - 2}
                if M2:
                    J[(n, m)][v] = frozenset(M2)
                    nJ += 1
                else:
                    IRR[(n, m)].add(v)
                    nI += 1
            print(f'm={m} n={n}: J {len(J[(n, m)])}, sin clase {len(IRR[(n, m)])}: '
                  f'{sorted(IRR[(n, m)])[:6]} ({time.time() - t0:.0f} s)', flush=True)
        print(f'[alto] m={m}: clase S {nS}, clase J {nJ}, sin clase {nI} ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
