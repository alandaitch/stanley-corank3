# Control de impar.py sobre los perfiles del catálogo con b' < 0 y H impar (una instancia por perfil).
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo
from perfiles import lineas
from impar import mejor_impar
from collections import Counter
P = [o for o in json.load(open("../dprima-grueso/perfiles_9.json")) if o["bp"] < 0 and (o["n"] - o["K"]) % 2 == 1]
cat = pickle.load(open("../../catalog3_9.pkl", "rb")); st = Counter(); fallas = []
a, b = int(sys.argv[1]), int(sys.argv[2])
for o in P[a:b]:
    m, gi, bits = o["ej"]; Ls = lineas(m, cat[m][gi])
    w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
    G = Geo(range(m), [set(x) for x in Ls], w)
    pisos, info = mejor_impar(G); st["perfiles"] += 1
    if pisos is not None: st["ok"] += 1
    else:
        c = Counter(x[:26] for x in info); st["falla"] += 1
        for k in c: st["motivo: " + k] += 1
        if len(fallas) < 12: fallas.append((o["ej"], o["n"], o["K"], dict(c)))
print(json.dumps(st)); out = open("control_impar_%d_%d.log" % (a, b), "w"); print(json.dumps(st), file=out)
for f in fallas: print("falla", f); print("falla", f, file=out)
