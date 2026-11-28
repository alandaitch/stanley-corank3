"""Contraejemplo a la Conjetura G. Usa solo el Algoritmo G del autor (virtual_greedy.greedy).
Espacio lineal real: un punto central mas 4 grupos de 11 puntos (4 rectas concurrentes de PG(2,11))."""
import sys, itertools
sys.dont_write_bytecode = True
sys.path.append(__import__("os").path.abspath(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..")))
from virtual_greedy import greedy
q = 11
pt = {"inf": 0}
for g in range(4):
    for x in range(q):
        pt[(g, x)] = len(pt)
lines = [[0] + [pt[(g, x)] for x in range(q)] for g in range(4)]
lines += [[pt[(0, a)], pt[(1, b)], pt[(2, (a + b) % q)], pt[(3, (a + 2 * b) % q)]] for a in range(q) for b in range(q)]
n = len(pt)
pairs = [p for L in lines for p in itertools.combinations(sorted(L), 2)]
assert len(pairs) == len(set(pairs)) == n * (n - 1) // 2      # cada par de puntos esta en una sola recta
sizes = sorted((len(L) for L in lines), reverse=True)
K = sizes[0]
big = sizes[1:]
assert sum(max(0, s - i) for i, s in enumerate(big, start=1)) <= n - K   # condicion diagonal del Lema 12
print("n =", n, "| rectas:", len(lines), "| K =", K, "| otras rectas: 3 de 12 puntos y 121 de 4 puntos")
print("greedy del autor:", greedy(K, n - K, big))
