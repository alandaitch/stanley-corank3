"""Mecanismo de los contraejemplos de 9 puntos: la falla vive en el plano de Fano sobre 2..8.

Restringe los pesos a 2..8 y toma como primer centro el punto de peso máximo de Fano.
Compara con el buscador exacto propio y con el segundo programa.
"""
from contraejemplos import CASOS, FANO, segundo
from geo2 import Geo, orden_r1, pisos, buscar_pila

for caso in ("t3a", "AB"):
    a9 = CASOS[caso][2]
    # Fano sobre 0..6: el punto i es el punto i+2 de la geometría de 9 puntos
    t = [tuple(x - 2 for x in tr) for tr in FANO]
    a = a9[2:]
    g = Geo(7, t)
    p1 = max(range(7), key=lambda x: (a[x], -x))
    o = orden_r1(g, a, p1)
    pila, conteo = buscar_pila(a, pisos(g, o), o)
    print(caso, "Fano pesos", a, "primer centro", p1 + 2, "orden", [x + 2 for x in o],
          "pila:", pila is not None, "vivos", conteo, "segundo:", segundo(g, a, o))
