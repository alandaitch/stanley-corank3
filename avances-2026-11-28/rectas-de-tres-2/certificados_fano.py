"""Certificados explicitos de T3 para el plano de Fano con todo vector de pesos.

PGL(3,2), de orden 168, actua de forma simplemente transitiva sobre las ternas ordenadas no colineales.
Representantes: rango 0 en A, rango 1 en B, y C como el punto de menor rango fuera de la recta AB. Son 30.
Para cada uno guarda el primer centro, el orden de borrado y los bloques de cada piso en el orden de la pila uniforme.
Cada corte superior lleva su testigo: el prefijo inferior T con a(S) <= a(T) <= a(S) + a_q en todo el cono.
"""
import itertools
import json
import os

from dominio import AQUI, orden_r1_rangos, pisos_de_orden, tabla_rectas
from uniforme import pila_uniforme, testigo
from vivos import geometrias

m, R = geometrias("fano")
otros = tabla_rectas(m, R)
A, B = 0, 1
T = otros[A][B][0]
fuera = [x for x in range(m) if x not in (A, B, T)]
C = fuera[0]
salida = []
for perm in itertools.permutations(range(2, m)):
    asign = dict(zip([T] + fuera, perm))
    if min(asign[x] for x in fuera) != asign[C]:
        continue
    rango = [0] * m
    rango[A], rango[B] = 0, 1
    for x, r in asign.items():
        rango[x] = r
    por = sorted(range(m), key=lambda x: rango[x])
    for p1 in [T] + por[::-1]:
        P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
        ords = pila_uniforme(P, rango)
        if ords is not None:
            break
    pisos = []
    for s, o in enumerate(ords):
        bl = [list(P[s][1][i]) for i in o]
        tes = []
        if s + 1 < len(ords):
            q = P[s + 1][0]
            prefs, acc = [], set()
            for b in bl[:-1]:
                acc |= set(b)
                prefs.append(frozenset(acc))
            S = frozenset()
            for i in ords[s + 1][:-1]:
                S = S | frozenset(P[s + 1][1][i])
                Tw = [sorted(Tp) for Tp in prefs if testigo(S, Tp, q, por)][0]
                tes.append({"S": sorted(S), "T": Tw})
        pisos.append({"centro": P[s][0], "bloques": bl, "testigos_del_piso_siguiente": tes})
    salida.append({"rango": rango, "primer_centro": p1, "pisos": pisos})
json.dump({"rectas": R, "representantes": salida}, open(os.path.join(AQUI, "registros", "fano_certificados.json"), "w"), indent=1)
print(len(salida), "representantes con certificado")
