"""Experimento 4: regla de muescas (rapida, sin control exacto) en todo el catalogo de m puntos.
Clasifica p en recta maxima segun cuantas rectas maximas pasan por p."""
import sys, time
from collections import Counter
from base import filas_dprima, rayos
import geom
from muescas import buscar
for m in map(int, sys.argv[1:]):
    cat = geom.catalogo(m)
    c = Counter(); ej = []
    t0 = time.time()
    for gi, big in enumerate(cat):
        rows = filas_dprima(m, big)
        K = max([len(L) for L in big], default=2)
        for p in range(m):
            ry = rayos(m, big, p)
            nmax = ry.count(K - 1)
            r = buscar(rows, ry)
            ok = isinstance(r, list)
            c[(nmax, ok)] += 1
            if nmax >= 1 and not ok and len(ej) < 8:
                ej.append((gi, p, ry, sorted(len(L) for L in big), rows))
    print("m", m, "(rectas maximas por p, muescas ok):", sorted(c.items()), "seg", round(time.time()-t0,1))
    for e in ej: print("   falla:", e)
    sys.stdout.flush()
