"""Resume todas las corridas por orbitas del catalogo de 9 puntos (Teorema U9 completo o parcial)."""
import glob
import json
import os

AQUI = os.path.dirname(os.path.abspath(__file__))
vistos = {}
tot = {"ordenes": 0, "uniformes": 0, "con_cortes": 0, "sin_certificado": 0, "control_malos": 0, "topes": 0}
hojas = 0
for f in sorted(glob.glob(os.path.join(AQUI, "registros", "cono_orbitas_cat_9*.json"))):
    if f.endswith("_resumen.json") or f.endswith("u9_resumen.json"):
        continue
    d = json.load(open(f))
    if "por_geometria" not in d:
        continue
    for x in d["por_geometria"]:
        vistos[x["geo"]] = x
    for k in tot:
        v = d.get(k, 0)
        tot[k] += len(v) if isinstance(v, list) else v
    hojas = max(hojas, d.get("hojas_max", 0))
geos = sorted(vistos)
res = {"geometrias_cubiertas": len(geos), "de": 163, "orbitas": sum(vistos[g]["orbitas"] for g in geos),
       "ordenes_cubiertos": sum(vistos[g]["ordenes_cubiertos"] for g in geos), "hojas_max": hojas, **tot,
       "faltan": [g for g in range(163) if g not in vistos]}
json.dump(res, open(os.path.join(AQUI, "registros", "u9_resumen.json"), "w"), indent=1)
print({k: (v if k != "faltan" else len(v)) for k, v in res.items()})
