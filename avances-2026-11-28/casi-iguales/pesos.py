"""Pesos casi iguales: a_p = C + e_p con C grande y desvios e_p genericos.

C = (m + 2) * suma(e) + 1. Entonces C supera la suma de los desvios (hecho H5).
Ademas dos multiconjuntos de masa <= n con distinto tamano tienen masas distintas.
"""
import itertools


def con_base(eps):
    m = len(eps)
    C = (m + 2) * sum(eps) + 1
    return [C + e for e in eps]


def orden_por_rectas(m, rectas, rng):
    """Lista de puntos que recorre rectas: una recta larga, despues rectas que la cortan."""
    largas = [L for L in rectas if len(L) >= 4] or list(rectas)
    L0 = list(rng.choice(largas))
    rng.shuffle(L0)
    lista = L0[:]
    vistos = set(lista)
    otras = [L for L in rectas if len(L) >= 3]
    rng.shuffle(otras)
    otras.sort(key=lambda L: -len(L))
    cambio = True
    while cambio:
        cambio = False
        for L in otras:
            nuevos = [x for x in L if x not in vistos]
            if nuevos and len(nuevos) < len(L):
                rng.shuffle(nuevos)
                lista += nuevos
                vistos.update(nuevos)
                cambio = True
                break
    resto = [x for x in range(m) if x not in vistos]
    rng.shuffle(resto)
    return lista + resto


def desvios(m, rectas, rng, patron):
    """Desvios genericos segun el patron."""
    B = m + 2
    if patron == "azar":
        return rng.sample(range(1, 10**9), m)
    if patron == "super":
        perm = list(range(m))
        rng.shuffle(perm)
        return [B ** perm[i] for i in range(m)]
    if patron in ("recta", "recta_dec", "recta_super"):
        lista = orden_por_rectas(m, rectas, rng)
        if patron == "recta_super":
            vals = [B ** k for k in range(m)]
        else:
            vals = sorted(rng.sample(range(1, 10**9), m))
        if patron == "recta_dec":
            vals = vals[::-1]
        e = [0] * m
        for k, x in enumerate(lista):
            e[x] = vals[k]
        return e
    raise ValueError(patron)


PATRONES = ["azar", "super", "recta", "recta_dec", "recta_super"]


def generico(eps, tope=200000):
    """Hipotesis (U) para pesos con_base(eps).

    Con C grande alcanza que multiconjuntos de igual tamano k <= m tengan sumas de desvios distintas.
    Devuelve True, False o None si el conteo supera el tope.
    """
    m = len(eps)
    from math import comb
    if sum(comb(m + k - 1, k) for k in range(1, m + 1)) > tope:
        return None
    for k in range(1, m + 1):
        vistos = set()
        for c in itertools.combinations_with_replacement(eps, k):
            s = sum(c)
            if s in vistos:
                return False
            vistos.add(s)
    return True
