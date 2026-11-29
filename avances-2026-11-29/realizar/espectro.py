"""Compara tres conjuntos de vectores con masa n:
M_n: vectores h de (N, a), N simple de rango 3 con m <= n puntos, pesos con suma n (todos).
P_n: O-sucesiones puras (1, 3, ...) de grado de zocalo n-3 en 3 variables (todas).
A_n: funciones de Hilbert de arreglos vistos en un muestreo al azar (con alineaciones).
Uso: python3 espectro.py n segundos semilla
"""
import itertools
import random
import sys
import time

from nucleo import hvec, hilbert
from objetivos import cat
from busqueda import vecino, inicial


def comps(n, m):
    if m == 1:
        yield (n,)
        return
    for a in range(1, n - m + 2):
        for r in comps(n - a, m - 1):
            yield (a,) + r


def M(n):
    out = set()
    for m in range(4, n + 1):
        for big in cat(m):
            for w in set(tuple(sorted(c)) for c in comps(n, m)) if not big else comps(n, m):
                out.add(hvec(m, list(big), list(w)))
    return out


def P(n):
    d = n - 3
    mons = [(a, b, d - a - b) for a in range(d + 1) for b in range(d + 1 - a)]
    out = set()
    for k in range(1, len(mons) + 1):
        for S in itertools.combinations(mons, k):
            if any(all(s[i] == 0 for s in S) for i in range(3)):
                continue
            gam = set()
            for s in S:
                for t in itertools.product(*(range(x + 1) for x in s)):
                    gam.add(t)
            h = [0] * (d + 1)
            for t in gam:
                h[sum(t)] += 1
            out.add(tuple(h))
    return out


def A(n, seg, rng):
    out = set()
    t_fin = time.time() + seg
    arr = inicial(n, rng, 6)
    k = 0
    while time.time() < t_fin:
        k += 1
        if k % 50 == 0:
            arr = inicial(n, rng, 6)
        nu = vecino(arr, rng, 6)
        if len(nu) >= 3:
            arr = nu
        hil, puro, art = hilbert(arr)
        if art and hil and len(hil) == n - 2:
            out.add(hil)
    return out, k


if __name__ == "__main__":
    n, seg, sem = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(sem)
    Mn = M(n)
    Pn = P(n) if n <= 7 else None
    An, k = A(n, seg, rng)
    print("n =", n, "| M:", len(Mn), "| A:", len(An), "(muestras %d)" % k, "| P:", len(Pn) if Pn else "-")
    print("M sin A:", sorted(Mn - An))
    print("A sin M:", sorted(An - Mn))
    if Pn:
        print("A fuera de P:", sorted(An - Pn))
        print("P sin A:", sorted(Pn - An))
        print("P sin M:", sorted(Pn - Mn))
