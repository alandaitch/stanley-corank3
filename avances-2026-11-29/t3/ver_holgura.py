"""Muestra los ordenes vivos y muertos del primer piso del caso de holgura minima de colinas_fc."""
import json
import sys

from pisos import Pisos

d = json.load(open(sys.argv[1]))["mejor"]
m, R, a, p = d["m"], [tuple(l) for l in d["rectas"]], d["a"], d["p"]
P = Pisos(m, R, a)
full = (1 << m) - 1
Qn = full & ~(1 << p)
print("pesos", a, "primer centro", p)
for o in P.ordenes_anidados(full, p, None):
    c = P.cortes([P.masa(b) for b in o])
    v = P.vivo(Qn, c)
    print("VIVO  " if v else "muerto", " ".join("%s=%d" % (P.puntos(b), P.masa(b)) for b in o))
