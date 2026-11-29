"""Reintenta un caso 'limite' de exp_lider_libre con mas nodos y mas reinicios.

Tambien busca una pila libre (buscador de casi-iguales con reinicios al azar).
Uso: python3 caso_limite_libre.py registro indice [limite] [reinicios]
"""
import json
import random
import sys
import time

from base import Busca, verificar_pila
from exp_lider_grande import pila_de_sigma
from lider import Lider
from lider_rapido import Limite, buscar

d = json.load(open(sys.argv[1]))
e = d["malos"][int(sys.argv[2])]
limite = int(sys.argv[3]) if len(sys.argv) > 3 else 300000
reinicios = int(sys.argv[4]) if len(sys.argv) > 4 else 200
m, R, a = e["m"], [tuple(l) for l in e["rectas"]], e["a"]
L = Lider(m, R, a)
t0 = time.time()
rng = random.Random(1)
hallada = None
for k in range(reinicios):
    try:
        s = buscar(L, None, limite, random.Random(rng.random()))
    except Limite:
        continue
    if s is not None:
        hallada = s
        break
if hallada:
    r = verificar_pila(m, R, a, pila_de_sigma(L, hallada), modo="A")
    print("pila de lider hallada en el reinicio", k, "verificacion", r, "sigma", hallada, "seg", round(time.time() - t0, 1))
else:
    print("pila de lider: sin hallar en", reinicios, "reinicios", "seg", round(time.time() - t0, 1))
t0 = time.time()
for k in range(30):
    B = Busca(m, R, a, modo="A", limite=200000, rng=random.Random(rng.random()))
    est, pila = B.buscar()
    if est == "si":
        print("pila libre hallada en el reinicio", k, verificar_pila(m, R, a, pila, modo="A"), "seg", round(time.time() - t0, 1))
        break
else:
    print("pila libre: sin hallar")
