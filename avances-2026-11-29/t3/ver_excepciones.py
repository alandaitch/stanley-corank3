"""Muestra ordenes del primer piso que admiten y estan muertos (Fano)."""
import random
import sys

from base import MODOS, fano, pesos
from pisos import Pisos

rng = random.Random(int(sys.argv[1]))
n = int(sys.argv[2])
vistos = 0
for i in range(n):
    m, R = fano()
    modo = rng.choice(MODOS)
    a = pesos(m, rng, modo)
    P = Pisos(m, R, a)
    Q = (1 << m) - 1
    for p in range(m):
        Qn = Q & ~(1 << p)
        for orden in P.ordenes_anidados(Q, p, None):
            c = P.cortes([P.masa(b) for b in orden])
            if P.admite(Qn, c) and not P.vivo(Qn, c):
                vistos += 1
                if vistos <= 8:
                    print("a", a, "p", p, "orden", [P.puntos(b) for b in orden], modo)
                    for q in P.puntos(Qn):
                        for o2 in P.ordenes_anidados(Qn, q, c):
                            print("   q", q, [P.puntos(b) for b in o2])
print("excepciones", vistos)
