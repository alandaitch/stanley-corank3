"""Prueba del núcleo con la configuración de MEZCLA, §4: vector (8, 2, 1, 1, 4, 0).

1. Controla una cuadrícula relajada hecha a mano.
2. Arma G_Q^0 con mi Lema 5 y controla pureza y serie.
3. Arma el ideal 3D con seis pares (w, a) y lo controla.
4. Control negativo: quita una unidad de K y espera una falla.

Uso: python3 prueba_nucleo.py
"""
from itertools import combinations

import nucleo as nu

n, m = 8, 2
Q, T = list(range(8)), [8, 9]
grandes = [{0, 1, 2, 8}, {3, 4, 8, 9}, {2, 5, 9}, {0, 6, 9}, {1, 7, 9}, {5, 6, 8}]
cubiertos = {(p, q) for L in grandes for p, q in combinations(sorted(L), 2)}
rectas = [set(L) for L in grandes] + [{p, q} for p, q in combinations(range(10), 2)
                                      if (p, q) not in cubiertos]
nu.es_espacio_lineal(range(10), rectas)

W, A, Z, WA, DW = nu.W_, nu.A_, nu.CERO, nu.WA, nu.DW
filas = [[W, Z, Z, Z, W, Z, WA, A],
         [DW, W, W, Z, W, Z, W, Z]]
v = (8, 2, 1, 1, 4, 0)
S, K = nu.verifica(n, m, filas, v)
print('cuadrícula relajada para', v, '| S =', sorted(S), '| K =', sorted(K))

L3 = sum(1 for L in rectas if len(L & set(Q)) == 3)
GQ0 = nu.lema5(n, L3, S, K)
rq = list({frozenset(L & set(Q)) for L in rectas if len(L & set(Q)) >= 2})
hq = nu.serie_dual({p: 1 for p in Q}, [set(L) for L in rq])
nu.controla_ideal(GQ0, n - 3, hq)
print('G_Q^0 puro, con la serie de Q:', hq)

for w, a in [(1, 1), (2, 1), (3, 1), (3, 2), (4, 3), (5, 2)]:
    pesos = {p: w for p in Q}
    pesos.update({t: a for t in T})
    G = nu.ideal_3d(n, m, filas, GQ0, set(), w, a)
    nu.controla_ideal(G, sum(pesos.values()) - 3, nu.serie_dual(pesos, rectas))
    print('ideal 3D correcto con (w, a) =', (w, a), '|', len(G), 'monomios')

unidad = (1, n - 3 - 1, 0)
assert unidad in GQ0
pesos = {p: 2 for p in Q}
pesos.update({t: 1 for t in T})
try:
    G = nu.ideal_3d(n, m, filas, set(GQ0) - {unidad}, set(), 2, 1)
    nu.controla_ideal(G, sum(pesos.values()) - 3, nu.serie_dual(pesos, rectas))
    print('CONTROL NEGATIVO NO DETECTADO')
except AssertionError as e:
    print('control negativo: sin la unidad', unidad, 'el control falla:', str(e)[:60])
