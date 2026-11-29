"""Criterio HT con todos los ordenes de rayos, sin corte, en los pares que resisten.

Uso: python3 union_ht_ordenes.py ARCHIVO_JSON
Recorre todos los ordenes distintos del multiconjunto de rayos. Decide HT por programa entero.
"""
import itertools
import json
import sys
import time
from collections import Counter

import base as B
import colgantes as H
import mixto as M
import union_rayos as U


def main():
    for d in sorted(json.load(open(sys.argv[1])), key=lambda d: d["m"]):
        m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
        rayos, ext = B.perfil_completo(m, R, p)
        S = H.S_de(list(ext))
        t0 = time.time()
        ordenes = sorted(set(itertools.permutations(rayos)))
        cuenta = Counter()
        for o in ordenes:
            if not U.ht_relajado(o, S):
                cuenta["relajado infactible"] += 1
                continue
            t1 = time.time()
            bases = M.ht_bases(o, S, tiempo=5)
            if bases is not None and M.ht_etiquetas(o, bases, S) is not None:
                cuenta["HT vale"] += 1
            elif time.time() - t1 > 4.5:
                cuenta["sin decidir"] += 1
            else:
                cuenta["entero infactible"] += 1
        print("%d puntos | rayos %s | ordenes distintos %d | %s | seg %.0f" % (
            m, dict(sorted(Counter(rayos).items(), reverse=True)), len(ordenes), dict(cuenta), time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
