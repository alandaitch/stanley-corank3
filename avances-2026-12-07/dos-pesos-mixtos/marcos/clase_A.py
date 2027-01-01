"""K_A: cotas (a), (b), (c), (d), (f) y carga <= max de carga de G, fuera de X.
Mide el exceso máximo de G (carga - nm) y |K_A \\ G| en la franja.
Uso: python3 clase_A.py m [m ...]"""
import sys
import numpy as np
import kclase as kc
from comun import *

for a in sys.argv[1:]:
    m = int(a)
    for n in (2 * m + 1, 2 * m + 2, 2 * m + 3):
        G = Gset(n, m)
        ex = max(carga(v) for v in G) - n * m
        GR = [v for v in G if 0 < carga(v) - n * m and v[1] + v[3] <= m * (m - 1) // 2]
        exR = max((carga(v) - n * m for v in GR), default=0)
        K = kc.mascara_K(n, m, ex)
        ini = [tuple(int(x) for x in r) for r in np.argwhere(K)]
        sinG = [v for v in ini if v not in G]
        print(f'm={m} n={n}: exceso máximo de G {ex} (con (b): {exR}); |K_A|={len(ini)} |K_A \\ G|={len(sinG)}', flush=True)
