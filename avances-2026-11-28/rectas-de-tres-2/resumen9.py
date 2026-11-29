"""Resume las corridas de exh9.py."""
import glob
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
m = sys.argv[1] if len(sys.argv) > 1 else "9"
tot = {"geometrias": 0, "ordenes": 0, "pa_ok": 0, "pa_falla": 0, "libre_ok": 0, "sin_centro": 0, "limites": 0}
rq = None
for f in sorted(glob.glob(os.path.join(AQUI, "registros", "exh9_%s_*_10.json" % m))):
    d = json.load(open(f))
    for k in tot:
        tot[k] += len(d[k]) if isinstance(d[k], list) else d[k]
    rq = d["rango_que_sirve"] if rq is None else [x + y for x, y in zip(rq, d["rango_que_sirve"])]
print(tot)
print("rango del primer centro hallado (Pa primero, despues del mas liviano al mas pesado):", rq)
