"""Control numerico de las fallas por dominancia del catalogo de 9 puntos.

Muestrea eps del cono de rangos, con pesos que cumplen (CI).
Decide con busqueda numerica completa si hay pila con el primer centro de la variante.
Uso: python3 caso9.py indice muestras semilla
"""
import json
import os
import random
import sys

from dominio import AQUI, orden_r1_rangos, pisos_de_orden, tabla_rectas
from tipo_comun import eps_con_rangos
from vivos import pila_num

i, n, sem = map(int, sys.argv[1:4])
rng = random.Random(sem)
x = json.load(open(os.path.join(AQUI, "registros", "cat_azar_9_1.json")))["fallas"][i]
R = [tuple(L) for L in x["rectas"]]
rango = x["rango"]
m = len(rango)
otros = tabla_rectas(m, R)
pr = sorted(range(m), key=lambda z: rango[z])
p1 = {"tercero": (otros[pr[0]][pr[1]] or [None])[0], "A": pr[0], "B": pr[1]}[x["variante"]]
out = {"caso": x, "primer_centro": p1, "muestras": []}
for t in range(n):
    e = None
    while e is None:
        e = eps_con_rangos([m - 1 - r for r in rango], rng)
    e = [v - min(e) for v in e]
    D = max(e)
    a = [(m - 2) * D + 1 + v for v in e]
    P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
    ok = pila_num(a, P) is not None
    out["muestras"].append({"pesos": a, "pila": ok})
    print(x["variante"], a, "pila" if ok else "SIN PILA", flush=True)
json.dump(out, open(os.path.join(AQUI, "registros", "caso9_%d.json" % i), "w"), indent=1)
