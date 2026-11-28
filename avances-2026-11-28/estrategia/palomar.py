"""Instancia de local/PALOMAR_CONJETURA_C.md: z=(0,0), x_i=(i,1), a_i=(2i,2)."""
import itertools


def lineas_racionales(P):
    m = len(P)
    big = set()
    for i, j in itertools.combinations(range(m), 2):
        L = tuple(k for k in range(m) if (P[j][0] - P[i][0]) * (P[k][1] - P[i][1])
                  - (P[j][1] - P[i][1]) * (P[k][0] - P[i][0]) == 0)
        if len(L) >= 3:
            big.add(L)
    return sorted(big)


def palomar(m):
    P = [(0, 0)] + [(i, 1) for i in range(1, m + 1)] + [(2 * i, 2) for i in range(1, m + 1)]
    a = [m] + [1] * m + [2 * m * 2 ** (i - 1) for i in range(1, m + 1)]
    orden = list(range(1, m + 1)) + [0]  # x_1..x_m, despues z; queda la recta de anclas
    return len(P), lineas_racionales(P), a, orden
