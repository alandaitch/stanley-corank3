"""Variante "cono cubierto": además de los movimientos 1 a 5, el bloque de ancho k con el mismo m
puede bajar al cono: 4 <= n - k < 2m + 1 (movimiento 6). Blanco G* (toda cuadrícula).
Mide cuánto del residuo de (B) cae si el cono estuviera cubierto.
También controla la familia D_m: v - (0, 0, m + 1, 0) en (2m - 1, m) tiene cuadrícula.
Uso: python3 cono.py KMAX m [m ...]"""
import sys, time, json
import numpy as np
import residuo as rs
import blancos as bl
import bloques2
from comun import *

kmax = int(sys.argv[1])
t0 = time.time()
out = {}
for a in sys.argv[2:]:
    m = int(a)
    cont = bloques2.contenidos(m, kmax)
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        ini = bl.inicio_RX(n, m)
        est = rs.corre(m, n, ini, bl.blanco_Gs_tope, kmax=kmax, cont=cont)
        antes = int((est == 0).sum())
        c64 = {k: cont[k].astype(np.int64) for k in range(1, kmax + 1)}
        for k in range(1, kmax + 1):
            if 4 <= n - k < 2 * m + 1:
                rs.cubre(ini.astype(np.int64), est, c64[k], rs.Blanco(*bl.blanco_Gs_tope(n - k, m)), 6)
        res = [tuple(int(x) for x in r) for r in ini[est == 0]]
        out[f'{m},{n}'] = res
        print(f'm={m} n={n} kmax={kmax}: residuo G* {antes} -> con el cono {len(res)} {res[:4]} '
              f'(movimiento 6 cubre {int((est == 6).sum())}) ({time.time() - t0:.0f} s)', flush=True)
    if m >= 5:
        n = 2 * m + 1
        w2 = np.array([0, 0, m + 1, 0])
        ok2 = any((c == w2).all() for c in cont[2])
        mk, off = bl.blanco_Gs_tope(n - 2, m)
        B = rs.Blanco(mk, off)
        D = [np.array([1, 1, H, 0]) for H in range(n * m) if 0 <= n * m - (7 + 2 * H) <= m - 4]
        print(f'  D_{m}: bloque [w 0] de ancho 2 con contenido (0, 0, {m + 1}, 0) es genérico: {ok2}; '
              f'v - bloque tiene cuadrícula en ({n - 2}, {m}): {[bool(B.get((d - w2).reshape(1, 4))[0]) for d in D]}', flush=True)
json.dump(out, open(f'cono_k{kmax}.json', 'w'))
