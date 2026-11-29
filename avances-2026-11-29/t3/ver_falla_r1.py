"""Muestra donde falla la pila de lider con sigma decreciente (R1 puro), desde la cola."""
import random
import sys

from base import ag23, fano, pesos, sts13
from lider import Lider

nombre, semilla, casos = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23, "sts13": sts13}[nombre]()
vistos = 0
while vistos < casos:
    eps = rng.sample(range(0, 90), m)
    a = [5000 + e for e in eps]
    orden = sorted(range(m), key=lambda x: -a[x])
    rango = {x: i for i, x in enumerate(orden)}
    L = Lider(m, R, a)
    g = L.g
    sigma = orden

    def bloques(c, cola):
        Q = sum(1 << x for x in cola)
        visto = 0
        out = []
        for x in cola:
            if visto >> x & 1:
                continue
            b = g.line_of[c][x] & Q
            visto |= b
            out.append([y for y in cola if b >> y & 1])
        return out

    falla = None
    for s in range(m - 4, -1, -1):
        cola = sigma[s + 1:]
        if g.collinear(sum(1 << x for x in cola)):
            continue
        inf = L.piso(sigma[s], cola)
        sup = L.piso(sigma[s + 1], cola[1:])
        if g.collinear(sum(1 << x for x in cola[1:])):
            continue
        if not L.anidado(sup, inf, a[sigma[s + 1]]):
            falla = s
            break
    if falla is None:
        continue
    vistos += 1
    s = falla
    print("eps por rango", [eps[x] for x in orden])
    print("falla en la transicion r%d -> r%d" % (rango[sigma[s]], rango[sigma[s + 1]]))
    for k in (s, s + 1):
        bl = bloques(sigma[k], sigma[k + 1:])
        print("  centro r%d:" % rango[sigma[k]], " ".join("[" + ",".join("r%d" % rango[y] for y in b) + "]" for b in bl))
    inf = L.piso(sigma[s], sigma[s + 1:])
    sup = L.piso(sigma[s + 1], sigma[s + 2:])
    tau = a[sigma[s + 1]]
    print("  cortes inf menos tau:", [(c - tau) // 5000 for c in inf], [(c - tau) % 5000 for c in inf])
    print("  cortes sup:", [c // 5000 for c in sup], [c % 5000 for c in sup], "eps_q", tau - 5000)
