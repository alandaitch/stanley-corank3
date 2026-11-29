"""Experimento 25: arreglos de rectas tropicales genuinas y tipos universales.

Cada punto p de N es una recta tropical con apice entero v_p = (x_p, y_p).
Rayos: oeste, sur y noreste. Sector de un punto c: argmax de (0, c_x - x_p, c_y - y_p).
Apices genericos de a pares: x, y y x - y distintos. Dos rectas se cortan en un punto.
Rectas de N: conjuntos de tres o mas rectas tropicales que pasan por un mismo punto.
Caras: celdas con los tres colores. Coloreo de la cara: el sector de cada recta.
Pregunta: la familia de caras es un tipo universal de N?
"""
import itertools
import random
import sys
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb


def corte(v, w):
    """Punto de corte de dos rectas tropicales con apices genericos v, w."""
    (x1, y1), (x2, y2) = v, w
    cands = []
    for (a, b) in ((v, w), (w, v)):
        (xa, ya), (xb, yb) = a, b
        if xb <= xa and ya <= yb:          # oeste de a con sur de b
            cands.append((xb, ya))
        t = ya - yb                        # oeste de a con noreste de b
        if t >= 0 and xb + t <= xa:
            cands.append((xb + t, ya))
        t = xa - xb                        # sur de a con noreste de b
        if t >= 0 and yb + t <= ya:
            cands.append((xa, yb + t))
    cands = set(cands)
    assert len(cands) == 1, (v, w, cands)
    return cands.pop()


def arreglo_azar(m, B, rng):
    while True:
        xs = rng.sample(range(B), m)
        ys = rng.sample(range(B), m)
        ap = list(zip(xs, ys))
        if len(set(x - y for x, y in ap)) == m:
            return ap


def analizar(ap):
    m = len(ap)
    pts = {}
    for i, j in itertools.combinations(range(m), 2):
        pts.setdefault(corte(ap[i], ap[j]), set()).update((i, j))
    big = sorted(tuple(sorted(s)) for s in pts.values() if len(s) >= 3)
    # pares en mas de una recta: no seria un espacio lineal
    vistos = set()
    for L in big:
        for par in itertools.combinations(L, 2):
            if par in vistos:
                return None
            vistos.add(par)
    lo = min(min(v) for v in ap) - 2
    hi = max(max(v) for v in ap) + 2
    tipos = set()
    for i in range(lo, hi + 1):
        for j in range(lo, hi + 1):
            for (dx, dy) in ((0.6, 0.3), (0.3, 0.6)):
                c = (i + dx, j + dy)
                col = tuple(max(range(3), key=lambda k: (0, c[0] - x, c[1] - y)[k]) for (x, y) in ap)
                if len(set(col)) == 3:
                    tipos.add(col)
    return big, sorted(tipos)


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    res = {"universal": 0, "falla": 0, "caras mal contadas": 0, "no lineal": 0, "rango bajo": 0}
    con_triples = 0
    ejemplos = []
    for _ in range(reps):
        m = rng.randint(4, 7)
        B = rng.randint(m, m + 2)
        ap = arreglo_azar(m, B, rng)
        r = analizar(ap)
        if r is None:
            res["no lineal"] += 1
            continue
        big, tipos = r
        g1 = geom.Geo(m, big, [1] * m)
        if g1.collinear((1 << m) - 1):
            res["rango bajo"] += 1
            continue
        h1 = geom.hvec_recursivo(g1)
        if len(tipos) != h1[-1]:
            res["caras mal contadas"] += 1
            if len(ejemplos) < 3:
                ejemplos.append(("conteo", ap, big, len(tipos), h1[-1]))
            continue
        ok = True
        for _ in range(25):
            a = [rng.randint(1, 4) for _ in range(m)]
            T = [tuple(sum(a[p] for p in range(m) if col[p] == k) - 1 for k in (1, 2, 0)) for col in tipos]
            g = geom.Geo(m, big, a)
            if hilb(clausura(T)) != geom.hvec_recursivo(g):
                ok = False
                if len(ejemplos) < 3:
                    ejemplos.append(("pesos", ap, big, a))
                break
        res["universal" if ok else "falla"] += 1
        if big and ok:
            con_triples += 1
    print(res, "| universales con al menos una recta de tres puntos:", con_triples)
    for e in ejemplos:
        print("  ejemplo:", e)
