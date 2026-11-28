"""Experimento 6: la obstruccion de local/RESTO_FANO.md frente a la pila virtual.
Fano, recta L = {0,1,2} con pesos U,2U,4U; exteriores 3..6 con pesos dados.
Para cada orden de los exteriores: pila real con L final, y PVE (milp.buscar_pve).
Uso: python3 exp_fano_resto.py U w3 w4 w5 w6 [solo_desc]
"""
import itertools
import os
import json
import sys
import time

from geom import Geo, hvec_recursivo, hvec_subsets
from milp import buscar_pve
from pilas import Buscador, verificar_ideal

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
U = int(sys.argv[1])
ext = [int(x) for x in sys.argv[2:6]]
solo = len(sys.argv) > 6
a = [U, 2 * U, 4 * U] + ext
g = Geo(7, FANO, a)
h = hvec_subsets(g)
assert h == hvec_recursivo(g)
out = dict(pesos=a, n=g.n, ordenes=[])
ords = list(itertools.permutations([3, 4, 5, 6]))
if solo:
    ords = [tuple(sorted([3, 4, 5, 6], key=lambda i: -a[i]))]
for o in ords:
    t = time.time()
    real = Buscador(g, rc="fijo", orden=list(o)).resolver() is not None
    r, S = buscar_pve(h, [a[j] for j in o], tiempo=int(os.environ.get("TIEMPO", "900")))
    v = verificar_ideal(S, h) if S else None
    out["ordenes"].append(dict(orden=list(o), pesos=[a[j] for j in o], real=real, pve=r,
                               verificacion=v, segundos=round(time.time() - t, 1)))
    print(json.dumps(out["ordenes"][-1]), flush=True)
out["libre_real"] = Buscador(g).resolver()
print(json.dumps(out, ensure_ascii=False))
