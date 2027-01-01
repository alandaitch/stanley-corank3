"""Variante "cono cubierto" con blanco K(beta) ∩ G*, en todos los tamaños.
K(beta): cotas (a), (b), (c), (d), (f), carga <= nm + beta, fuera de X (kclase.mascara_K).
Mide |K(beta) \\ G*| en el cono y el residuo de (B) en la franja, con inicio R \\ X.
Uso: python3 cono3.py KMAX BETA m [m ...]"""
import sys, time
import numpy as np
import residuo as rs
import blancos as bl
import bloques2
import kclase as kc
from comun import *

kmax, beta = int(sys.argv[1]), int(sys.argv[2])
_c = {}


def blanco_KG(n, m):
    if (n, m) not in _c:
        K = kc.mascara_K(n, m, beta)
        mk, off = bl.blanco_Gs_tope(n, m)
        idx = np.argwhere(K)
        tiene = rs.Blanco(mk, off).get(idx.astype(np.int64))
        M = np.zeros(K.shape, bool)
        M[tuple(idx[tiene].T)] = True
        _c[(n, m)] = (M, np.zeros(4, np.int64), int(len(idx) - tiene.sum()))
    return _c[(n, m)][:2]


t0 = time.time()
for a in sys.argv[3:]:
    m = int(a)
    cont = bloques2.contenidos(m, kmax)
    c64 = {k: cont[k].astype(np.int64) for k in range(1, kmax + 1)}
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        ini = bl.inicio_RX(n, m).astype(np.int64)
        est = rs.corre(m, n, ini, blanco_KG, kmax=kmax, cont=cont)
        for k in range(1, kmax + 1):
            if 4 <= n - k < 2 * m + 1:
                rs.cubre(ini, est, c64[k], rs.Blanco(*blanco_KG(n - k, m)), 6)
        res = [tuple(int(x) for x in r) for r in ini[est == 0]]
        print(f'beta={beta} m={m} n={n}: residuo con el cono {len(res)} {res[:4]} ({time.time() - t0:.0f} s)', flush=True)
    sin = {nn: _c[(nn, m)][2] for (nn, mm) in sorted(_c) if mm == m}
    print(f'  m={m}: |K \\ G*| por n: {sin}', flush=True)
