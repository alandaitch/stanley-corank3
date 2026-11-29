"""Clasifica los exitos de regla.py: camino en un eje (pared clasica) o cadena genuina."""
import sys
from collections import Counter
from base import rayos
import geom
from regla import resolver
from muescas import notch
m = int(sys.argv[1])
c = Counter()
for gi, big in enumerate(geom.catalogo(m)):
    for p in range(m):
        r = resolver(m, big, p)
        if r is None:
            c["sin regla"] += 1; continue
        modo, rows, elec = r
        qs = [notch(rows[z], j, m - 1 - z) for z, (j, _) in enumerate(elec)]
        if all(q[0] == 0 for q in qs): t = "pared x=0"
        elif all(q[1] == 0 for q in qs): t = "pared y=0"
        else: t = "cadena genuina"
        c[(modo, t)] += 1
print("m", m, sorted(c.items()))
