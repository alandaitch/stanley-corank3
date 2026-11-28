"""Regla voraz explicita para el Modelo C (sin programacion entera).

Tablero: K filas de largo k, despues filas de largo k-1, ..., 1.
Niveles j = 1..J. El nivel j cuenta las cadenas de tamano >= j+1. Necesidad R_j = sum_i (m_i - j)^+, m_i = K_i - 1.
Cada cadena usa una fila extra (nivel 0) con la misma etiqueta que su nivel 1.
Regla: recorre las filas de la mas larga a la mas corta. Cada fila va al nivel con mayor necesidad restante,
entre los niveles con una cadena disponible. Etiqueta = min(largo de la fila, necesidad, etiqueta previa - 1).
Salida: etiquetas T[i][j-1] = ultima fila de la pila donde la cadena i tiene tamano >= j+1.
"""
import sys
from math import comb


def greedy(K, k, big):
    """big: tamanos de las rectas grandes distintas de L0. Devuelve la lista de cadenas (etiquetas) o None."""
    ms = [m - 1 for m in big if m >= 3]
    if not ms:
        return []
    J = max(ms) - 1
    need = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]
    rows = [k] * K + list(range(k - 1, 0, -1))
    chains = []          # chains[i] = lista de etiquetas por nivel 1..
    count = [0] * (J + 2)
    opened = False       # hay una fila de nivel 0 tomada y falta el nivel 1 de esa cadena
    for v in rows:
        if opened:
            lab = min(v, need[1])
            chains.append([lab])
            need[1] -= lab
            count[1] += 1
            opened = False
            continue
        best = None
        for j in range(1, J + 1):
            if need[j] <= 0:
                continue
            if j >= 2 and count[j] >= count[j - 1]:
                continue
            if best is None or need[j] > need[best]:
                best = j
        if best is None:
            continue
        if best == 1:
            opened = True          # esta fila es el nivel 0 de una cadena nueva
            continue
        i = count[best]
        prev = chains[i][best - 2]
        cap = prev if (prev == k and v == k) else prev - 1
        lab = min(v, need[best], cap)
        if lab <= 0:
            continue
        chains[i].append(lab)
        need[best] -= lab
        count[best] += 1
    if opened or any(x > 0 for x in need):
        return None
    return chains


def array_from_chains(K, k, chains, J):
    """M[s][j-1] = cantidad de cadenas con etiqueta de nivel j >= s+1 (s desde 0)."""
    M = [[0] * J for _ in range(k)]
    for ch in chains:
        for j, lab in enumerate(ch):
            for s in range(lab):
                M[s][j] += 1
    return M


def solve_greedy(n, K, big):
    k = n - K
    chains = greedy(K, k, big)
    if chains is None:
        return None
    J = max([m - 2 for m in big if m >= 3], default=0)
    if J == 0:
        return [[] for _ in range(k)]
    return array_from_chains(K, k, chains, J)


if __name__ == "__main__":
    from virtual_c import rows_from_chains
    from virtual_check import verify_rows, nested_rows
    from virtual_enum import candidates
    nmin, nmax = int(sys.argv[1]), int(sys.argv[2])
    for n in range(nmin, nmax + 1):
        tot = bad = 0
        ex = []
        for K in range(3, n):
            for big in candidates(n, K):
                tot += 1
                M = solve_greedy(n, K, big)
                if M is None:
                    bad += 1
                    if len(ex) < 6:
                        ex.append((K, big))
                    continue
                area = comb(n, 2) - comb(K, 2)
                sizes = [K] + big + [2] * (area - sum(comb(m, 2) for m in big))
                rows = rows_from_chains(n, M)
                assert nested_rows(rows), ("no anidada", n, K, big)
                verify_rows(n, sizes, rows)
        print("n = %d | admisibles: %d | la regla voraz falla en: %d" % (n, tot, bad), ex, flush=True)
