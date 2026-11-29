# Resume los registros exp_v2_*.log: éxitos del Algoritmo V, tamaños, patrón usado y motivos de falla.
import json, sys
from collections import Counter
for fn in sys.argv[1:]:
    C = Counter(); F = Counter(); M = Counter(); ns = []; ts = []
    for l in open(fn):
        try:
            o = json.loads(l)
        except Exception:
            continue
        if not isinstance(o, dict) or "res" not in o:
            continue
        C[o["res"]] += 1
        ns.append(o["n"]); ts.append(o["t"])
        if o["res"] == "ok":
            F[(o["f"][0], len(o["f"][1]))] += 1
        else:
            M[o["motivo"][0].split(": ", 1)[1] if o["motivo"] else "?"] += 1
    print(fn, dict(C), "| n de", min(ns), "a", max(ns), "| t max", max(ts), "| (f, recortes):", dict((str(k), v) for k, v in sorted(F.items())), "| motivos:", dict(M))
