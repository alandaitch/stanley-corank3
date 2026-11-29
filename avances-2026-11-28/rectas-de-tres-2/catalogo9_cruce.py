"""Cruce del catalogo de 9 puntos con el generador del revisor.

Usa la funcion catalogo de revision/continuacion/rectas-de-tres-2/teo_d.py, sin modificarla.
Cuenta las clases de rango 3 (sin una recta que contenga todos los puntos) y las compara con el catalogo de la base.
Guarda solo en registros/ de esta carpeta.
"""
import json
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
REV = os.path.normpath(os.path.join(AQUI, "..", "..", "revision", "continuacion", "rectas-de-tres-2"))
sys.path.insert(0, REV)
import teo_d  # noqa: E402

sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
sys.path.insert(0, os.path.join(AQUI, "..", "rectas-de-tres"))
from geom import catalogo  # noqa: E402
from nucleo import rango3  # noqa: E402

n = int(sys.argv[1]) if len(sys.argv) > 1 else 9
t0 = time.time()
rev = [c for c in teo_d.catalogo(n) if rango3(n, [tuple(t) for t in c])]
base = [b for b in catalogo(n) if all(len(L) <= 3 for L in b) and rango3(n, b)]
canon_base = {teo_d.canon(n, [tuple(sorted(L)) for L in b]) for b in base}
canon_rev = set(rev)
out = {"n": n, "revisor": len(canon_rev), "base": len(base), "base_distintas": len(canon_base),
       "iguales": canon_base == canon_rev, "seg": round(time.time() - t0, 1)}
json.dump(out, open(os.path.join(AQUI, "registros", "catalogo%d_cruce.json" % n), "w"), indent=1)
print(out)
