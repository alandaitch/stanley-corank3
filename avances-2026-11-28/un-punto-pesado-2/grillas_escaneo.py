"""Escaneo cerrado de grillas m x n con p el punto del infinito de las rectas cortas.

Marca si vale (*) (lema 10.5) y si los anchos caben en torres (n-1 <= m) o en puentes (n-1 <= 2m).
Uso: python3 grillas_escaneo.py MMAX NMAX [MMIN]
"""
import sys

import grandes as G
import nucleo as K
from cobertura import cond_101p_general

mmax, nmax = int(sys.argv[1]), int(sys.argv[2])
mmin = int(sys.argv[3]) if len(sys.argv) > 3 else 3
for m in range(mmin, mmax + 1):
    lin = []
    for n in range(m, nmax + 1):
        mm, R = G.grilla(m, n, [(1, 0, 0)])
        p = m * n
        r, e = K.perfil(mm, R, p)
        c = cond_101p_general(r, e)
        lmax = max(e)
        cabe = "t" if lmax - 1 <= m else ("p" if lmax - 1 <= 2 * m else "x")
        lin.append("%d:%s%s" % (n, "E" if c else "-", cabe))
    print("m=%d" % m, " ".join(lin), flush=True)
