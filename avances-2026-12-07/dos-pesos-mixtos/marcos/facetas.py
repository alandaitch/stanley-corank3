"""Facetas exactas de conv(G_m(n)) en (H3, C, H, V) y huecos: puntos enteros de conv(G) fuera de G.
La normal de cada faceta sale exacta de sus cuatro vértices (determinantes enteros).
Uso: python3 facetas.py m n [n ...]"""
import sys
from math import gcd
from functools import reduce
import numpy as np
from scipy.spatial import ConvexHull
from comun import *


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def normal(P):
    """Normal entera del hiperplano por 4 puntos de Z^4."""
    D = [[int(P[i][k] - P[0][k]) for k in range(4)] for i in range(1, 4)]
    a = []
    for k in range(4):
        M = [[r[c] for c in range(4) if c != k] for r in D]
        a.append((-1) ** k * det3(M))
    g = reduce(gcd, [abs(x) for x in a])
    return [x // g for x in a] if g else None


def facetas(G):
    """Lista de (a, b) con a·x <= b para todo x de G, una por faceta."""
    hull = ConvexHull(G.astype(float))
    cen = G.mean(axis=0)
    fac = set()
    for simp in hull.simplices:
        P = G[simp]
        a = normal(P)
        if a is None:
            continue
        b = sum(a[k] * int(P[0][k]) for k in range(4))
        if sum(a[k] * cen[k] for k in range(4)) > b:
            a = [-x for x in a]
            b = -b
        fac.add((tuple(a), b))
    # control exacto: todo G cumple cada faceta
    A = np.array([a for a, b in fac], dtype=np.int64); B = np.array([b for a, b in fac], dtype=np.int64)
    assert np.all(G.astype(np.int64) @ A.T <= B)
    return sorted(fac)


def huecos(G, fac):
    A = np.array([a for a, b in fac], dtype=np.int64); B = np.array([b for a, b in fac], dtype=np.int64)
    lo = G.min(axis=0); hi = G.max(axis=0)
    grid = np.stack(np.meshgrid(*[np.arange(lo[i], hi[i] + 1) for i in range(4)], indexing='ij'), -1).reshape(-1, 4)
    P = grid[np.all(grid @ A.T <= B, axis=1)]
    S = {tuple(r) for r in G.tolist()}
    return len(P), [tuple(r) for r in P.tolist() if tuple(r) not in S]


def texto(a, b):
    nom = ['H3', 'C', 'H', 'V']
    s = ' '.join(f'{a[k]:+d}{nom[k]}' for k in range(4) if a[k])
    return f'{s} <= {b}'


if __name__ == '__main__':
    m = int(sys.argv[1])
    for x in sys.argv[2:]:
        n = int(x)
        G = gdp2.G(n, m)
        fac = facetas(G)
        nP, hu = huecos(G, fac)
        print(f'm={m} n={n}: |G|={len(G)}, {len(fac)} facetas; puntos enteros de conv(G) {nP}, huecos {len(hu)} {hu[:10]}', flush=True)
        for a, b in fac:
            print('   ', texto(a, b), flush=True)
