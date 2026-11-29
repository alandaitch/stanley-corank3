"""Control del lema S con una parte A que no viene de filas.

Para cada par (N, p) del catalogo y cada corte A | B (A = los s rayos menores, s >= 2):
  parte A: marcas de un embaldosado de E(rayos de A) para la geometria restringida (teorema R);
  parte B: filas de ranuras escalonadas en E(|A|, rayos de B) con la demanda restante.
Une las marcas, calcula la distancia a marcas y arma el ideal del lema 0. Lo verifica contra h.
"""
import itertools
import sys
import time

import base as B
import baldosas as T
import mixto as M

K = B.K


def ideal_de_marcas(orden, U, a):
    W = sum(orden)
    f = T.distancias(orden, U)
    pts = set()
    for (x, y), d in f.items():
        hx = W - 2 - (x + y) - d
        assert hx >= 0
        for z in range(a):
            pts.add((x, y, z))
        for z in range(hx):
            pts.add((x, y, a + z))
    return pts


def marcas_de_filas(filas):
    return {(e - 1, y) for y, ends in enumerate(filas) for e in ends}


def probar(m, R, p, cuenta):
    rayos_rectas = sorted((L for L in R if p in L), key=len)
    ext = [L for L in R if p not in L]
    t = len(rayos_rectas)
    for s in range(2, t):
        A, Bs = rayos_rectas[:s], rayos_rectas[s:]
        gA = tuple(len(L) - 1 for L in A)
        gB = tuple(len(L) - 1 for L in Bs)
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in ext]
        extA = [la for la in lam if la >= 2]
        if not extA or max(extA) < 3:
            continue  # parte A trivial: poco informativa
        bal = None
        for oA in K.ordenes(gA):
            bal = T.buscar_grillas(oA, extA)
            if bal is not None:
                break
        if bal is None:
            continue
        b2 = {}
        for L, la in zip(ext, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ordenB = (sum(gA),) + gB
        filasB = M.ht_filas(ordenB, M.S_de_b(b2))
        if filasB is None:
            continue
        orden = oA + gB
        W = sum(orden)
        corte = W - sum(gA)
        U = marcas_de_filas(filasB) | {(x + corte, y) for (x, y) in T.marcas_de(bal)}
        cuenta["casos"] += 1
        ok = True
        for a in (1, 3):
            pesos = [1] * m
            pesos[p] = a
            hv = K.hvec(m, R, pesos)
            I = ideal_de_marcas(orden, U, a)
            if not (K.V.es_cerrado(I) and K.V.es_puro(I)[0] and K.V.hilbert(I) == hv):
                ok = False
        cuenta["ok" if ok else "mal"] += 1
        if not ok:
            print("MAL", m, p, orden, s, flush=True)
        return


def main():
    mmax = int(sys.argv[1])
    cuenta = {"casos": 0, "ok": 0, "mal": 0}
    vistos = set()
    t0 = time.time()
    for mm in range(7, mmax + 1):
        for big in K.catalogo(mm):
            R = K.rectas_completas(mm, big)
            for p in range(mm):
                pf = B.perfil_completo(mm, R, p)
                if pf in vistos:
                    continue
                vistos.add(pf)
                probar(mm, R, p, cuenta)
    print("catalogo hasta", mmax, cuenta, "seg", round(time.time() - t0, 1))


if __name__ == "__main__":
    main()
