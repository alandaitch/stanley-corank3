"""Experimento 7: instancia de PALOMAR_CONJETURA_C (m dado) con recta final de anclas.
Prueba los ordenes de los puntos fuera de esa recta: pila real y PVE (milp.buscar_pve).
Uso: python3 exp_palomar.py m tiempo [orden,separado,por,comas]
"""
import json
import sys
import time

from geom import Geo, hvec_recursivo, hvec_subsets
from milp import buscar_pve
from palomar import palomar
from pilas import Buscador, verificar_ideal

mm, tiempo = int(sys.argv[1]), int(sys.argv[2])
m, big, a, orden = palomar(mm)
g = Geo(m, big, a)
h = hvec_subsets(g)
assert h == hvec_recursivo(g)
ords = [[0] + list(range(1, mm + 1)), orden]
if len(sys.argv) > 3:
    ords = [[int(x) for x in sys.argv[3].split(",")]]
for o in ords:
    t = time.time()
    real = Buscador(g, rc="fijo", orden=o).resolver() is not None
    r, S = buscar_pve(h, [a[j] for j in o], tiempo=tiempo)
    v = verificar_ideal(S, h) if S else None
    print(json.dumps(dict(m=mm, n=g.n, pesos=a, rectas=big, orden=o, espesores=[a[j] for j in o],
                          real=real, pve=r, verificacion=v, segundos=round(time.time() - t, 1))),
          flush=True)
