"""Contraejemplo a la regla voraz (Algoritmo G), hallado por el revisor de la seccion 11.

Espacio lineal real: PG(2,11) restringido a 4 rectas concurrentes. 45 puntos, 4 rectas de 12 puntos y 121 de 4 puntos.
El Algoritmo G no termina bien. Las condiciones del Teorema 9 si tienen solucion entera.
El script arma el espacio, corre el Algoritmo G, resuelve por programacion entera y verifica la pila completa.
"""
import itertools
from math import comb
from virtual_greedy import greedy
from virtual_c import solve_c, rows_from_chains
from virtual_check import verify_rows, nested_rows
from nested_check import hvec_closed
from virtual_check import hvec_from_sizes

q = 11
pt = {"inf": 0}
for g in range(4):
    for x in range(q):
        pt[(g, x)] = len(pt)
lines = [[0] + [pt[(g, x)] for x in range(q)] for g in range(4)]
lines += [[pt[(0, a)], pt[(1, b)], pt[(2, (a + b) % q)], pt[(3, (a + 2 * b) % q)]] for a in range(q) for b in range(q)]
n = len(pt)
pairs = [p for L in lines for p in itertools.combinations(sorted(L), 2)]
assert len(pairs) == len(set(pairs)), "dos rectas comparten dos puntos"
two = [list(p) for p in itertools.combinations(range(n), 2) if p not in set(pairs)]
all_lines = [tuple(sorted(L)) for L in lines] + [tuple(p) for p in two]
sizes = sorted((len(L) for L in all_lines), reverse=True)
assert sum(comb(s, 2) for s in sizes) == comb(n, 2)
K = sizes[0]
big = [s for s in sizes[1:] if s >= 3]
print("puntos:", n, "| rectas de 3 puntos o mas:", len(lines), "| rectas de 2 puntos:", len(two), "| K =", K)
print("Algoritmo G:", "termina bien" if greedy(K, n - K, big) is not None else "NO termina bien")
M = solve_c(n, sizes, K, time_limit=900)
assert M is not None, "sin solucion entera"
rows = rows_from_chains(n, M)
assert nested_rows(rows)
h = verify_rows(n, sizes, rows)
assert h == hvec_from_sizes(n, sizes) == hvec_closed(n, all_lines, [1] * n)
print("Teorema 9: solucion entera hallada. Pila verificada: ideal de orden, pureza y funcion de Hilbert.")
