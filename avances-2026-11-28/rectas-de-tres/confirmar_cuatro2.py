"""Segunda confirmacion de la falla de R1 con rectas de 4 puntos.

Usa heavyfirst.py de la carpeta base con limite alto, un primer centro por vez.
"""
import json
import os
import sys

from nucleo import AQUI, Geo

sys.path.insert(0, os.path.join(AQUI, "..", ".."))
from heavyfirst import feasible_seq, heavy_sequence  # noqa: E402

m = 10
R = [(1, 2, 8, 9), (3, 6, 7, 9), (4, 5, 7, 8)]
a = [18, 15, 11, 12, 16, 17, 14, 13, 10, 19]
todas = [tuple(sorted(L)) for L in Geo(m, R, a).lines]
res = {}
for p in range(m):
    r = feasible_seq(m, todas, a, heavy_sequence(m, a, p), limit=2 * 10**8)
    res[p] = "limite" if r is None else ("si" if r else "no")
    print("primer centro", p, res[p], flush=True)
    json.dump({"m": m, "rectas": R, "pesos": a, "por_primer_centro": res},
              open(os.path.join(AQUI, "registros", "falla_cuatro_programa2.json"), "w"), indent=1)
