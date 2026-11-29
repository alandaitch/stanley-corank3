"""Casos con p en recta maxima y rayos no triviales: muestra filas y muescas usadas."""
import sys
from base import filas_dprima, ideal_pila, rango2, camino, prueba, rayos, caminos
import geom
from ver import muescas
m = int(sys.argv[1]); mx = int(sys.argv[2])
cat = geom.catalogo(m)
shown = 0
vistos = set()
for gi, big in enumerate(cat):
    rows = filas_dprima(m, big)
    G = ideal_pila(rows)
    T = [x for x in G if sum(x) == m - 3]
    K = max([len(L) for L in big], default=2)
    for p in range(m):
        ry = rayos(m, big, p)
        if (K - 1) not in ry:
            continue
        otros = list(ry); otros.remove(K - 1)
        if sum(1 for g in otros if g >= 2) < 2:
            continue
        key = (tuple(map(tuple, rows)), tuple(ry))
        if key in vistos: continue
        vistos.add(key)
        hc = rango2(ry)
        buenos = [w for w in caminos(G, 2) if prueba(camino(w, 2), G, T, hc)]
        print(gi, "rectas", sorted([len(L) for L in big], reverse=True), "rayos", ry, "filas", rows, "n_caminos", len(buenos))
        for w in buenos[:2]:
            print("     camino", "".join("xy"[c] for c in w), "muescas", muescas(rows, w))
        shown += 1
        if shown >= mx: sys.exit()
