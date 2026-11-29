"""Casos puntuales: fallas de Pa del registro cat_azar_9_1 (criterio D propio) y geometrias de 3 y 4 puntos.
Uso: python3 rev3_casos.py"""
import itertools
from rev3_lib import Geo, buscar_dom2, orden_borrado, pisos

casos = [([[2, 3, 8], [2, 4, 7], [2, 5, 6], [3, 4, 6], [3, 5, 7], [4, 5, 8], [6, 7, 8]], [0, 1, 2, 4, 3, 6, 5, 8, 7]),
         ([[0, 1, 8], [2, 3, 8], [2, 4, 7], [2, 5, 6], [3, 4, 6], [3, 5, 7], [4, 5, 8], [6, 7, 8]], [7, 0, 3, 5, 2, 6, 8, 4, 1])]
for T, rango in casos:
    g = Geo(9, [tuple(t) for t in T])
    pr = sorted(range(9), key=lambda x: rango[x])
    z = g.tercero[pr[0]][pr[1]]
    sirven = [p for p in range(9) if buscar_dom2(pisos(g, orden_borrado(g, p, rango)), rango) is not None]
    print("Pa:", [z] if z is not None else pr[:2], "centros con pila D:", sirven, "rangos:", sorted(rango[p] for p in sirven))
for m, geos in ((3, [[]]), (4, [[], [(0, 1, 2)]])):
    for T in geos:
        g = Geo(m, T)
        malos = 0
        for perm in itertools.permutations(range(m)):
            if not any(buscar_dom2(pisos(g, orden_borrado(g, p, list(perm))), list(perm)) is not None for p in range(m)):
                malos += 1
        print("m", m, "ternas", T, "ordenes sin centro", malos)
