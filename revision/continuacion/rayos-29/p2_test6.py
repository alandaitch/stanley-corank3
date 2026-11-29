"""Corolario 20, caso H = 2: pared de unidades con torre no creciente (Teorema 1).
Arma pi_s = (1,...,1, a + j_s) y verifica contra h por bases.
Uso: python3 p2_test6.py mmin mmax
"""
import sys
from collections import Counter
from p2_core import *

mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
st = Counter()
for m in range(mmin, mmax + 1):
    for rectas in catalogo(m):
        for p in range(m):
            rayos, exts = datos(m, rectas, p)
            if max(len(L) for L in exts) != 2:
                continue
            g = sorted((len(L) for L in rayos), reverse=True)
            W = m - 1
            gT = g[1:]
            k = W - g[0]
            hmax = max(gT) - 1
            z = lambda u: sum(max(x - u, 0) for x in gT)
            js = [sum(1 for u in range(1, hmax + 1) if z(u) >= s) for s in range(1, k + 1)]
            if not es_T_torre(js, gT) and k > 0:
                st["torre mal"] += 1
                continue
            for a in (1, 2, 5):
                n = W + a
                pisos = []
                for s in range(1, k + 1):
                    Hs = W - s - js[s - 1]
                    pisos.append([1] * Hs + [a + js[s - 1]])
                pes = [1] * m
                pes[p] = a
                h = h_dual_bases(m, rectas, pes)
                v = verificar(ideal_de_pisos(pisos), h, n - 3)
                st[v[:8]] += 1
    print(m, dict(st), flush=True)
