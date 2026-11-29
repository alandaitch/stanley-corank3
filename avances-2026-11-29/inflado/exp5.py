"""Experimento 5: (a) fallas de la regla de muescas con una sola recta maxima por p (catalogo 9);
(b) en todo D' de los catalogos hasta 10, si cada piso termina en una parte 1 (pared y = 0)."""
import sys
from collections import Counter
from base import filas_dprima, rayos
import geom
from muescas import buscar
cat = geom.catalogo(9)
for gi, big in enumerate(cat):
    rows = filas_dprima(9, big)
    K = max([len(L) for L in big], default=2)
    for p in range(9):
        ry = rayos(9, big, p)
        if ry.count(K - 1) == 1 and not isinstance(buscar(rows, ry), list):
            print("falla 1 recta max:", gi, p, ry, sorted(len(L) for L in big), rows)
c = Counter(); ej = []
for m in range(4, 11):
    vistos = set()
    for big in geom.catalogo(m):
        key = tuple(sorted(len(L) for L in big))
        if key in vistos: continue
        vistos.add(key)
        rows = filas_dprima(m, big)
        ok = all(r[-1] == 1 for r in rows)
        c[(m, ok)] += 1
        if not ok and len(ej) < 5: ej.append((m, key, rows))
print(sorted(c.items())); print(ej)
