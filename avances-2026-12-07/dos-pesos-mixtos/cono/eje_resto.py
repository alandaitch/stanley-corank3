"""Línea B literal y resto de la línea C (CONO.md, §3.3).

Modos:
  python3 eje_resto.py filas m
      Inserción de filas sola, sin columnas. Para cada v del cono de m cuenta:
        - si una fila nula lo alcanza desde un vector con cuadrícula de m - 1 filas;
        - si eje1 lo alcanza (eje partido con una fila);
        - si dos filas lo alcanzan: franja o eje2.
  python3 eje_resto.py resto m v1 v2 ...
      Para cada v sin reducción en eje_filas.py prueba eje3 (cuadrícula 2 de tres filas)
      y el eje general: v = v1 + v2, con v1 y v2 con cuadrícula relajada única conocida,
      m1 + m2 = m y m1, m2 >= 2.
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
import sys
import time

import induccion as ind
from eje_filas import G, contenidos_filas


def modo_filas(m):
    t0 = time.time()
    tot = sin_nula = sin_e1 = sin_2 = 0
    for n in range(4, 2 * m + 4):
        f2 = [(D, W, a - W, w - D - W) for (D, W, a, w) in contenidos_filas(n, 2)] if m >= 4 else []
        a = b = c = 0
        for v in ind.region(n, m):
            _, _, H3, C, H, V = v
            tot += 1
            if G((n, m - 1, H3, C, H, V)):
                continue
            a += 1
            if any(G((n, m - 1, H3 - k, C, H - l, V)) for k in range(0, (n - 1) // 2 + 1) for l in range(0, n - 2 * k)):
                continue
            b += 1
            if any(G((n, m - 2, H3, C, H, V - t)) for t in range(0, min(V, n) + 1)):
                continue
            if any(G((n, m - 2, H3 - x, C - y, H - z, V - u)) for (x, y, u, z) in f2):
                continue
            c += 1
        sin_nula += a
        sin_e1 += b
        sin_2 += c
        print(f'filas m={m} n={n}: sin fila nula {a}; sin fila nula ni eje1 {b}; '
              f'tampoco con dos filas (franja o eje2) {c} ({time.time() - t0:.0f} s)', flush=True)
    print(f'filas m={m}: {tot} vectores del cono; {sin_nula} sin fila nula; {sin_e1} sin fila nula ni eje1; '
          f'{sin_2} sin ninguna inserción de una o dos filas', flush=True)


def modo_resto(m, vs):
    t0 = time.time()
    cache3 = {}
    regiones = {}
    for v in vs:
        n = v[0]
        if n not in cache3:
            cache3[n] = [(D, W, a - W, w - D - W) for (D, W, a, w) in contenidos_filas(n, 3)]
        _, _, H3, C, H, V = v
        hecho = None
        if m >= 5:
            for (x, y, u, z) in cache3[n]:
                if G((n, m - 3, H3 - x, C - y, H - z, V - u)):
                    hecho = ('eje3', (x, y, z, u))
                    break
        if hecho is None:
            for m2 in range(2, m - 1):
                if (n, m2) not in regiones:
                    regiones[(n, m2)] = [w for w in ind.region(n, m2) if G(w)]
                for w in regiones[(n, m2)]:
                    r = (n, m - m2, H3 - w[2], C - w[3], H - w[4], V - w[5])
                    if G(r):
                        hecho = ('general', w, r)
                        break
                if hecho:
                    break
        print(f'resto m={m} {v}: {hecho} ({time.time() - t0:.0f} s)', flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'filas':
        modo_filas(int(sys.argv[2]))
    else:
        m = int(sys.argv[2])
        vs = [tuple(int(x) for x in a.split(',')) for a in sys.argv[3:]]
        modo_resto(m, vs)
