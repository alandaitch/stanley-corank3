"""Control de la identidad (N) del Lema 1 de PROPUESTA.md en pilas reales.

Comprueba (N) para todo mu >= 1, incluidos mu = 1 y mu = 2.
Comprueba tambien la estructura de flechas del Lema G con pesos genericos.
Uso: python3 control_N.py pruebas semilla
"""
import random
import sys

from nucleo import Geo, buscar_r1, catalogo, pesos


def lado_izquierdo(a, pila, mu):
    k = len(pila)
    n = sum(a)
    c = 0
    tot = 0
    for j, comp in pila:
        c += a[j]
        for w in comp:
            tot += (a[j] + w == mu) - (w == mu)
        tot -= (len(comp) - 1) * (a[j] == mu)
    tot += (n - c == mu)
    return tot


def lado_derecho(g, mu):
    lam = sum(1 for msk in g.lmask if g.w(msk) == mu)
    pi = sum(len(g.through[p]) - 1 for p in range(g.m) if g.a[p] == mu)
    return lam - pi


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    base = []
    for m in (5, 6, 7, 8):
        base += [(m, [tuple(L) for L in big]) for big in catalogo(m)]
    hechas = 0
    for i in range(pruebas):
        m, R = rng.choice(base)
        a = pesos(m, rng, rng.choice(["u5", "geo", "pocos", "uno", "u12"]))
        e, pila = buscar_r1(m, R, a, limite=200000)
        if e != "si":
            continue
        g = Geo(m, R, a)
        for mu in range(1, sum(a) + 1):
            assert lado_izquierdo(a, pila, mu) == lado_derecho(g, mu), (m, R, a, pila, mu)
        hechas += 1
    print("pilas reales con (N) para todo mu >= 1:", hechas)


if __name__ == "__main__":
    main()
