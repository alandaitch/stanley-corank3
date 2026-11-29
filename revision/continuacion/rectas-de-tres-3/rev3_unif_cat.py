"""Certificado de una hoja (criterio propio) en todos los ordenes de geometrias del catalogo propio.
Uso: python3 rev3_unif_cat.py m desde hasta [parte partes]   (indices de geometria en catalogo_pts_m.json;
la parte reparte las permutaciones por indice modulo partes)"""
import itertools, json, sys, time
from rev3_lib import Geo
from rev3_unif import hoja

m, a, b = map(int, sys.argv[1:4])
parte, partes = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
cat = json.load(open("catalogo_pts_%d.json" % m))
t0 = time.time()
for gi in range(a, min(b, len(cat))):
    g = Geo(m, [tuple(t) for t in cat[gi]])
    n = 0
    sin = []
    for i, p in enumerate(itertools.permutations(range(m))):
        if i % partes != parte:
            continue
        n += 1
        if not hoja(g, list(p), True):
            sin.append(list(p))
    print("m", m, "geo", gi, "parte", parte, "de", partes, "ordenes", n, "ternas", len(cat[gi]), "sin hoja unica", len(sin), sin[:2],
          "seg", round(time.time() - t0, 1), flush=True)
