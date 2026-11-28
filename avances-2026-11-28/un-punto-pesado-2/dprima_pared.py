"""Primer piso de D' de Q contra la pared pi_p (intento fallido de INTENTOS.md).

Cuenta los ladrillos del primer piso de D' de Q con tamano >= g-1,
contra la cantidad de rayos de tamano g que la pared obliga a cubrir.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "un-punto-pesado"))
import teoA  # noqa: E402
import grandes as G  # noqa: E402


def main():
    for q in (3, 4, 5, 7):
        pts, R = G.pg(q)
        M = len(pts)
        m, RQ = G.restringir(M, R, list(range(1, M)))
        rectas = [frozenset(L) for L in RQ]
        cad = teoA.dprima(m, rectas)
        cadenas = cad[1]
        ladrillos = sorted((1 + len(c) for c in cadenas), reverse=True)
        print("PG(2,%d): rayos de p: %d de tamano %d." % (q, q + 1, q),
              "Ladrillos del piso 1 de D' con tamano >= %d: %d" % (q - 1, sum(1 for b in ladrillos if b >= q - 1)),
              "| ladrillos:", ladrillos[:12])


if __name__ == "__main__":
    main()
