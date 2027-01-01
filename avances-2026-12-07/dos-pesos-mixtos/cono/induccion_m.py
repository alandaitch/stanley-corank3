"""Línea C: inducción en m con eje partido, sin anidar ejes (CONO.md, §4.5).

Dos clases de cuadrícula:
  S  cuadrícula relajada única;
  J  eje partido relajado: cuadrícula 1 de clase S con m - m2 filas y cuadrícula 2
     de m2 filas (eje1, eje2), o lo que sale de una de ellas con filas arriba o con
     bloques del Lema 2 (terna, par, columna nula) a la izquierda.

Base: con m <= MB, todo vector de R_m(n) fuera de EXC tiene clase S (Teorema 4 de INDUCCION.md).
Con MB < m <= M, el programa da a cada vector del cono una clase, o ninguna:
  1. filas arriba (nula o franja) sobre un vector de clase S -> S; de clase J -> J;
  2. bloque genérico de ancho <= 4 a la izquierda de un vector S -> S;
     bloque del Lema 2 a la izquierda de un vector J -> J;
  3. eje1 o eje2 sobre un vector de clase S -> J.
Un eje no se anida: la cuadrícula 1 de un eje debe ser de clase S.
Con n > 2m + 3, la clase sale de la cadena del Lema 3 (fuera de X).

Variantes (tercer argumento):
  sin       sin anidar ejes (lo de arriba).
  bloquesJ  además, un bloque genérico a la izquierda de un vector J da J
            (la cuadrícula 2 recibe columnas nulas a la izquierda; conjetura).
  anidar    un vector J cuenta como S: se permiten ejes dentro de ejes.

Uso:
  python3 induccion_m.py MB M [sin | bloquesJ | anidar]
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import sys
import time

import bloques as bq
import induccion as ind
import no_realizables as nr
from eje_filas import EXC, contenidos_filas

sys.setrecursionlimit(10000)
J, IRR = {}, {}
MB = 6
VAR = 'sin'


def clase(v):
    n, m = v[0], v[1]
    if m < 2 or n < 4 or min(v[2:]) < 0 or v[3] < 1 or v[2] < 1:
        return None
    if not ind.en_region(v):
        return None
    if n > 2 * m + 3:
        if nr.lema6(v):
            return None
        return clase(ind.reducir(v)[1])
    if m <= MB:
        return None if v in EXC.get(m, ()) else 'S'
    if v in IRR[(n, m)]:
        return None
    return 'J' if v in J[(n, m)] and VAR != 'anidar' else 'S'


def main(mb, M, var):
    global MB, VAR
    MB, VAR = mb, var
    t0 = time.time()
    for m in range(MB + 1, M + 1):
        gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
        lema2 = {(3, (m, 0, 0, m)), (2, (0, 0, 0, m)), (1, (0, 0, 0, 0))}
        nS = nJ = nI = 0
        for n in range(4, 2 * m + 4):
            J[(n, m)], IRR[(n, m)] = set(), set()
            f1 = [(k, 0, 0, l) for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)]
            f2 = [(D, W, a - W, w - D - W) for (D, W, a, w) in contenidos_filas(n, 2)]
            for v in ind.region(n, m):
                _, _, H3, C, H, V = v
                if clase((n, m - 1, H3, C, H, V)) == 'S':
                    nS += 1
                    continue
                res, candJ = None, False
                for h in range(1, m - 1):
                    for t in range(0, min(V, n * (h // 2)) + 1):
                        c = clase((n, m - h, H3, C, H, V - t))
                        if c == 'S':
                            res = 'S'
                            break
                        candJ |= c == 'J'
                    if res:
                        break
                if res is None:
                    for k, (D, W, a, w) in gen:
                        if n - k < 4:
                            continue
                        c = clase((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W)))
                        if c == 'S':
                            res = 'S'
                            break
                        if c == 'J' and (VAR == 'bloquesJ' or (k, (D, W, a, w)) in lema2):
                            candJ = True
                if res is None and not candJ:
                    for (x, y, u, z) in f1 + (f2 if m >= 4 else []):
                        mm = m - 1 if (x, y, u, z) in f1 else m - 2
                        if clase((n, mm, H3 - x, C - y, H - z, V - u)) == 'S':
                            candJ = True
                            break
                if res == 'S':
                    nS += 1
                elif candJ:
                    J[(n, m)].add(v)
                    nJ += 1
                else:
                    IRR[(n, m)].add(v)
                    nI += 1
            print(f'm={m} n={n}: J {len(J[(n, m)])}, sin clase {len(IRR[(n, m)])}: '
                  f'{sorted(IRR[(n, m)])[:6]} ({time.time() - t0:.0f} s)', flush=True)
        print(f'[{VAR}] m={m}: clase S {nS}, clase J {nJ}, sin clase {nI} ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] if len(sys.argv) > 3 else 'sin')
