"""Perfiles numericos (no necesariamente geometricos): donde falla el algoritmo de cadenas.

Perfil: rayos g_L >= g_2 >= ... y exteriores de tamanos 3..t que no superan los pares cruzados.
Los pares sobrantes son exteriores de dos puntos.
Filtros necesarios para una geometria:
  F1  exteriores de a lo sumo t puntos (una por rayo).
  F2  para cada q, las exteriores restringidas a los rayos menos los q mayores caben en sus pares.
  F3  desigualdad (c) del Lema 1: E_i - k <= C(beta_i,2) - i*beta_i.
Uso: python3 perfiles_libres.py Wmax
"""
import sys
from collections import Counter
from math import comb

import rayos as R


def particiones(n, maxp):
    if n == 0:
        yield ()
        return
    for a in range(min(n, maxp), 0, -1):
        for rest in particiones(n - a, a):
            yield (a,) + rest


def multis(tmax, pares, tope):
    """Multiconjuntos de tamanos en [3, tmax], decrecientes, con suma de C(l,2) <= pares."""
    def rec(mx, left, cur):
        yield tuple(cur)
        if len(cur) >= tope:
            return
        for l in range(mx, 2, -1):
            c = comb(l, 2)
            if c <= left:
                cur.append(l)
                yield from rec(l, left - c, cur)
                cur.pop()
    yield from rec(tmax, pares, [])


def filtros(rayos, largas):
    t = len(rayos)
    # F2: quitar los q rayos mayores; cada exterior conserva al menos (l - q)^+ puntos.
    for q in range(0, t):
        resto = rayos[q:]
        cap = sum(a * b for i, a in enumerate(resto) for b in resto[i + 1:])
        dem = sum(comb(max(0, l - q), 2) for l in largas)
        if dem > cap:
            return "F2"
    # F3 con L = rayo mayor
    k = sum(rayos[1:])
    J = max(largas) - 2
    for i in range(1, J + 1):
        B = sum(1 for l in largas if l >= i + 2)
        E = sum(max(0, l - 1 - i) for l in largas)
        if E - k > comb(B, 2) - i * B:
            return "F3"
    return None


if __name__ == "__main__":
    Wmax = int(sys.argv[1])
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    for W in range(4, Wmax + 1):
        tot = fallan = fallan_filtrados = 0
        ejemplos = []
        for rayos in particiones(W, W):
            t = len(rayos)
            if t < 3:
                continue
            pares = sum(a * b for i, a in enumerate(rayos) for b in rayos[i + 1:])
            for largas in multis(t, pares, tope):
                if not largas:
                    continue
                tot += 1
                ext = largas + tuple([2] * (pares - sum(comb(l, 2) for l in largas)))
                res = R.tablero_rayos(rayos[0], rayos[1:], ext)
                if res is None:
                    fallan += 1
                    f = filtros(rayos, largas)
                    if f is None:
                        fallan_filtrados += 1
                        if len(ejemplos) < 6:
                            ejemplos.append((rayos, dict(Counter(largas))))
        print("W = %d | perfiles %d | fallan %d | fallan y pasan los filtros %d" % (W, tot, fallan, fallan_filtrados), flush=True)
        for ej in ejemplos:
            print("    rayos %s exteriores largas %s" % ej)
