"""Transiciones de la pila de lider con sigma decreciente (R1 puro).

Para cada transicion registra (pares y singles del piso inferior, pares y singles del superior) y si anida.
Uso: python3 exp_r1_transiciones.py geometria pruebas semilla modo
"""
import json
import os
import random
import sys

from base import AQUI, ag23, fano, pesos, sts13, sts15
from lider import Lider
from nucleo import sts19

nombre, pruebas, semilla, modo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23, "sts13": sts13, "sts15": sts15, "sts19": sts19}[nombre]()
tabla = {}
for _ in range(pruebas):
    a = pesos(m, rng, modo)
    sigma = sorted(range(m), key=lambda x: (-a[x], x))
    L = Lider(m, R, a)
    g = L.g

    def forma(c, cola):
        Q = sum(1 << x for x in cola)
        par = sum(1 for msk in g.through[c] if bin(msk & Q).count("1") == 2)
        return par, len(cola) - 2 * par

    for s in range(m - 3):
        cola = sigma[s + 1:]
        if g.collinear(sum(1 << x for x in cola[1:])):
            break
        inf = L.piso(sigma[s], cola)
        sup = L.piso(sigma[s + 1], cola[1:])
        ok = L.anidado(sup, inf, a[sigma[s + 1]])
        key = "%s -> %s" % (forma(sigma[s], cola), forma(sigma[s + 1], cola[1:]))
        d = tabla.setdefault(key, [0, 0])
        d[0] += 1
        d[1] += ok
print("(pares, singles) inferior -> superior: [transiciones, anidadas]")
for k in sorted(tabla, key=lambda k: eval(k.split(" -> ")[0])):
    d = tabla[k]
    print(k, d, round(d[1] / d[0], 3))
json.dump(tabla, open(os.path.join(AQUI, "registros", "r1_transiciones_%s_%s_%d.json" % (nombre, modo, semilla)), "w"), indent=1)
