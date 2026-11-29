"""Alineacion de prefijos en una pila de lider: para cada prefijo superior, los prefijos inferiores que lo cubren.

Imprime tiempos t (posicion en sigma del ultimo lider leido) y tamanos.
"""
import random
import sys

from base import ag23, fano, pesos, sts13, sts15
from lider import Lider

nombre, semilla, modo = sys.argv[1], int(sys.argv[2]), sys.argv[3]
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23, "sts13": sts13, "sts15": sts15}[nombre]()
a = pesos(m, rng, modo)
orden = sorted(range(m), key=lambda x: (-a[x], x))
rango = {x: i for i, x in enumerate(orden)}
L = Lider(m, R, a)
s = L.buscar()
g = L.g
print("sigma:", " ".join("r%d" % rango[x] for x in s))


def prefijos(c, cola):
    """Lista (t, conjunto) de prefijos propios del piso de centro c; t = indice del lider en la cola."""
    Q = sum(1 << x for x in cola)
    visto = 0
    out = []
    for t, x in enumerate(cola):
        if visto >> x & 1:
            continue
        visto |= g.line_of[c][x] & Q
        out.append((t, visto))
    return out[:-1]


for k in range(m - 3):
    p, q = s[k], s[k + 1]
    cola_p, cola_q = list(s[k + 1:]), list(s[k + 2:])
    if g.collinear(sum(1 << x for x in cola_p)):
        break
    inf = prefijos(p, cola_p)
    sup = prefijos(q, cola_q)
    lineas = []
    for t, S in sup:
        ms = g.w(S)
        cub = [(t2 - 1, bin(T).count("1") - 1) for t2, T in inf if ms <= g.w(T) <= ms + a[q]]
        lineas.append("t=%d |S|=%d <- %s" % (t, bin(S).count("1"), ",".join("t'=%d(|R|=%d)" % c for c in cub)))
    print("centros r%d -> r%d:" % (rango[p], rango[q]), " ; ".join(lineas))
