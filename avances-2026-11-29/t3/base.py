"""Base comun de los experimentos de T3.

Reusa el buscador completo de casi-iguales y las geometrias de rectas-de-tres.
Orden de borrado libre. Ordenes de bloques libres.
"""
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
AV28 = os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-28"))
sys.path.insert(0, os.path.join(AV28, "estrategia"))
sys.path.insert(0, os.path.join(AV28, "casi-iguales"))
sys.path.insert(0, os.path.join(AV28, "rectas-de-tres"))

from geom import Geo, catalogo, hvec_recursivo  # noqa: E402
from buscador import Busca, verificar_pila  # noqa: E402
from nucleo import fano, ag23, sts13, sts15, restringir, rango3, azar_triples  # noqa: E402


def catalogo3(mmin, mmax):
    """Geometrias del catalogo con rectas de 3 puntos como maximo."""
    out = []
    for m in range(mmin, mmax + 1):
        for big in catalogo(m):
            if all(len(L) <= 3 for L in big):
                out.append((m, [tuple(L) for L in big]))
    return out


def pesos(m, rng, modo):
    """Modos de pesos. 'casi': casi iguales genericos. 'casi2': casi iguales con empates."""
    if modo == "uno":
        return [1] * m
    if modo == "casi":
        # cumple (CI): peso minimo mayor que (m - 2) por la diferencia maxima
        D = rng.choice([m + 2, 2 * m, 4 * m, 10 * m])
        base = (m + 1) * D + rng.randint(1, 50)
        return [base + e for e in rng.sample(range(0, D), m)]
    if modo == "casi2":
        base = rng.choice([40, 60])
        return [base + rng.randint(0, 3) for _ in range(m)]
    if modo == "perm":
        return rng.sample(range(1, 3 * m), m)
    if modo == "ancho":
        return rng.sample(range(1, 2000), m)
    if modo == "geo":
        return [rng.choice([1, 1, 2, 3, 5, 8, 13, 21, 34]) for _ in range(m)]
    if modo == "u5":
        return [rng.randint(1, 5) for _ in range(m)]
    if modo == "u12":
        return [rng.randint(1, 12) for _ in range(m)]
    if modo == "pocos":
        a = [rng.randint(1, 2) for _ in range(m)]
        for i in rng.sample(range(m), rng.randint(1, min(4, m))):
            a[i] = rng.randint(3, 40)
        return a
    raise ValueError(modo)


MODOS = ["casi", "casi2", "perm", "ancho", "geo", "u5", "u12", "pocos"]
