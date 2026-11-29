"""Certificado de una hoja (criterio propio) en todos los ordenes de geometrias del catalogo propio.
Uso: python3 rev3_unif_cat.py m desde hasta   (indices de geometria en catalogo_pts_m.json)"""
import itertools, json, sys, time
from rev3_lib import Geo
from rev3_unif import hoja

m, a, b = map(int, sys.argv[1:4])
cat = json.load(open("catalogo_pts_%d.json" % m))
t0 = time.time()
for gi in range(a, min(b, len(cat))):
    g = Geo(m, [tuple(t) for t in cat[gi]])
    sin = [list(p) for p in itertools.permutations(range(m)) if not hoja(g, list(p), True)]
    print("m", m, "geo", gi, "ternas", len(cat[gi]), "sin hoja unica", len(sin), sin[:2], "seg", round(time.time() - t0, 1), flush=True)
