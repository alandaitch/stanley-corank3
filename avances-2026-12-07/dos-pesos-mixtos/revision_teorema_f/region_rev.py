"""Región R_m(n), X y h3max, escritos desde INDUCCION.md §1 y Lema 6. No importa induccion.py."""
from functools import lru_cache
from math import comb


@lru_cache(None)
def h3tab(n, m):
    """dict (sum c, sum v) -> max sum floor((n - 2c_t - v_t)/3), m sumandos, c_t + v_t <= m - 1, 2c_t + v_t <= n."""
    K2 = m * (m - 1)
    ops = [(c, v, (n - 2 * c - v) // 3) for c in range(m) for v in range(m - c) if 2 * c + v <= n]
    best = {(0, 0): 0}
    for _ in range(m):
        nuevo = {}
        for (sc, sv), val in best.items():
            for c, v, x in ops:
                k = (sc + c, sv + v)
                if k[0] > K2 or k[1] > K2:
                    continue
                if nuevo.get(k, -1) < val + x:
                    nuevo[k] = val + x
        best = nuevo
    return best


@lru_cache(None)
def h3uno(n, m, C, V):
    """El mismo máximo, con las sumas acotadas por (2C, 2V). Rápido con m grande."""
    ops = [(c, v, (n - 2 * c - v) // 3) for c in range(m) for v in range(m - c) if 2 * c + v <= n]
    best = {(0, 0): 0}
    for _ in range(m):
        nuevo = {}
        for (sc, sv), val in best.items():
            for c, v, x in ops:
                if sc + c > 2 * C or sv + v > 2 * V:
                    continue
                k = (sc + c, sv + v)
                if nuevo.get(k, -1) < val + x:
                    nuevo[k] = val + x
        best = nuevo
    return best.get((2 * C, 2 * V))


def h3max(n, m, C, V):
    if m >= 9:
        return h3uno(n, m, C, V)
    return h3tab(n, m).get((2 * C, 2 * V))


def o_de(n):
    x = n // 3
    return x if x % 2 == n % 2 else x - 1


def carga(v):
    return 3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5]


def en_R(v):
    n, m, H3, C, H, V = v
    if m < 2 or n < 4 or H3 < 1 or C < 1 or H < 0 or V < 0:
        return False
    if C + V > comb(m, 2) or 2 * C + V > n * (m // 2):
        return False
    if 3 * H3 + C + H > comb(n, 2) or carga(v) > n * m:
        return False
    hm = h3max(n, m, C, V)
    return hm is not None and H3 <= hm


def en_X(v):
    n, m, H3, C, H, V = v
    return carga(v) == n * m and V == 0 and H3 > m * o_de(n)


def blanco(v):
    return en_R(v) and not en_X(v)


def lista(n, m):
    """Todos los v de R_m(n), por enumeración directa."""
    out = []
    K = comb(m, 2)
    for C in range(1, K + 1):
        for V in range(0, K - C + 1):
            hm = h3max(n, m, C, V)
            if hm is None or 2 * C + V > n * (m // 2):
                continue
            for H3 in range(1, hm + 1):
                top = min((n * m - 3 * H3 - 4 * C - 2 * V) // 2, comb(n, 2) - 3 * H3 - C)
                for H in range(0, top + 1):
                    out.append((n, m, H3, C, H, V))
    return out
