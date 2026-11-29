# Control conjunto de M↑ en los perfiles del catálogo con b' < 0.
# Método 1 (numérico): pisos finos de arena y D' bicolor (marriba.py).
# Método 2 (geométrico, sólo H impar): piso fino real por una unidad exterior y cadenas propias (impar.py).
# Cada pila se verifica contra h.
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo
from perfiles import lineas
from marriba import pila_marriba, sigma
from impar import mejor_impar
from collections import Counter
P = [o for o in json.load(open("../dprima-grueso/perfiles_9.json")) if o["bp"] < 0]
P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
cat = pickle.load(open("../../catalog3_9.pkl", "rb")); st = Counter(); fallas = []
for o in P:
    n, K, sec = o["n"], o["K"], o["sec"]; H = n - K; sg = sigma(n, K, sec)
    clase = "H impar" if H % 2 else ("H par sigma=0" if sg == 0 else "H par sigma>0")
    st[clase] += 1
    pisos, info = pila_marriba(n, K, sec)
    if pisos is not None: st[clase + ": ok numerico"] += 1; continue
    if H % 2 == 1:
        m, gi, bits = o["ej"]; Ls = lineas(m, cat[m][gi])
        w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
        G = Geo(range(m), [set(x) for x in Ls], w)
        pisos, info2 = mejor_impar(G)
        if pisos is not None: st[clase + ": ok geometrico"] += 1; continue
    st[clase + ": falla"] += 1
    if len(fallas) < 400: fallas.append((n, K, sec, sg, o["ej"]))
print(json.dumps(st)); out = open("control_marriba.log", "w"); print(json.dumps(st), file=out)
for f in fallas: print("falla", json.dumps(f), file=out)
