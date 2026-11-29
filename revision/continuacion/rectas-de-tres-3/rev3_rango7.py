"""Catalogo propio de 7 puntos: por cada rango r, cuantos ordenes no tienen pila D con centro de rango r.
Uso: python3 rev3_rango7.py desde hasta"""
import itertools, json, sys, time
from rev3_lib import Geo, buscar_dom2, orden_borrado, pisos

a, b = map(int, sys.argv[1:3])
cat = json.load(open("catalogo_pts_7.json"))
falla = [0] * 7
n = 0
t0 = time.time()
for gi in range(a, min(b, len(cat))):
    g = Geo(7, [tuple(t) for t in cat[gi]])
    for perm in itertools.permutations(range(7)):
        rango = list(perm)
        n += 1
        for p1 in range(7):
            if buscar_dom2(pisos(g, orden_borrado(g, p1, rango)), rango) is None:
                falla[rango[p1]] += 1
print("geos", a, b, "ordenes", n, "fallas por rango", falla, "seg", round(time.time() - t0, 1))
