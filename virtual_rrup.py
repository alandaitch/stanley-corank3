"""Variante ascendente: filas del tablero de la mas corta a la mas larga, por rondas.

En cada ronda, los niveles con necesidad positiva toman una fila cada uno, del nivel mas alto al mas bajo.
Despues la cadena toma una fila mas (nivel 0). Etiqueta = min(largo de la fila, necesidad).
La ronda forma una cadena. Falla si los niveles activos no son 1..p o si las etiquetas no decrecen estrictamente.
"""
import sys
from math import comb
from virtual_greedy import array_from_chains


def rrup(K, k, big):
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return [], "ok"
    J = max(ms) - 1
    need = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    rows = list(range(1, k)) + [k] * K
    pos = 0
    chains = []
    while any(x > 0 for x in need):
        active = [j for j in range(1, J + 1) if need[j] > 0]
        p = max(active)
        if active != list(range(1, p + 1)):
            return None, "niveles activos con hueco"
        if pos + p + 1 > len(rows):
            return None, "faltan filas"
        labs = {}
        for j in range(p, 0, -1):
            v = rows[pos]; pos += 1
            labs[j] = min(v, need[j])
        v0 = rows[pos]; pos += 1
        if v0 < labs[1]:
            return None, "fila del nivel 0 corta"
        for j in range(1, p):
            if not (labs[j] > labs[j + 1] or (labs[j] == k and labs[j + 1] == k)):
                return None, "orden estricto"
        for j in range(1, p + 1):
            need[j] -= labs[j]
        chains.append([labs[j] for j in range(1, p + 1)])
    return chains, "ok"


if __name__ == "__main__":
    from virtual_c import rows_from_chains
    from virtual_check import verify_rows, nested_rows
    from virtual_enum import candidates
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    for n in range(nmin, nmax + 1):
        tot = 0
        why = {}
        ex = {}
        for K in range(3, n):
            for big in candidates(n, K):
                tot += 1
                ch, w = rrup(K, n - K, big)
                why[w] = why.get(w, 0) + 1
                if ch is None:
                    ex.setdefault(w, (K, big))
                    continue
                J = max([m - 2 for m in big if m >= 3], default=0)
                M = array_from_chains(K, n - K, ch, J) if J else [[] for _ in range(n - K)]
                area = comb(n, 2) - comb(K, 2)
                sizes = [K] + big + [2] * (area - sum(comb(m, 2) for m in big))
                rows = rows_from_chains(n, M)
                assert nested_rows(rows)
                verify_rows(n, sizes, rows)
        print("n = %d | admisibles: %d | resultado: %s" % (n, tot, sorted(why.items())), {w: e for w, e in ex.items()}, flush=True)
