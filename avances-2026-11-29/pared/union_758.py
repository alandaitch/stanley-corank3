"""Teorema M en el espacio de 758 puntos de `rayos`: A = rayos unitarios (D'), B = los 20 rayos de 37 puntos.

Uso: python3 union_758.py SEGUNDOS
Decide el criterio HT de B por programa entero. Si hay bases, arma las filas de B y controla apoyo y conteos.
"""
import sys
import time

import base as B
import colgantes as H
import mixto as M
import union_rayos as U


def main():
    segundos = int(sys.argv[1])
    m, R = U.construir(37, 20, 14, 3)
    p = 0
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    A = [L for L in rr if len(L) == 2]
    Bs = [L for L in rr if len(L) > 2]
    ptsA = set(x for L in A for x in L if x != p)
    lam = [len(ptsA.intersection(L)) for L in exts]
    b2 = {}
    for L, la in zip(exts, lam):
        for w in range(max(la, 1), len(L)):
            b2[w] = b2.get(w, 0) + 1
    S = M.S_de_b(b2)
    ordenB = tuple([len(ptsA)] + [len(L) - 1 for L in Bs])
    area = sum(ordenB[i] * ordenB[j] for i in range(len(ordenB)) for j in range(i + 1, len(ordenB)))
    alturas = sum(sum(ordenB[:j]) for j in range(1, len(ordenB)))
    print("tablero de B: E(17, 37^20) | area %d | suma de S_w %d | S_1 %d | suma de alturas %d" % (
        area, sum(S.values()), S[1], alturas), flush=True)
    t0 = time.time()
    bases = M.ht_bases(ordenB, S, tiempo=segundos)
    if bases is None:
        print("HT entero: sin solucion en %.0f s (sin decidir)" % (time.time() - t0))
        return
    torres = M.ht_etiquetas(ordenB, bases, S)
    print("HT entero: bases halladas en %.0f s | reparto: %s" % (time.time() - t0, torres is not None), flush=True)
    if torres is not None:
        filas = H.construir(ordenB, torres)
        print("filas de B correctas:", B.filas_ok(ordenB, filas, b2))
        print("bases por torre:", {j: sorted(v, reverse=True) for j, v in bases.items()})


if __name__ == "__main__":
    main()
