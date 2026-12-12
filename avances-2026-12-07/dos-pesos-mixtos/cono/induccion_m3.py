"""Línea C: profundidad de anidado de ejes en la inducción en m (CONO.md, §4.5).

Cada vector recibe la profundidad mínima: la cantidad de cuadrículas delgadas (eje1 o eje2) apiladas.
Profundidad 0 = cuadrícula relajada única (clase S).
Base: m <= MB, profundidad 0 fuera de EXC (Teorema 4).
Movimientos universales (fila nula, franja, bloque genérico de ancho <= 4) conservan la profundidad.
eje1 y eje2 suman 1. Es la variante "anidar" de induccion_m.py, con la profundidad a la vista.
Uso:
  python3 induccion_m3.py MB M
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import sys
import time

import bloques as bq
import induccion as ind
import no_realizables as nr
from eje_filas import EXC, contenidos_filas

PROF, IRR = {}, {}
MB = 6
INF = 99


def prof(v):
    n, m = v[0], v[1]
    if m < 2 or n < 4 or min(v[2:]) < 0 or not ind.en_region(v):
        return INF
    if n > 2 * m + 3:
        if nr.lema6(v):
            return INF
        return prof(ind.reducir(v)[1])
    if m <= MB:
        return INF if v in EXC.get(m, ()) else 0
    if v in IRR[(n, m)]:
        return INF
    return PROF[(n, m)].get(v, 0)


def main(mb, M):
    global MB
    MB = mb
    t0 = time.time()
    for m in range(MB + 1, M + 1):
        gen = [(k, c) for k in range(1, 5) for c in bq.Familia(bq.GEN, m, 0, k, False).conteos]
        hist = {}
        for n in range(4, 2 * m + 4):
            PROF[(n, m)], IRR[(n, m)] = {}, set()
            f1 = [(k, 0, 0, l) for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)]
            f2 = [(D, W, a - W, w - D - W) for (D, W, a, w) in contenidos_filas(n, 2)] if m >= 4 else []
            for v in ind.region(n, m):
                _, _, H3, C, H, V = v
                best = prof((n, m - 1, H3, C, H, V))
                if best > 0:
                    for h in range(2, m - 1):
                        for t in range(0, min(V, n * (h // 2)) + 1):
                            best = min(best, prof((n, m - h, H3, C, H, V - t)))
                            if best == 0:
                                break
                        if best == 0:
                            break
                if best > 0:
                    for k, (D, W, a, w) in gen:
                        if n - k >= 4:
                            best = min(best, prof((n - k, m, H3 - D, C - W, H - (w - D - W), V - (a - W))))
                            if best == 0:
                                break
                if best > 1:
                    for (x, y, u, z) in f1:
                        best = min(best, 1 + prof((n, m - 1, H3 - x, C - y, H - z, V - u)))
                        if best == 1:
                            break
                if best > 1:
                    for (x, y, u, z) in f2:
                        best = min(best, 1 + prof((n, m - 2, H3 - x, C - y, H - z, V - u)))
                        if best == 1:
                            break
                if best >= INF:
                    IRR[(n, m)].add(v)
                elif best > 0:
                    PROF[(n, m)][v] = best
                hist[min(best, INF)] = hist.get(min(best, INF), 0) + 1
            mx = max(PROF[(n, m)].values(), default=0)
            ej = [v for v, p in PROF[(n, m)].items() if p == mx][:3] if mx > 1 else []
            print(f'm={m} n={n}: profundidad máxima {mx} {ej}; sin clase {len(IRR[(n, m)])} '
                  f'({time.time() - t0:.0f} s)', flush=True)
        print(f'[prof] m={m}: vectores por profundidad {dict(sorted(hist.items()))} '
              f'({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
