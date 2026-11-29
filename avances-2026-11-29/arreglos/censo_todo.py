"""Censo exacto en PG de todas las geometrias con rectas de a lo sumo 3 puntos de un catalogo.
Uso: python3 censo_todo.py m segundos_por_geometria
"""
import random
import sys
from arreglo import geom
from censo_pg import censo

import time
m = int(sys.argv[1])
seg = float(sys.argv[2])
total = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9   # tope total de segundos
T0 = time.time()
sin_ver = []
rng = random.Random(5)
cat = geom.catalogo(m)
cu = {"si": [], "no": [], "indeciso": [], "corte": []}
for gi, big in enumerate(cat):
    if any(len(L) > 3 for L in big):
        continue
    if time.time() - T0 > total:
        sin_ver.append(gi)
        continue
    if not big:
        cu["si"].append(gi)   # uniforme: Teorema U
        print(m, gi, "REALIZABLE en PG (uniforme, Teorema U)", flush=True)
        continue
    h, est, forz, completo, dt = censo(m, big, seg, rng)
    if h is not None:
        cu["si"].append(gi)
        print(m, gi, "REALIZABLE en PG", len(big), "ternas", h[0], est, "seg %.1f" % dt, flush=True)
    elif completo and not forz:
        cu["no"].append(gi)
        print(m, gi, "NO realizable en PG", len(big), "ternas", big, est, "seg %.1f" % dt, flush=True)
    elif completo:
        cu["indeciso"].append(gi)
        print(m, gi, "INDECISO", len(big), "ternas", big, est, forz[:2], "seg %.1f" % dt, flush=True)
    else:
        cu["corte"].append(gi)
        print(m, gi, "CORTE por tiempo", len(big), "ternas", big, est, "seg %.1f" % dt, flush=True)
tot = sum(len(v) for v in cu.values())
print("RESUMEN m", m, "con rectas <= 3:", tot, "| realizables en PG:", len(cu["si"]), "| no realizables:", len(cu["no"]), cu["no"],
      "| indecisas:", cu["indeciso"], "| corte:", cu["corte"], "| sin ver por tope total:", len(sin_ver), flush=True)
