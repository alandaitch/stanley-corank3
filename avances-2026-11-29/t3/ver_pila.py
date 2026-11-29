"""Muestra una pila completa con rangos de peso (0 = mas pesado)."""
import random
import sys

from base import ag23, fano, sts13
from pisos import Pisos


def una_pila(P, Q, prev, rng=None):
    """Devuelve una pila [(centro, orden)] viva desde (Q, prev), o None."""
    pts = P.puntos(Q)
    if rng:
        rng.shuffle(pts)
    for j in pts:
        Qn = Q & ~(1 << j)
        fin = P.g.collinear(Qn)
        ords = list(P.ordenes_anidados(Q, j, prev))
        if rng:
            rng.shuffle(ords)
        for o in ords:
            if fin:
                return [(j, o)]
            c = P.cortes([P.masa(b) for b in o])
            if P.vivo(Qn, c):
                return [(j, o)] + una_pila(P, Qn, c, rng)
    return None


def main():
    nombre, semilla = sys.argv[1], int(sys.argv[2])
    rng = random.Random(semilla)
    m, R = {"fano": fano, "ag23": ag23, "sts13": sts13}[nombre]()
    eps = rng.sample(range(0, 60), m)
    a = [5000 + e for e in eps]
    orden = sorted(range(m), key=lambda x: -a[x])
    rango = {x: i for i, x in enumerate(orden)}
    P = Pisos(m, R, a)
    pila = una_pila(P, (1 << m) - 1, None, rng)
    print("eps por rango:", [eps[x] for x in orden])
    for j, o in pila:
        print("centro r%d" % rango[j], " ".join("[" + ",".join("r%d" % rango[x] for x in sorted(P.puntos(b), key=lambda x: rango[x])) + "]" for b in o))


if __name__ == "__main__":
    main()
