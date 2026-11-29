"""Teorema M con todos los cortes A | B, en un caso fuera de la union.

Uso: python3 caso_union_cortes.py ARCHIVO_JSON [INDICE [SEGUNDOS_TOTALES]]
A recorre todos los subconjuntos de rayos. Condicion de A: trivial, D', haz o 10.1'.
Condicion de B: criterio HT (programa entero), con los rayos de B en orden creciente y en orden decreciente.
"""
import itertools
import json
import sys
import time

import base as B
import exp_mixto_general as MG
import mixto as M
import union_rayos as U


def main():
    casos = json.load(open(sys.argv[1]))
    casos.sort(key=lambda d: d["m"])
    d = casos[int(sys.argv[2]) if len(sys.argv) > 2 else 0]
    tope = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rr)
    t0 = time.time()
    cuenta = {"A sin teorema": 0, "HT relajado infactible": 0, "HT entero infactible": 0, "HT entero sin decidir": 0, "M vale": 0}
    vistos = 0
    completo = True
    for k in range(0, t):
        for idx in itertools.combinations(range(t), k):
            if time.time() - t0 > tope:
                completo = False
                break
            vistos += 1
            A = [rr[i] for i in idx]
            Bs = [rr[i] for i in range(t) if i not in idx]
            ptsA = set(x for L in A for x in L if x != p)
            lam = [len(ptsA.intersection(L)) for L in exts]
            ca = "vacio" if k == 0 else MG.condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
            if ca is None:
                cuenta["A sin teorema"] += 1
                continue
            b2 = {}
            for L, la in zip(exts, lam):
                for w in range(max(la, 1), len(L)):
                    b2[w] = b2.get(w, 0) + 1
            S = M.S_de_b(b2)
            gB = sorted(len(L) - 1 for L in Bs)
            estado = "HT relajado infactible"
            for orden_B in (gB, gB[::-1]):
                ordenB = tuple(([len(ptsA)] if k else []) + list(orden_B))
                if len(ordenB) < 2 or not U.ht_relajado(ordenB, S):
                    continue
                t1 = time.time()
                bases = M.ht_bases(ordenB, S, tiempo=5)
                if bases is not None and M.ht_etiquetas(ordenB, bases, S) is not None:
                    estado = "M vale"
                    print("  M vale: A", tuple(len(L) - 1 for L in A), ca, "| B", ordenB, flush=True)
                    break
                estado = "HT entero sin decidir" if time.time() - t1 > 4.5 else "HT entero infactible"
            cuenta[estado] += 1
    print("%d puntos | cortes vistos %d de %d | completo: %s | %s | seg %.0f" % (m, vistos, 2 ** t - 1, completo, cuenta, time.time() - t0))


if __name__ == "__main__":
    main()
