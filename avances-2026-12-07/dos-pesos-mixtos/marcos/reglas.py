"""Paso 1: ¿qué cotas de (a) a (f) valen en todo G? ¿Cuánto supera G la cota (e)?
Uso: python3 reglas.py m nmin nmax"""
import sys
from comun import *

m, n0, n1 = map(int, sys.argv[1:4])
for n in range(n0, n1 + 1):
    G = Gset(n, m)
    R, X = Rset(n, m)
    viol = {c: 0 for c in 'bcdef'}
    ej = {}
    maxexc = -10 ** 9
    for v in G:
        h = cotas(n, m, v)
        for c in 'bcdef':
            if h[c] < 0:
                viol[c] += 1
                ej.setdefault(c, (v, h[c]))
        maxexc = max(maxexc, -h['e'])
    faltan = R - X - G
    print(f'm={m} n={n}: |G|={len(G)} |R|={len(R)} |X|={len(X)} |R\\X\\G|={len(faltan)}; '
          f'G viola: {viol}; carga max - nm = {maxexc}; ejemplos {ej}', flush=True)
