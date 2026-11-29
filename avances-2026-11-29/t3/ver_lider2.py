"""Muestra una sigma buena y sus pisos, en rangos de peso (0 = mas pesado)."""
import random
import sys
import time

from base import ag23, fano, pesos, sts13, sts15
from lider import Lider

nombre, semilla, modo = sys.argv[1], int(sys.argv[2]), sys.argv[3]
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23, "sts13": sts13, "sts15": sts15}[nombre]()
a = pesos(m, rng, modo)
orden = sorted(range(m), key=lambda x: (-a[x], x))
rango = {x: i for i, x in enumerate(orden)}
L = Lider(m, R, a)
t0 = time.time()
s = L.buscar()
print("seg", round(time.time() - t0, 2), "nodos", L.nodos)
print("sigma:", " ".join("r%d" % rango[x] for x in s))
g = L.g
for k in range(m - 2):
    c = s[k]
    cola = list(s[k + 1:])
    Q = sum(1 << x for x in cola)
    if g.collinear(Q | 1 << c):
        break
    visto = 0
    bl = []
    for x in cola:
        if visto >> x & 1:
            continue
        b = g.line_of[c][x] & Q
        visto |= b
        bl.append([y for y in cola if b >> y & 1])
    print("centro r%-2d" % rango[c], " ".join("[" + ",".join("r%d" % rango[y] for y in b) + "]" for b in bl))
