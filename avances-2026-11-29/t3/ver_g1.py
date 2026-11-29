"""Muestra sigmas halladas por el buscador rapido (regla G1 con retroceso), en rangos."""
import random
import sys

from base import ag23, fano, pesos, sts13, sts15
from lider import Lider
from lider_rapido import buscar

nombre, semilla, casos = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23, "sts13": sts13, "sts15": sts15}[nombre]()
for _ in range(casos):
    a = pesos(m, rng, "casi")
    orden = sorted(range(m), key=lambda x: (-a[x], x))
    rango = {x: i for i, x in enumerate(orden)}
    L = Lider(m, R, a)
    s = buscar(L, limite=10**6)
    print(" ".join("%2d" % rango[x] for x in s))
