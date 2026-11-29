"""Grillas reales m x n con p = punto del infinito de las rectas de m puntos.

Uso: python3 exp_grillas.py MMAX NMAX
Para cada grilla calcula el perfil y evalua: (*) de 10.1', teorema M, teorema D (variantes 1 y 2 con hipotesis).
Si D' termina en el tablero interior, arma las filas y las controla (apoyo y conteos).
"""
import sys
import time

import base as B
import exp_mixto_general as MG
import triangulo as T
sys.path.insert(0, B.UPP2)
import cobertura as COB  # noqa: E402
import grandes as G  # noqa: E402


def main():
    mmax, nmax = int(sys.argv[1]), int(sys.argv[2])
    nmin = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    print("m n | 10.1' | M | D1 | D2 | filas D", flush=True)
    for m in range(3, mmax + 1):
        for n in range(max(m, nmin), nmax + 1):
            t0 = time.time()
            # columnas: puntos (i, j) con i fijo. El punto del infinito (0,1,0) esta en las rectas i = cte.
            mm, R = G.grilla(n, m, [(0, 1, 0)])
            p = mm - 1
            rayos, ext = B.perfil_completo(mm, R, p)
            assert set(rayos) == {m} and len(rayos) == n, (m, n, rayos[:5])
            ext3 = tuple(l for l in ext if l >= 3)
            e101 = COB.cond_101p_general(tuple(sorted(rayos, reverse=True)), ext3)
            cM = MG.clasificar(mm, R, p, total=False)
            orden = tuple(sorted(rayos))
            hip = {}
            for var in (1, 2):
                d = T.datos(orden, list(ext), var)
                hip[var] = d is not None and T.hipotesis(d[0], d[1], d[2])
            filas, h2 = T.filas_tablero(orden, ext, 2)
            okf = None
            if filas is not None:
                okf, msg = B.filas_ok(orden, filas, B.b_de(list(ext)))
            marca = "" if (e101 or cM or hip[1] or hip[2]) else "  <-- sin teorema"
            print(m, n, "|", e101, "|", cM, "|", hip[1], "|", hip[2], "|", okf, round(time.time() - t0, 1), marca, flush=True)


if __name__ == "__main__":
    main()
