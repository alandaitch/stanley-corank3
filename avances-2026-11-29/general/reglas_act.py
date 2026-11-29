"""Reglas de actividad: cada elemento pasivo aporta una variable segun una regla.

Base B = {b1 < b2 < b3} (posiciones en la palabra). Para e fuera de B:
  C = elementos de B en el circuito fundamental de e.
  e es pasivo si min(C) < e.
Una regla asigna a cada e pasivo un indice en {0,1,2} (la variable).
Para toda regla que da una biyeccion en el caso uniforme, el conteo por grado es h.
Se prueba si el conjunto de monomios es un ideal de orden puro.
"""
import itertools
import sys
import geom_local  # noqa: F401
import geom
from actividad import es_ideal_puro
from construir import h_de


def circuito(g, w, B, e):
    """Indices (0,1,2) de los elementos de B en el circuito fundamental de e."""
    pe = w[e]
    pts = [w[b] for b in B]
    for i in range(3):
        if pts[i] == pe:
            return (i,)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        if g.line_of[pts[i]][pts[j]] >> pe & 1:
            return (i, j)
    return (0, 1, 2)


def monomios(g, w, regla):
    n = len(w)
    out = []
    for B in itertools.combinations(range(n), 3):
        p = [w[b] for b in B]
        if len(set(p)) < 3 or (g.line_of[p[0]][p[1]] >> p[2] & 1):
            continue
        mon = [0, 0, 0]
        for e in range(n):
            if e in B:
                continue
            C = circuito(g, w, B, e)
            if B[C[0]] > e:
                continue  # activo
            mon[regla(B, e, C)] += 1
        out.append(tuple(mon))
    return out


def r_pos(B, e, C):
    """Regla de posicion: el mayor elemento de la base por debajo de e."""
    return max(i for i in range(3) if B[i] < e)


def r_max(B, e, C):
    """Mayor elemento del circuito (dentro de la base) por debajo de e."""
    return max(i for i in C if B[i] < e)


def r_min(B, e, C):
    return C[0]


def r_mixta(B, e, C):
    """Paralelos: variable de su gemelo. Resto: posicion."""
    if len(C) == 1:
        return C[0]
    return max(i for i in range(3) if B[i] < e)


REGLAS = {"pos": r_pos, "max": r_max, "mixta": r_mixta}

if __name__ == "__main__":
    m, tope = int(sys.argv[1]), int(sys.argv[2])
    cat = geom.catalogo(m)
    cuenta = {k: [0, 0] for k in REGLAS}
    tot = 0
    for big in cat:
        for a in itertools.product(range(1, tope + 1), repeat=m):
            g = geom.Geo(m, big, a)
            d = g.n - 3
            elems = [p for p in range(m) for _ in range(a[p])]
            for w in set(itertools.permutations(elems)):
                pes = [0] * m
                for p in w[:3]:
                    pes[p] += 1
                if len(set(w[:3])) < 3 or h_de(m, big, pes) is None:
                    continue
                tot += 1
                for k, r in REGLAS.items():
                    G = monomios(g, list(w), r)
                    ok, msg = es_ideal_puro(G, d)
                    cuenta[k][0 if ok else 1] += 1
    print("m", m, "tope", tope, "palabras", tot, {k: tuple(v) for k, v in cuenta.items()})
