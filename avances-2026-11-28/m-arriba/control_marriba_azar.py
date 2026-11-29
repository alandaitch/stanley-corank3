# M↑ numérico (marriba.py) y geométrico (impar.py) sobre las 300 geometrías al azar de DG/azar_Marriba_1.log (n <= 30, b' < 0).
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import geo_pg_subset, check_ideal, stack_ideal, target_h
from marriba import pila_marriba, sigma
from impar import mejor_impar
from collections import Counter
st = Counter(); fallas = []
for ln in open("../dprima-grueso/azar_Marriba_1.log"):
    o = json.loads(ln)
    w = {p: (2 if p in set(o["dobles"]) else 1) for p in o["puntos"]}
    G = geo_pg_subset(o["q"], o["puntos"]).reweight(w)
    ws = sorted((G.wl(L) for L in G.lines), reverse=True); n, K = G.n, ws[0]; sec = [x for x in ws[1:] if x >= 3]
    H = n - K; sg = sigma(n, K, sec)
    clase = "H impar" if H % 2 else ("H par sigma=0" if sg == 0 else "H par sigma>0")
    st[clase] += 1
    pisos, info = pila_marriba(n, K, sec, verificar=False)
    if pisos is not None and check_ideal(stack_ideal(pisos), target_h(G))[0]:
        st[clase + ": ok numerico"] += 1; continue
    if H % 2 == 1:
        pisos, info2 = mejor_impar(G)
        if pisos is not None: st[clase + ": ok geometrico"] += 1; continue
    st[clase + ": falla"] += 1
    if len(fallas) < 40: fallas.append((n, K, sg, len(sec)))
print(json.dumps(st)); out = open("control_marriba_azar.log", "w"); print(json.dumps(st), file=out)
for f in fallas: print("falla", f, file=out)
