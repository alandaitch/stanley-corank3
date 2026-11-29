"""Teorema M exhaustivo en un par: todos los cortes A | B y todos los ordenes distintos de B.

Uso: python3 union_m_exhaustivo.py ARCHIVO_JSON INDICE SEGUNDOS [sinA]
Condicion de A: trivial, D', haz o 10.1'. Condicion de B: criterio HT por programa entero.
Con "sinA" mira solo los cortes donde A no tiene teorema y decide HT de B igual.
"""
import itertools
import json
import sys
import time
from collections import Counter

import exp_mixto_general as MG
import mixto as M
import union_rayos as U


def main():
    d = sorted(json.load(open(sys.argv[1])), key=lambda d: d["m"])[int(sys.argv[2])]
    tope = int(sys.argv[3])
    sin_a = len(sys.argv) > 4 and sys.argv[4] == "sinA"
    m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    t = len(rr)
    t0 = time.time()
    cuenta = Counter()
    completo = True
    cortes = 0
    for k in range(1, t - 1):
        for idx in itertools.combinations(range(t), k):
            if time.time() - t0 > tope:
                completo = False
                break
            cortes += 1
            A = [rr[i] for i in idx]
            Bs = [rr[i] for i in range(t) if i not in idx]
            ptsA = set(x for L in A for x in L if x != p)
            lam = [len(ptsA.intersection(L)) for L in exts]
            ca = MG.condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
            if ca is None:
                cuenta["A sin teorema"] += 1
                if not sin_a:
                    continue
            elif sin_a:
                continue
            b2 = {}
            for L, la in zip(exts, lam):
                for w in range(max(la, 1), len(L)):
                    b2[w] = b2.get(w, 0) + 1
            S = M.S_de_b(b2)
            gB = [len(L) - 1 for L in Bs]
            for o in sorted(set(itertools.permutations(gB))):
                ordenB = tuple([len(ptsA)] + list(o))
                if not U.ht_relajado(ordenB, S):
                    cuenta["relajado infactible"] += 1
                    continue
                t1 = time.time()
                bases = M.ht_bases(ordenB, S, tiempo=5)
                if bases is not None and M.ht_etiquetas(ordenB, bases, S) is not None:
                    cuenta["M vale"] += 1
                    print("  M vale: A", tuple(len(L) - 1 for L in A), ca, "| B", ordenB, flush=True)
                elif time.time() - t1 > 4.5:
                    cuenta["sin decidir"] += 1
                else:
                    cuenta["entero infactible"] += 1
    print("%d puntos | cortes con A de 1 a %d rayos: %d | completo: %s | pares (corte, orden): %s | seg %.0f" % (
        m, t - 2, cortes, completo, dict(cuenta), time.time() - t0))


if __name__ == "__main__":
    main()
