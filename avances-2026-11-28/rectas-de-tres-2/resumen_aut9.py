"""Resume el Teorema U en las geometrias de 9 puntos con grupo de automorfismos de orden >= 24."""
import collections
import json
import os
import sys

import vivos  # noqa: F401  agrega las rutas de la base
from geom import catalogo
from nucleo import rango3

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "revision", "continuacion", "rectas-de-tres-2")))
import teo_d  # noqa: E402

m = 9
geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
d1 = json.load(open(os.path.join(AQUI, "registros", "cono_orbitas_cat_9_aut24_parte1.json")))
d2 = json.load(open(os.path.join(AQUI, "registros", "cono_orbitas_cat_9_aut24.json")))
pg = d1["por_geometria"] + d2["por_geometria"]
arb = collections.Counter(a["geo"] for a in d2["arboles"])
t3a = teo_d.canon(9, [(0, 1, 8), (2, 3, 8), (2, 4, 7), (2, 5, 6), (3, 4, 6), (3, 5, 7), (4, 5, 8), (6, 7, 8)])
ab = teo_d.canon(9, [(2, 3, 8), (2, 4, 7), (2, 5, 6), (3, 4, 6), (3, 5, 7), (4, 5, 8), (6, 7, 8)])
especiales = {}
for x in pg:
    c = teo_d.canon(9, geos[x["geo"]])
    if c == t3a:
        especiales["contraejemplo_T3a"] = x
    if c == ab:
        especiales["falla_A_y_B"] = x
res = {"geometrias": len(pg), "orbitas": sum(x["orbitas"] for x in pg),
       "ordenes": sum(x["ordenes_cubiertos"] for x in pg), "esperado": len(pg) * 362880,
       "sin_certificado": len(d1["sin_certificado"]) + len(d2["sin_certificado"]),
       "arboles_por_geometria": dict(arb), "hojas_max": d2["hojas_max"], "control_malos": d1["control_malos"] + d2["control_malos"],
       "especiales": especiales}
json.dump(res, open(os.path.join(AQUI, "registros", "cono_orbitas_cat_9_aut24_resumen.json"), "w"), indent=1)
print(res)
