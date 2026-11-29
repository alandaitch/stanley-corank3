# Resume los registros exp1*.log: éxito del patrón de dos capas por recta terminal.
import json, sys
from collections import Counter
C = Counter(); bad = []
for fn in sys.argv[1:]:
    for l in open(fn):
        o = json.loads(l)
        rs = o["res"]
        okmax = [r["res"] for r in rs if r["K"] == o["Kmax"]]
        C["instancias"] += 1
        C["recta maxima: alguna sirve" if "ok" in okmax else "recta maxima: ninguna sirve"] += 1
        C["alguna recta sirve" if any(r["res"] == "ok" for r in rs) else "ninguna recta sirve"] += 1
        for r in rs:
            C[("recta", r["res"])] += 1
            if r["res"] != "ok":
                bad.append((o, r))
for k, v in sorted(C.items(), key=str):
    print(k, v)
for o, r in bad[:12]:
    print("FALLA", o["m"], o["rectas"], o["w"], "n", o["n"], "L0", r["L0"], "K", r["K"], "f", r["f"], "g", r["g"], r["res"], r["t"])
