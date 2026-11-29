"""Teorema U en AG(2,3) por orbitas.

AGL(2,3) actua de forma simplemente transitiva sobre las ternas ordenadas no colineales.
Entonces cada orbita de ordenes de rangos tiene un representante con:
rango 0 en A, rango 1 en B, y C como el punto de menor rango fuera de la recta AB.
Hay 9!/432 = 840 representantes. La pila uniforme y la pila D dependen solo de la orbita.
Uso: python3 unif_ag23_orbitas.py [cadena]
"""
import itertools
import json
import os
import sys

from dominio import AQUI, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
from uniforme import pila_uniforme
from vivos import geometrias

cadena = len(sys.argv) > 1 and sys.argv[1] == "cadena"
m, R = geometrias("ag23")
otros = tabla_rectas(m, R)
A, B = 0, 1
T = otros[A][B][0]
fuera = [x for x in range(m) if x not in (A, B, T)]
C = fuera[0]
reps = []
for perm in itertools.permutations(range(2, m)):
    asign = dict(zip([T] + fuera, perm))
    if min(asign[x] for x in fuera) != asign[C]:
        continue
    rango = [0] * m
    rango[A], rango[B] = 0, 1
    for x, r in asign.items():
        rango[x] = r
    reps.append(rango)
assert len(reps) == 840
res = {"representantes": len(reps), "cadena": cadena, "con_certificado": 0, "sin_certificado": [], "por_rango_p1": [0] * m}
for rango in reps:
    pr = sorted(range(m), key=lambda x: rango[x])
    hallado = None
    for p1 in [T] + [p for p in pr[::-1] if p != T]:
        if pila_uniforme(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, cadena) is not None:
            hallado = p1
            break
    if hallado is None:
        res["sin_certificado"].append(rango)
    else:
        res["con_certificado"] += 1
        res["por_rango_p1"][rango[hallado]] += 1
nombre = os.path.join(AQUI, "registros", "unif_ag23_orbitas%s.json" % ("_cadena" if cadena else ""))
json.dump(res, open(nombre, "w"), indent=1)
print({k: (len(v) if k == "sin_certificado" else v) for k, v in res.items()})
