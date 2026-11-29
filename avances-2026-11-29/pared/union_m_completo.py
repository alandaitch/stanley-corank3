"""Teorema M completo en los pares que la evaluacion por tamano deja fuera de la union.

Uso: python3 union_m_completo.py SEGUNDOS_POR_CASO ARCHIVO_JSON [ARCHIVO_JSON ...]
A recorre todos los subconjuntos de rayos, de menor a mayor cantidad. Condicion de A: trivial, D', haz o 10.1'.
B se ordena de mayor a menor y de menor a mayor. Condicion de B: criterio HT por programa entero.
Con el primer corte valido arma las filas de B y controla apoyo y conteos.
"""
import itertools
import json
import sys
import time
from collections import Counter

import base as B
import colgantes as H
import exp_mixto_general as MG
import mixto as M
import union_rayos as U


def m_completo(m, R, p, tope):
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rr)
    t0 = time.time()
    vistos = 0
    for k in range(0, t):
        for idx in itertools.combinations(range(t), k):
            if time.time() - t0 > tope:
                return None, vistos, False
            vistos += 1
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
            S = M.S_de_b(b2)
            gB = sorted(len(L) - 1 for L in Bs)
            for orden_B in (gB[::-1], gB):
                ordenB = tuple(([len(ptsA)] if k else []) + list(orden_B))
                if len(ordenB) < 2 or not U.ht_relajado(ordenB, S):
                    continue
                bases = M.ht_bases(ordenB, S, tiempo=5)
                if bases is None:
                    continue
                torres = M.ht_etiquetas(ordenB, bases, S)
                if torres is None:
                    continue
                filas = H.construir(ordenB, torres)
                ok = B.filas_ok(ordenB, filas, b2)
                return (tuple(len(L) - 1 for L in A), ca, ordenB, ok), vistos, True
    return None, vistos, True


def main():
    tope = int(sys.argv[1])
    total = cubiertos = 0
    t0 = time.time()
    for arch in sys.argv[2:]:
        for d in sorted(json.load(open(arch)), key=lambda d: d["m"]):
            m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
            rayos, ext = B.perfil_completo(m, R, p)
            res, vistos, completo = m_completo(m, R, p, tope)
            total += 1
            cubiertos += res is not None
            print("%d puntos en PG(2,%d) | rayos %s | exteriores %s | M completo: %s | cortes vistos %d, completo %s" % (
                m, d["q"], dict(sorted(Counter(rayos).items(), reverse=True)), dict(sorted(Counter(ext).items(), reverse=True)),
                "NO" if res is None else "A %s por %s, B %s, filas %s" % res, vistos, completo), flush=True)
    print("casos %d | con el teorema M completo %d | sin el %d | seg %.0f" % (total, cubiertos, total - cubiertos, time.time() - t0))


if __name__ == "__main__":
    main()
