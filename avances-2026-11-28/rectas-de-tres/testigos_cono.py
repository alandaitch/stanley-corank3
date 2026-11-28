"""Testigos de que no hay tipo comun en el cono (Fano, regla Pa).

Geometria etiquetada: rectas 012, 035, 046, 134, 156, 236, 245. Orden de borrado 0,1,2,3,4.
Busca pocos vectores de pesos del cono a1 >= ... >= a6 sin tipo comun.
"""
import itertools
import json
import os

from bloques import pisos_de_orden
from exp_tipos import anida, tipos
from nucleo import AQUI

R = [(0, 1, 2), (0, 3, 5), (0, 4, 6), (1, 3, 4), (1, 5, 6), (2, 3, 6), (2, 4, 5)]
pisos = pisos_de_orden(7, R, list(range(7)))
todos = list(tipos(pisos))
cand = []
for v in itertools.combinations_with_replacement(range(1, 8), 6):
    cand.append([1] + sorted(v, reverse=True))
validos = {tuple(a): frozenset(i for i, t in enumerate(todos) if anida(a, pisos, t)) for a in cand}
print("vectores", len(cand), "tipos", len(todos), "minimo de tipos validos", min(len(s) for s in validos.values()))
mejor = None
vs = sorted(validos, key=lambda a: sum(a))
for a in vs:
    for b in vs:
        if sum(b) > sum(a):
            break
        if not (validos[a] & validos[b]):
            mejor = (a, b)
            break
    if mejor:
        break
print("par sin tipo comun:", mejor)
if mejor:
    for a in mejor:
        t = todos[min(validos[a])]
        print("  pesos", a, "tipos validos", len(validos[a]), "ejemplo",
              [[pisos[s][1][i] for i in perm] for s, perm in enumerate(t)])
json.dump({"rectas": R, "par_sin_tipo_comun": mejor}, open(os.path.join(AQUI, "registros", "testigos_cono.json"), "w"))
