"""Obstruccion a un tipo universal (condicion necesaria, por conteo de coloreos).

Lema 4.1 de general: en un tipo universal ninguna recta toca los tres colores de una cara.
Para pesos a, toda cara vale t(a) = (a(X)-1, a(Y)-1, a(Z)-1) para un coloreo sin recta tricolor.
Sea TT(a) el conjunto de todos esos monomios. La clausura de TT(a) debe contener al certificado.
Condicion necesaria: para cada grado j, la clausura de TT(a) tiene al menos h_j(S, a) monomios de grado j.
Uso: python3 obstruccion.py m tope gi [gi ...]   (tope = peso maximo; prueba todos los pesos en {1..tope}^m)
"""
import itertools
import sys
from arreglo import geom, clausura, hilb


def coloreos_validos(m, big):
    out = []
    for c in itertools.product(range(3), repeat=m):
        if len(set(c)) < 3:
            continue
        if any(len(set(c[p] for p in L)) == 3 for L in big):
            continue
        out.append(c)
    return out


def prueba(m, big, tope):
    cols = coloreos_validos(m, big)
    for a in itertools.product(range(1, tope + 1), repeat=m):
        n = sum(a)
        h = geom.hvec_recursivo(geom.Geo(m, big, list(a)))
        TT = set()
        for c in cols:
            t = [-1, -1, -1]
            for p in range(m):
                t[c[p]] += a[p]
            TT.add(tuple(t))
        hc = hilb(clausura(TT), n - 3)
        for j in range(n - 2):
            if hc[j] < h[j]:
                return a, j, hc[j], h[j], len(cols)
    return None


if __name__ == "__main__":
    m = int(sys.argv[1])
    tope = int(sys.argv[2])
    cat = geom.catalogo(m)
    for gi in map(int, sys.argv[3:]):
        r = prueba(m, cat[gi], tope)
        if r is None:
            print(m, gi, "sin obstruccion con pesos <=", tope, flush=True)
        else:
            a, j, hc, hj, nc = r
            print(m, gi, "OBSTRUIDA: pesos", a, "grado", j, "clausura", hc, "< h_j =", hj,
                  "(coloreos sin recta tricolor:", nc, ")", flush=True)
