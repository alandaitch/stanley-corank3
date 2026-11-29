"""Teorema Q: toda exterior tiene a lo sumo cuatro puntos.

Orden creciente de rayos. El rayo mayor G va al final y cumple G >= 3.
Cada torre j tiene floor(g_j / 3) casillas de ancho 3, pegadas a su borde izquierdo.
Los triples cuelgan del techo de cada casilla. La primera casilla de la torre mayor se llena primero.
Los dominos y las unidades llenan el resto de cada fila, de izquierda a derecha.
Hipotesis de capacidad: c4 <= suma de floor(g_j / 3) h_j.
"""
import itertools
import sys

import base as B


def capacidad(orden):
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    return sum((orden[j] // 3) * h[j] for j in range(1, t))


def filas_cuatro(orden, c3, c4):
    """Filas de E(orden) con c4 triples y c3 + c4 dominos. None si falla la hipotesis."""
    t = len(orden)
    h = [sum(orden[:j]) for j in range(t)]
    W = sum(orden)
    k = W - orden[-1]
    if orden[-1] < 3 or c4 > capacidad(orden):
        return None
    izq = {j: W - h[j] - orden[j] for j in range(1, t)}
    # casillas en orden: la primera de la torre mayor, luego el resto
    casillas = [(j, izq[j] + 3 * i) for j in range(t - 1, 0, -1) for i in range(orden[j] // 3)]
    triple = set()  # (columna inicial, fila)
    falta = c4
    for j, c in casillas:
        r = min(falta, h[j])
        for y in range(h[j] - r, h[j]):
            triple.add((c, y))
        falta -= r
    assert falta == 0
    om = B.anchos(orden)
    dom = c3 + c4
    out = []
    for y, w in enumerate(om):
        ends = set()
        x = 0
        while x < w:
            if (x, y) in triple:
                x += 3
            elif dom > 0 and x + 1 < w and (x + 1, y) not in triple:
                dom -= 1
                x += 2
            else:
                x += 1
            ends.add(x)
        out.append(ends)
    if dom > 0:
        return None
    return out


def main():
    """Catalogo: perfiles con exteriores <= 4 y alguna de 4. Verifica el ideal contra h."""
    mmax = int(sys.argv[1])
    pf = B.catalogo_perfiles(mmax)
    tot = aplica = ok = 0
    for (rayos, ext), (m, R, p) in sorted(pf.items()):
        if not ext or ext[0] != 4 or len(rayos) < 2:
            continue
        tot += 1
        orden = tuple(sorted(rayos))
        c3 = sum(1 for l in ext if l == 3)
        c4 = sum(1 for l in ext if l == 4)
        filas = filas_cuatro(orden, c3, c4)
        if filas is None:
            continue
        aplica += 1
        b = B.b_de(list(ext))
        good, msg = B.filas_ok(orden, filas, b)
        if good:
            good, msg = B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 2, 4))
        ok += good
        if not good:
            print("MAL", rayos, ext, msg)
    print("perfiles con mayor exterior 4:", tot, "con hipotesis:", aplica, "ideales correctos:", ok)


if __name__ == "__main__":
    main()
