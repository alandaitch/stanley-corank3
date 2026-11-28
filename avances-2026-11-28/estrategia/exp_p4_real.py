"""Experimento 12: versiones reales (P, P2, R, A, A_L) (alguna recta final y borrado decreciente fuera de ella)
sobre todas las instancias duras reunidas en registros/ y en las familias de obstrucciones.
Uso: python3 exp_p4_real.py
"""
import glob
import json
import random

from exp_ordenes import ordenes
from geom import Geo
from palomar import palomar
from pilas import Buscador

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
casos = [("fano_resto_U%d" % U, 7, FANO, [U, 2 * U, 4 * U, 1, 2, 3, 4]) for U in range(1, 12)]
for mm in (2, 3, 4):
    m, big, a, _ = palomar(mm)
    casos.append(("palomar%d" % mm, m, big, a))
m3, big3, _, _ = palomar(3)
casos.append(("contraejemplo_P", m3, big3, [3, 1, 1, 1, 2, 4, 6]))
for f in sorted(glob.glob("registros/adv_*.json")):
    if "advA" in f:
        continue
    for line in open(f):
        if line.startswith("{"):
            d = json.loads(line)
            for i, x in enumerate(d.get("fallas", [])):
                casos.append(("%s#%d" % (f.split("/")[-1], i), x["m"], x["big"], x["a"]))
out = []
for nombre, m, big, a in casos:
    g = Geo(m, big, a)
    r = {}
    for fam in ("l0desc", "lxdesc", "desc"):
        try:
            r[fam] = any(Buscador(g, rc="fijo", orden=list(o), limite=10 ** 6).resolver() is not None
                         for o in ordenes(g, fam, random.Random(0)))
        except TimeoutError:
            r[fam] = None
    r["A"] = Buscador(g).resolver() is not None
    r["A_L"] = Buscador(g, rf="linea").resolver() is not None
    out.append(dict(caso=nombre, n=g.n, **r))
    print(json.dumps(out[-1]), flush=True)
res = {fam: sum(1 for x in out if x[fam] is False) for fam in ("l0desc", "lxdesc", "desc", "A", "A_L")}
print(json.dumps(dict(casos=len(out), fallas_reales=res)))
