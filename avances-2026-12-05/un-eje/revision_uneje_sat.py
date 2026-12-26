# Revision independiente: los puntos que da z3 (respuesta sat) se verifican con mi evaluacion numerica exacta:
# estan en la camara, cumplen la restriccion y ninguna construccion del certificado es valida en ellos.
import sys, os, json, math, collections
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import revision_uneje_lib as L
cf = L.configuraciones(); certs = {(d["pasada"], d["cert"]["ci"], d["cert"]["orden"]): d["cert"] for d in L.cargar_certs()}
st = collections.Counter()
for l in open(os.path.join(L.AQUI, "revision_uneje_z3_ge.jsonl")):
    r = json.loads(l)
    if r["z3"] != "sat": continue
    geo = L.Geo(cf[r["ci"]]); a = {p: Fraction(v) for p, v in r["punto"].items()}
    c = certs[(r["pasada"], r["ci"], r["orden"])]
    ok_cam = L.camara_ok(a, r["orden"]) and all(v > 0 for v in a.values()); ok_res = L.restr_ge(geo, a, r["orden"])
    cubierto = 0
    for x in c["construcciones"]:
        et, _ = L.construir(geo, x)
        if L.region_num(a, et): cubierto += 1
    st[(ok_cam, ok_res, cubierto == 0)] += 1
    print(r["pasada"], r["ci"], r["orden"], "camara", ok_cam, "restriccion", ok_res, "construcciones validas en el punto:", cubierto, "de", len(c["construcciones"]),
          "| restriccion estricta:", L.restr_gt(geo, a, r["orden"]))
print(dict(st))
