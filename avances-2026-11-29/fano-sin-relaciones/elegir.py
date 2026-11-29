"""Busca vectores de 7 pesos con sumas de subconjuntos distintas y sin a_i = a_j + a_k (j = k incluido).
Recorre conjuntos crecientes con DFS y poda; imprime los de menor suma con maximo <= MAX."""
import sys

MAX = int(sys.argv[1])
mejor = [None]


def dfs(c, sums, tot):
    if mejor[0] and tot + (7 - len(c)) * (c[-1] + 1 if c else 1) >= mejor[0][0]:
        return
    if len(c) == 7:
        mejor[0] = (tot, list(c))
        print(tot, c, flush=True)
        return
    for a in range((c[-1] + 1) if c else 1, MAX + 1):
        if any(a + s in sums for s in sums):
            continue  # suma repetida: a + S = T
        if any(a == x + y for x in c for y in c) or any(x == a + y for x in c for y in c):
            continue
        dfs(c + [a], sums | {a + s for s in sums}, tot + a)


dfs([], {0}, 0)
