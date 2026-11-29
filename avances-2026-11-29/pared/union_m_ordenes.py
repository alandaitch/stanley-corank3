"""Teorema M con ordenes de B al azar, para los pares que el teorema M completo no cubre.

Uso: python3 union_m_ordenes.py SEGUNDOS_POR_CASO SEMILLA REGISTRO_DE_M_COMPLETO ARCHIVO_JSON [ARCHIVO_JSON ...]
Lee del registro los perfiles con "M completo: NO". A recorre los subconjuntos de hasta dos rayos.
B recorre ordenes al azar. Condicion de A: trivial, D', haz o 10.1'. Condicion de B: criterio HT entero.
"""
import itertools
import json
import sys
import time
from collections import Counter
from random import Random

import base as B
import colgantes as H
import exp_mixto_general as MG
import mixto as M
import union_rayos as U


def buscar(m, R, p, tope, rng):
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rr)
    t0 = time.time()
    cortes = []
    for k in (0, 1, 2):
        for idx in itertools.combinations(range(t), k):
            A = [rr[i] for i in idx]
            Bs = [rr[i] for i in range(t) if i not in idx]
            ptsA = set(x for L in A for x in L if x != p)
            lam = [len(ptsA.intersection(L)) for L in exts]
            ca = "vacio" if k == 0 else MG.condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
            if ca is None:
                continue
            b2 = {}
            for L, la in zip(exts, lam):
                for w in range(max(la, 1), len(L)):
                    b2[w] = b2.get(w, 0) + 1
            cortes.append((tuple(len(L) - 1 for L in A), ca, len(ptsA), [len(L) - 1 for L in Bs], b2, M.S_de_b(b2)))
    vistos = 0
    while time.time() - t0 < tope:
        gA, ca, lA, gB, b2, S = rng.choice(cortes)
        orden_B = gB[:]
        rng.shuffle(orden_B)
        ordenB = tuple(([lA] if lA else []) + orden_B)
        vistos += 1
        if not U.ht_relajado(ordenB, S):
            continue
        bases = M.ht_bases(ordenB, S, tiempo=5)
        if bases is None:
            continue
        torres = M.ht_etiquetas(ordenB, bases, S)
        if torres is None:
            continue
        filas = H.construir(ordenB, torres)
        return (gA, ca, ordenB, B.filas_ok(ordenB, filas, b2)), vistos
    return None, vistos


def main():
    tope, semilla, registro = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = Random(semilla)
    malos = set()
    for linea in open(registro):
        if "M completo: NO" in linea:
            malos.add(linea.split(" | M completo")[0])
    total = cubiertos = 0
    for arch in sys.argv[4:]:
        for d in sorted(json.load(open(arch)), key=lambda d: d["m"]):
            m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
            rayos, ext = B.perfil_completo(m, R, p)
            clave = "%d puntos en PG(2,%d) | rayos %s | exteriores %s" % (
                m, d["q"], dict(sorted(Counter(rayos).items(), reverse=True)), dict(sorted(Counter(ext).items(), reverse=True)))
            if clave not in malos:
                continue
            res, vistos = buscar(m, R, p, tope, rng)
            total += 1
            cubiertos += res is not None
            print("%s | M con orden al azar: %s | ordenes vistos %d" % (
                clave, "NO" if res is None else "A %s por %s, B %s, filas %s" % res, vistos), flush=True)
    print("casos %d | con algun orden %d | sin ninguno %d" % (total, cubiertos, total - cubiertos))


if __name__ == "__main__":
    main()
