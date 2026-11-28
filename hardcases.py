"""Casos densos estructurados: PG(2,q) menos k puntos de una recta. Pesos unitarios.
Busca una pila con clases ordenadas por tamano. Uso: python3 hardcases.py limite
"""
import sys
from pgplanes import pg2, restrict
from sortedstack import search

sys.setrecursionlimit(10000)
limit = int(sys.argv[1])
for q in (3, 5, 7):
    m, lines = pg2(q)
    L0 = lines[0]
    for k in range(1, q + 2):
        keep = [p for p in range(m) if p not in L0[:k]]
        mm, ll = restrict(m, lines, keep)
        r, nodes = search(mm, ll, limit)
        print("PG(2,%d) menos %d puntos de una recta: %d puntos -> %s (nodos %d)" % (q, k, mm, r, nodes), flush=True)
