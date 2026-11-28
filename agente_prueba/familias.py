"""Familias de parametros de espacios lineales REALES (restricciones de planos) y casos al azar admisibles.
Cada caso: (nombre, n, K, big) con big = tamanos de las rectas de 3 o mas puntos distintas de L0."""
import random
from math import comb


def reales(qs):
    out = []
    for q in qs:
        # (a) PG(2,q) menos s puntos de una recta
        for s in range(0, q):
            rest = q + 1 - s
            big = [q + 1] * (q * q + q - s * q - 1) + [q] * (s * q) + ([rest] if rest >= 3 else [])
            out.append(("PG(2,%d) menos %d puntos alineados" % (q, s), q * q + q + 1 - s, q + 1, big))
        # (b) c rectas concurrentes
        for c in range(3, q + 2):
            out.append(("%d rectas concurrentes de PG(2,%d)" % (c, q), c * q + 1, q + 1, [q + 1] * (c - 1) + [c] * (q * q)))
        # (c) 3 y 4 rectas en posicion general
        if q >= 3:
            out.append(("triangulo en PG(2,%d)" % q, 3 * q, q + 1, [q + 1] * 2 + [3] * ((q - 1) ** 2)))
        if q >= 4:
            out.append(("4 rectas generales en PG(2,%d)" % q, 4 * q - 2, q + 1, [q + 1] * 3 + [4] * ((q - 2) * (q - 3)) + [3] * (6 * (q - 2))))
        # (e) AG(2,q) mas s puntos del infinito
        for s in range(1, q + 2):
            big = [q + 1] * (s * q - 1) + [q] * ((q + 1 - s) * q) + ([s] if s >= 3 else [])
            out.append(("AG(2,%d) mas %d puntos impropios" % (q, s), q * q + s, q + 1, big))
    out.append(("5 rectas generales, orden 13", 60, 14, [14] * 4 + [5] * 73 + [4] * 90 + [3] * 15))
    return [c for c in out if c[2] >= 3 and any(m >= 3 for m in c[3]) and all(m <= c[2] for m in c[3])]


def admisible(n, K, big):
    k = n - K
    big = sorted(big, reverse=True)
    if any(m > K or m < 3 for m in big):
        return False
    if sum(comb(m, 2) for m in big) > comb(n, 2) - comb(K, 2):
        return False
    return sum(max(0, m - i - 1) for i, m in enumerate(big)) <= k


def azar(rng, Kmax, kmax):
    """Multiconjunto admisible al azar. Mezcla tamanos chicos y grandes."""
    while True:
        K = rng.randint(3, Kmax)
        k = rng.randint(1, kmax)
        n = K + k
        left = comb(n, 2) - comb(K, 2)
        big = []
        dc = 0
        modo = rng.choice(["uniforme", "pocas largas", "mixto", "denso"])
        tries = 0
        while tries < 400:
            tries += 1
            if modo == "uniforme":
                m = rng.randint(3, K)
            elif modo == "pocas largas":
                m = rng.randint(max(3, K - 2), K) if rng.random() < 0.08 else rng.randint(3, min(K, 5))
            elif modo == "denso":
                m = rng.randint(max(3, K - 1), K)
            else:
                m = rng.choice([3, 4, K, max(3, K // 2)])
            cand = sorted(big + [m], reverse=True)
            if admisible(n, K, cand):
                big = cand
            elif rng.random() < 0.3:
                break
        if big:
            return n, K, big
