"""Muestra pilas V2 (centro siguiente en el primer bloque), en rangos de peso."""
import random
import sys

from base import ag23, fano, pesos, sts13
from exp_variantes import Variante
from pisos import Pisos

nombre, semilla, casos, modo = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23, "sts13": sts13}[nombre]()
for _ in range(casos):
    a = pesos(m, rng, modo)
    orden = sorted(range(m), key=lambda x: (-a[x], x))
    rango = {x: i for i, x in enumerate(orden)}
    P = Pisos(m, R, a)
    V = Variante(P, "V2")
    Q = (1 << m) - 1
    p = rng.randrange(m)
    Qn = Q & ~(1 << p)
    ords = [o for o in P.ordenes_anidados(Q, p, None) if V.vivo(Qn, o)]
    o = rng.choice(ords)
    print("primer centro r%d; ordenes V2-vivos del primer piso: %d" % (rango[p], len(ords)))
    while True:
        print("   ", " ".join("[" + ",".join("r%d" % rango[x] for x in sorted(P.puntos(b), key=lambda x: rango[x])) + "]" for b in o))
        c = P.cortes([P.masa(b) for b in o])
        sig = None
        for q in P.puntos(o[0]):
            Q2 = Qn & ~(1 << q)
            fin = P.g.collinear(Q2)
            cands = [o2 for o2 in P.ordenes_anidados(Qn, q, c) if fin or V.vivo(Q2, o2)]
            if cands:
                sig = (q, Q2, rng.choice(cands), fin)
                break
        q, Qn, o, fin = sig
        print("  centro r%d" % rango[q])
        if fin:
            print("   ", " ".join("[" + ",".join("r%d" % rango[x] for x in P.puntos(b)) + "]" for b in o))
            break
