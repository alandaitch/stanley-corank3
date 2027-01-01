"""Variante "cono cubierto" con blanco R \\ X ∩ G* en todos los tamaños (cubiertos y cono).
Mide el residuo de (B) en la franja y |R \\ X \\ G*| en los tamaños del cono que se usan.
Uso: python3 cono2.py KMAX m [m ...]"""
import sys, time, json
import numpy as np
import residuo as rs
import blancos as bl
import bloques2
from comun import *

_c = {}


def blanco_RG(n, m):
    """Máscara de R \\ X ∩ G*, en coordenadas sin desplazamiento (H3, C, H, V >= 0)."""
    if (n, m) not in _c:
        R, X = tf.region_mask(n, m)
        RX = R & ~X
        mk, off = bl.blanco_Gs_tope(n, m)
        idx = np.argwhere(RX)
        tiene = rs.Blanco(mk, off).get(idx.astype(np.int64))
        M = np.zeros(RX.shape, bool)
        M[tuple(idx[tiene].T)] = True
        _c[(n, m)] = (M, np.zeros(4, np.int64), int(len(idx) - tiene.sum()))
    return _c[(n, m)][:2]


kmax = int(sys.argv[1])
t0 = time.time()
GUARDA = {}
for a in sys.argv[2:]:
    m = int(a)
    cont = bloques2.contenidos(m, kmax)
    c64 = {k: cont[k].astype(np.int64) for k in range(1, kmax + 1)}
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        ini = bl.inicio_RX(n, m).astype(np.int64)
        est = rs.corre(m, n, ini, blanco_RG, kmax=kmax, cont=cont)
        antes = int((est == 0).sum())
        for k in range(1, kmax + 1):
            if 4 <= n - k < 2 * m + 1:
                rs.cubre(ini, est, c64[k], rs.Blanco(*blanco_RG(n - k, m)), 6)
        res = [tuple(int(x) for x in r) for r in ini[est == 0]]
        GUARDA[f'{m},{n}'] = res
        print(f'm={m} n={n}: residuo con blanco R\\X∩G* {antes} -> con el cono {len(res)} {res[:4]} ({time.time() - t0:.0f} s)', flush=True)
    sin = {nn: _c[(nn, m)][2] for (nn, mm) in sorted(_c) if mm == m and nn < 2 * m + 1}
    print(f'  m={m}: |R\\X \\ G*| en el cono, por n: {sin}', flush=True)
json.dump(GUARDA, open(f'cono2_k{kmax}.json', 'w'))
