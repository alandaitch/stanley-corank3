"""Busqueda completa de pila de lider con primer centro dado (todas las colas iniciales).

Uso: python3 caso_completo.py registro indice
Imprime la sigma hallada o 'no existe'. Sin limite de nodos.
"""
import json
import sys
import time

from lider import Lider

d = json.load(open(sys.argv[1]))
e = d["malos"][int(sys.argv[2])]
m, R, a, p = e["m"], [tuple(l) for l in e["rectas"]], e["a"], e["p"]
L = Lider(m, R, a)
t0 = time.time()
s = L.buscar(primero=p)
assert s is None or s[0] == p
print("primer centro", p, "sigma", s if s else "no existe", "nodos", L.nodos, "seg", round(time.time() - t0, 1))
