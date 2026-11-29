"""Segundo programa sobre las fallas: buscar_ordenes de la revisión anterior.

Casos: AB con primer centro 0 y 1; b10 con los pesos (90, 88, 81, 85, 84, 89, 87, 83, 91, 86) y primer centro 0.
"""
import time
from contraejemplos import CASOS, segundo
from muestras import CASOS as M
from geo2 import Geo, orden_r1

m, t, a = CASOS["AB"]
g = Geo(m, t)
for p1 in (0, 1):
    o = orden_r1(g, a, p1)
    t0 = time.time()
    print("AB primer centro", p1, "orden", o, "pila:", segundo(g, a, o), "%.1fs" % (time.time() - t0), flush=True)
m, t, _, _ = M["b10"]
g = Geo(m, t)
a = [90, 88, 81, 85, 84, 89, 87, 83, 91, 86]
print("b10 (CI):", min(a) > (m - 2) * (max(a) - min(a)))
for p1 in range(m):
    o = orden_r1(g, a, p1)
    t0 = time.time()
    print("b10 primer centro", p1, "orden", o, "pila:", segundo(g, a, o), "%.1fs" % (time.time() - t0), flush=True)
