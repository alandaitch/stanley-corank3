"""Decide los casos 'limite' de exp_lider_grande: busqueda completa de pila de lider con primer centro dado.

Tambien busca una pila libre con ese primer centro (buscador de casi-iguales).
Uso: python3 caso_limite.py registro indice
"""
import json
import sys
import time

from base import Busca
from lider import Lider
from lider_rapido import Limite, buscar

d = json.load(open(sys.argv[1]))
e = d["malos"][int(sys.argv[2])]
m, R, a, p = e["m"], [tuple(l) for l in e["rectas"]], e["a"], e["p"]
t0 = time.time()
B = Busca(m, R, a, modo="A", limite=3000000)
est, pila = B.buscar(primero=p)
print("pila libre con primer centro", p, ":", est, "seg", round(time.time() - t0, 1), flush=True)
L = Lider(m, R, a)
t0 = time.time()
try:
    s = buscar(L, primero=p, limite=int(sys.argv[3]) if len(sys.argv) > 3 else 3000000)
    print("pila de lider:", "si" if s else "no (busqueda con colas iniciales livianas)", s, "seg", round(time.time() - t0, 1))
except Limite:
    print("pila de lider: limite", "seg", round(time.time() - t0, 1))
