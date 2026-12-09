# Punto 4 de la revisión (BANDAS §5, monotonía vertical, línea 91).
# La nota acota por w + a la celda que está sobre la banda. Aquí z3 busca, en cada
# tablero, una solución de DS″ con b_k = 1 y la celda (2k+1, m-3) distinta de 0.
# Se espera unsat: esa celda vale siempre 0.
# Control: sin la condición s_k >= 2 con colgante, se espera sat (el colgante queda arriba).
# Uso: python3 celda_sobre_banda.py NMAX MMAX
import sys, time
from collections import Counter
sys.path.insert(0, '.')
from lib_bandas import *
import z3

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
MMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 13
t0 = time.time()


def busca(n, m, omite=()):
    S, var, cnt = modelo_ds2(n, m, tiempo_ms=120000, omite=omite)
    p = n // 2
    d, b = var['d'], var['b']
    S.add(z3.Or([z3.And(b[k] == 1, d[2 * k + 1][m - 3] != Z) for k in range(p)]))
    r = S.check()
    if r == z3.sat:
        sol, val, U = extrae(n, m, S.model(), var)
        return 'sat', val
    return str(r), None


res = Counter()
for n in range(3, NMAX + 1):
    for m in range(3, MMAX + 1):
        r, val = busca(n, m)
        res[r] += 1
        if r == 'sat':
            print('  CELDA NO NULA', (n, m))
            print(dibuja(val))
        elif r != 'unsat':
            print('  sin decidir', (n, m))
print('celda sobre la banda distinta de 0:', dict(res), '%.0fs' % (time.time() - t0))
print('Control: sin s_k >= 2 con colgante (y sin la prohibición de choques)')
for (n, m) in [(3, 5), (3, 6), (4, 6), (5, 7), (5, 8)]:
    r, val = busca(n, m, omite=('banda_colgante_s2', 'sin_choques'))
    print('  ', (n, m), r)
    if r == 'sat':
        print('   ' + dibuja(val).replace('\n', '\n   '))
        break
print('FIN %.0fs' % (time.time() - t0))
