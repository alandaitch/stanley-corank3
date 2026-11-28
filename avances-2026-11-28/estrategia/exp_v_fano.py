"""Experimento 15: Conjetura V (version virtual de R) en la falla minima de R hallada en Fano.
Pesos 16,14,11,9,10,6,5 (masa 71). Prueba la PVE para la recta final de indice dado.
Uso: python3 exp_v_fano.py indice_de_recta tiempo
"""
import json
import random
import sys
import time

from exp_ordenes import ordenes
from geom import Geo, hvec_recursivo, hvec_subsets
from milp import buscar_pve
from pilas import Buscador, verificar_ideal

F = [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5), (2, 3, 6), (4, 5, 6)]
a = [16, 14, 11, 9, 10, 6, 5]
g = Geo(7, F, a)
h = hvec_subsets(g)
assert h == hvec_recursivo(g)
i, tiempo = int(sys.argv[1]), int(sys.argv[2])
L = set(F[i])
o = sorted([p for p in range(7) if p not in L], key=lambda p: -a[p])
t = time.time()
real = Buscador(g, rc="fijo", orden=o).resolver() is not None
r, S = buscar_pve(h, [a[j] for j in o], tiempo=tiempo)
v = verificar_ideal(S, h) if S else None
print(json.dumps(dict(recta=sorted(L), orden=o, espesores=[a[j] for j in o], real=real, pve=r,
                      verificacion=v, segundos=round(time.time() - t, 1))))
