"""Espacios lineales abstractos con rayos prescritos por p.

Puntos: p = 0; L_0 \\ p = A (g1 puntos); rayos B_2, ..., B_d (tamanos G_i).
Rectas sin p: transversales parciales de la particion {A, B_2, ..., B_d}, dos a dos con a lo sumo un punto comun.
Se generan al azar (rectas largas primero), se completan con rectas de 2 puntos.
Todo espacio asi generado es un espacio lineal simple de rango 3 (cada par en exactamente una recta).
"""
import random
import itertools


def genera(rng, g1, G, n_largas, tam_largas, n_tri, intentos=4000, forzar_max=None):
    """g1 = |A|; G = lista de tamanos de rayos (sin L_0); n_largas rectas de tamano en tam_largas;
    n_tri triangulos (intentos al azar). Devuelve (m, rectas) con p = 0."""
    partes = []
    idx = 1
    A = list(range(idx, idx + g1)); idx += g1
    partes.append(A)
    for gi in G:
        partes.append(list(range(idx, idx + gi))); idx += gi
    m = idx
    parte_de = {}
    for j, P in enumerate(partes):
        for x in P:
            parte_de[x] = j
    cubiertos = set()
    rectas = []

    def agrega(S):
        S = sorted(S)
        for u, v in itertools.combinations(S, 2):
            if (u, v) in cubiertos:
                return False
        for u, v in itertools.combinations(S, 2):
            cubiertos.add((u, v))
        rectas.append(frozenset(S))
        return True

    # recta maxima forzada (opcional): un punto de cada una de las partes indicadas
    if forzar_max is not None:
        S = [rng.choice(partes[j]) for j in forzar_max]
        agrega(S)
    for _ in range(n_largas):
        s = rng.choice(tam_largas)
        if s > len(partes):
            continue
        for _ in range(50):
            js = rng.sample(range(len(partes)), s)
            S = [rng.choice(partes[j]) for j in js]
            if agrega(S):
                break
    hechos = 0
    for _ in range(intentos):
        if hechos >= n_tri:
            break
        js = rng.sample(range(len(partes)), 3)
        S = [rng.choice(partes[j]) for j in js]
        if agrega(S):
            hechos += 1
    # rayos por p
    for P in partes:
        rectas.append(frozenset([0] + P))
    # completar con rectas de 2 puntos
    for u in range(1, m):
        for v in range(u + 1, m):
            if parte_de[u] != parte_de[v] and (u, v) not in cubiertos:
                rectas.append(frozenset((u, v)))
    return m, rectas
