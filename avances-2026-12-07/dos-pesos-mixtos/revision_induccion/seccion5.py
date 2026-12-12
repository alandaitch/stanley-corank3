"""Afirmaciones de INDUCCION, §5, con mi código.

Modos:
  python3 seccion5.py columnas            (columnas posibles con m = 2 a 7)
  python3 seccion5.py ejemplos            ((4,5,3,1,3,0) y (10,5,6,5,0,5), con mi búsqueda y z3 propio)
  python3 seccion5.py sin_d n,m [n,m ...] (región sin (d): vectores sin cuadrícula)
  python3 seccion5.py cono m              (regla del Lema 3 con 7 <= n <= 2m + 3)
"""
import functools
import sys
from math import comb

import nucleo as nu

h3 = functools.lru_cache(None)(nu.h3max_dp)


def modo_columnas():
    for m in range(2, 8):
        n = 40
        todas = set()
        for j in range(n):
            todas |= set(nu.columnas(n, m, j))
        print(f'm={m}: {len(nu.columnas(n, m, 0))} columnas en una posición interior '
              f'(j = 0, n = {n}); {len(todas)} en la unión de las posiciones', flush=True)


def sin_d(v):
    """(a), (b), (c), (e) y (f), sin (d)."""
    n, m, H3, C, H, V = v
    if not (n >= 4 and H3 >= 1 and C >= 1 and H >= 0 and V >= 0):
        return False
    if C + V > comb(m, 2) or 2 * C + V > n * (m // 2):
        return False
    if 3 * H3 + 4 * C + 2 * H + 2 * V > n * m:
        return False
    hm = h3(n, m, C, V)
    return hm is not None and hm >= H3


def caja(n, m):
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K + 1):
            for H3 in range(1, n * m // 3 + 1):
                for H in range(0, n * m // 2 + 1):
                    yield (n, m, H3, C, H, V)


def modo_sin_d(pares):
    for n, m in pares:
        cand = [v for v in caja(n, m) if sin_d(v)]
        con, _ = nu.busqueda(n, m)
        sin = [v for v in cand if v not in con]
        violan = [v for v in sin if 3 * v[2] + v[3] + v[4] > comb(n, 2)]
        print(f'sin (d), n={n} m={m}: {len(cand)} vectores, {len(sin)} sin cuadrícula, '
              f'{len(violan)} de ellos violan (d); ejemplos {sin[:3]}', flush=True)


def modo_ejemplos():
    from comparar_z3 import z3_propio
    v = (4, 5, 3, 1, 3, 0)
    con, _ = nu.busqueda(4, 5)
    print(v, 'cumple (d):', 3 * v[2] + v[3] + v[4] <= comb(4, 2), '| sin (d) en la región:', sin_d(v),
          '| mi búsqueda:', v in con, '| z3 propio:', z3_propio(4, 5, v), flush=True)
    v = (10, 5, 6, 5, 0, 5)
    w = (7, 5, 1, 5, 0, 5)
    con10, _ = nu.busqueda(10, 5)
    con7, _ = nu.busqueda(7, 5)
    print(v, 'en R_5(10):', nu.en_region(v, h3), '| con cuadrícula:', v in con10, flush=True)
    print(w, 'en R_5(7):', nu.en_region(w, h3), '| (c):', 2 * w[3] + w[5], '<=', 7 * 2, '?',
          2 * w[3] + w[5] <= 14, '| mi búsqueda:', w in con7, '| z3 propio:', z3_propio(7, 5, w),
          flush=True)


def modo_cono(m):
    cache = {}
    for n in range(7, 2 * m + 4):
        fuera, sin, ej = 0, 0, []
        for v in nu.region(n, m, h3):
            if v[2] >= m + 1:
                paso, w = 'terna', (n - 3, m, v[2] - m) + v[3:]
            elif v[4] >= m:
                paso, w = 'par', (n - 2, m, v[2], v[3], v[4] - m, v[5])
            else:
                paso, w = 'cero', (n - 1,) + v[1:]
            if nu.en_region(w, h3):
                continue
            fuera += 1
            if w[0] not in cache:
                cache[w[0]] = nu.busqueda(w[0], m)[0]
            if w not in cache[w[0]]:
                sin += 1
                if len(ej) < 2:
                    ej.append((v, paso))
        print(f'cono m={m} n={n}: {fuera} reducidos fuera de la región, {sin} sin cuadrícula; {ej}',
              flush=True)


if __name__ == '__main__':
    modo = sys.argv[1]
    if modo == 'columnas':
        modo_columnas()
    elif modo == 'ejemplos':
        modo_ejemplos()
    elif modo == 'sin_d':
        modo_sin_d([tuple(int(x) for x in a.split(',')) for a in sys.argv[2:]])
    elif modo == 'cono':
        modo_cono(int(sys.argv[2]))
