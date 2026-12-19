"""Cuadrículas de ejemplo (testigo de induccion.dp_capas), controladas con induccion.controla.
Uso: python3 testigos.py n,m,H3,C,H,V [...]"""
import sys
from comun import *
import induccion as ind
NOM = {0: '0', 1: 'a', 2: 'w', 3: 'W', 4: 'D'}   # W = w+a, D = 2w
_c = {}
for arg in sys.argv[1:]:
    v = tuple(int(x) for x in arg.split(','))
    n, m = v[0], v[1]
    if (n, m) not in _c:
        _c[(n, m)] = ind.dp_capas(n, m, 10 ** 6, 10 ** 6, 10 ** 6)
    f = ind.testigo(_c[(n, m)], n, m, v)
    if f is None:
        print(v, 'sin cuadrícula'); continue
    ind.controla(v, f)
    print(v, 'carga', carga(v[2:]), 'nm', n * m)
    for r in f:
        print('   ', ' '.join(NOM[x] for x in r))
