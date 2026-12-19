"""¿Acepta un dador al par G? Control del argumento de O2 con m par y x_q + delta_q <= 1.

Corre el Teorema P+ con la regla del Lema S sobre los perfiles de controles.py a.
Cuenta los casos con par G y dadores tras el Paso 4, y si algún dador acepta al par G.
Cuenta las veces que el Paso 5 corre con dadores.
Uso: python3 dadores_G.py N mmin mmax
"""
import sys
import itertools
from collections import Counter
from controles import cajas_par
from rp_lib import resolver_pmas

N, m0, m1 = map(int, sys.argv[1:4])
for m in range(m0, m1 + 1, 2):
    c = Counter()
    for comb in itertools.combinations_with_replacement(cajas_par(m), N):
        K = sum(q[0] for q in comb)
        Hs = sum(q[1] for q in comb)
        Vp = sum(q[2] for q in comb)
        if K % 2 or Hs % 2 or Hs + Vp == 0:
            continue
        reg = {}
        resolver_pmas(N, m, list(comb), 'no_dador', reg)
        c['perfiles'] += 1
        for k, v in reg.items():
            if k in ('xj_max', 'subida_j_max'):
                c[k + '_' + str(v)] += 1
            else:
                c[k] += v
    print('N', N, 'm', m, dict(sorted(c.items())), flush=True)
