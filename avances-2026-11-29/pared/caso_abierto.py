"""Estudio del primer perfil medido fuera de 10.1', M y D: PG(2,9)[41] con semilla 3, p = 32.

Imprime el perfil, las hipotesis del tablero interior, los cortes A | B y prueba certificados directos.
"""
import pickle
import sys
import time
from collections import Counter

import base as B
import exp_mixto_general as MG
import mixto as M
import triangulo as T
sys.path.insert(0, B.UPP2)
import cobertura as COB  # noqa: E402
import grandes as G  # noqa: E402


def buscar_espacio(sem, nom, p, rayos):
    for nombre, m, R in G.familia(semilla=sem):
        if nombre != nom:
            continue
        r, e = B.perfil_completo(m, R, p)
        if r == rayos:
            return m, R
    raise SystemExit("no hallado")


def main():
    rayos = (2, 2, 2, 2, 3, 3, 5, 7, 7, 7)
    m, R = buscar_espacio(3, "PG(2,9)[41]", 32, rayos)
    p = 32
    pickle.dump((m, R, p), open("registros/caso_abierto.pkl", "wb"))
    r, ext = B.perfil_completo(m, R, p)
    print("puntos", m, "rayos", r)
    print("exteriores por tamano", sorted(Counter(ext).items(), reverse=True))
    W = sum(r)
    E = sum(r[i] * r[j] for i in range(len(r)) for j in range(i + 1, len(r)))
    print("W", W, "|E|", E, "b1", len(ext))
    orden = tuple(sorted(r))
    for var in (1, 2):
        d = T.datos(orden, list(ext), var)
        if d is None:
            print("variante", var, "no aplica")
            continue
        K, kD, big, cola = d
        from virtual_dprima import hypotheses
        print("variante", var, "K", K, "k", kD, "J", max(big) - 2, "hipotesis (1),(2):", hypotheses(K, kD, big))
        filas, hip = T.filas_tablero(orden, ext, var)
        print("   D' en el tablero:", "termina" if filas is not None else hip)
        if filas is not None:
            print("   filas:", B.filas_ok(orden, filas, B.b_de(list(ext))))
            print("   ideal:", B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 2)))
    # cortes
    rayos_rectas = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rayos_rectas)
    for s in range(t - 1, 0, -1):
        A, Bs = rayos_rectas[:s], rayos_rectas[s:]
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in exts]
        gA = [len(L) - 1 for L in A]
        ca = MG.condicion_a(gA, [la for la in lam if la >= 2])
        b2 = {}
        for L, la in zip(exts, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ordenB = tuple([len(ptsA)] + [len(L) - 1 for L in Bs])
        ht = M.ht_bases(ordenB, M.S_de_b(b2), tiempo=5) is not None
        # parte A por el tablero interior
        extA = sorted((la for la in lam if la >= 2), reverse=True)
        dA = None
        if len(gA) >= 2 and extA and extA[0] >= 3:
            oA = tuple(sorted(gA))
            for var in (1, 2):
                d = T.datos(oA, extA, var)
                if d is not None and T.hipotesis(d[0], d[1], d[2]):
                    dA = var
        print("corte s=%d A=%s B=%s | (a): %s, tablero en A: %s | HT en B: %s | mayor ancho en B: %d"
              % (s, gA, [len(L) - 1 for L in Bs], ca, dA, ht, max(b2)))


if __name__ == "__main__":
    main()
