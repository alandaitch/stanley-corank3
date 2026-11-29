"""Criterios de `rayos` en las grillas donde este informe solo tiene el teorema D.

Uso: python3 union_grillas.py
Grillas m x n con p = punto del infinito de las rectas de m puntos: 9x20, 9x21 y 10x20 a 10x26.
"""
import sys

import base as B
import union_rayos as U
sys.path.insert(0, B.UPP2)
import grandes as G  # noqa: E402


def main():
    for m, n in [(9, 20), (9, 21)] + [(10, n) for n in range(20, 27)]:
        mm, R = G.grilla(n, m, [(0, 1, 0)])
        p = mm - 1
        rayos, ext = B.perfil_completo(mm, R, p)
        res = U.criterios_rayos(rayos, ext, limite=120)
        print("grilla %d x %d | %d puntos | mayor exterior %d | criterios de rayos (lista, termina T): %s" % (m, n, mm, ext[0], res), flush=True)


if __name__ == "__main__":
    main()
