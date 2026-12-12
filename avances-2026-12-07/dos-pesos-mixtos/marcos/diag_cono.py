"""Diagnóstico del residuo de cono2 (blanco R \\ X, con el cono).
Para cada v del residuo busca todos los v' con cuadrícula (G*) por los movimientos 1 a 6
y anota el menor conjunto de condiciones de R \\ X que viola algún v'.
Uso: python3 diag_cono.py KMAX m [m ...]   (lee cono2_k{KMAX}.json)"""
import sys, json
from collections import Counter
import numpy as np
import residuo as rs
import blancos as bl
import bloques2
from comun import *

kmax = int(sys.argv[1])
RES = json.load(open(f'cono2_k{kmax}.json'))


def viola(nn, mm, W):
    """Lista de conjuntos de condiciones violadas, una por fila de W = (H3, C, H, V)."""
    H3, C, H, V = W.T
    K = mm * (mm - 1) // 2
    car = 3 * H3 + 4 * C + 2 * H + 2 * V
    tab = h3tabla(nn, mm)
    ok = (C >= 0) & (C <= K) & (V >= 0) & (V <= K)
    hm = np.full(len(W), -1)
    hm[ok] = tab[C[ok], V[ok]]
    conds = {
        'a': (H3 < 1) | (C < 1) | (H < 0) | (V < 0),
        'b': C + V > K,
        'c': 2 * C + V > nn * (mm // 2),
        'd': 3 * H3 + C + H > nn * (nn - 1) // 2,
        'e': car > nn * mm,
        'f': H3 > hm,
        'X': (car == nn * mm) & (V == 0) & (H3 > mm * o_de(nn)),
    }
    return [frozenset(k for k in conds if conds[k][i]) for i in range(len(W))]


def destinos(m, n, v, cont):
    v = np.array(v, np.int64)
    out = []

    def mira(mov, nn, mm, deltas, T):
        if mm < 2 or nn < 4:
            return
        mk, off = bl.blanco_Gs_tope(nn, mm)
        B = rs.Blanco(mk, off)
        for t in range(0, min(T, int(v[3])) + 1):
            W = v - deltas - np.array([0, 0, 0, t])
            hit = B.get(W)
            if hit.any():
                for s in viola(nn, mm, W[hit]):
                    out.append((mov, s))

    z = np.zeros((1, 4), np.int64)
    mira(1, n, m - 1, z, 0)
    for h in range(2, m - 1):
        mira(2, n, m - h, z, n * (h // 2))
    for k in range(1, kmax + 1):
        c = cont[k].astype(np.int64)
        if n - k >= 2 * m + 1:
            mira(3, n - k, m, c, 0)
        elif n - k >= 4:
            mira(6, n - k, m, c, 0)
        if n - k >= 2 * (m - 1) + 1:
            mira(4, n - k, m - 1, c, 0)
        for h in range(2, m - 1):
            if n - k >= 2 * (m - h) + 1:
                mira(5, n - k, m - h, c, (n - k) * (h // 2))
    return out


for a in sys.argv[2:]:
    m = int(a)
    cont = bloques2.contenidos(m, kmax)
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        tot = Counter()
        ej = []
        for v in RES.get(f'{m},{n}', []):
            ds = destinos(m, n, v, cont)
            assert all(s for _, s in ds), v      # ningún v' en R \ X
            mejor = min((s for _, s in ds), key=len) if ds else frozenset({'sin v'})
            nombre = '+'.join(sorted(mejor))
            tot[nombre] += 1
            if len(ej) < 2:
                ej.append((tuple(v), nombre))
        print(f'm={m} n={n}: residuo {sum(tot.values())}; menor conjunto violado: {dict(tot)}; ej {ej}', flush=True)
