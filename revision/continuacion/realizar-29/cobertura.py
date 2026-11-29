"""Tarea 2: cobertura final de M_n con arreglos verificados (autor + propios)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import check_cert
H = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(H, "M_n.json")))
R = json.load(open(os.path.join(H, "hs_realizados.json")))
own = {}
for fn in ("cubrir.jsonl", "cubrir2.jsonl"):
    for l in open(os.path.join(H, fn)):
        r = json.loads(l)
        if r["arreglo"]:
            arr = [tuple(x) for x in r["arreglo"]]
            ok, info = check_cert(arr, r["h"])
            if ok:
                own.setdefault(str(sum(a for _, _, a in arr)), set()).add(tuple(r["h"]))
for n in "56789":
    Mn = set(map(tuple, M[n])); a = set(map(tuple, R.get(n, []))) & Mn; o = own.get(n, set()) & Mn
    print(n, "M_n", len(Mn), "con arreglo del autor", len(a), "con arreglo propio (sin arreglo del autor)", len(o - a), "sin arreglo", len(Mn - a - o))
