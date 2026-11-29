# Perfiles con H par y sigma > 0 donde falla el método de arena: probar otra recta terminal.
# La PVE no exige que la recta terminal tenga masa máxima. Se elige una masa K' con otra paridad.
# Sirve para Stanley, no para M↑ literal.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from marriba import pila_marriba, sigma
from marriba2 import pila_marriba2
from collections import Counter
st = Counter(); pend = []
for ln in open("control_marriba.log"):
    if not ln.startswith("falla"): continue
    n, K, sec, sg, ej = json.loads(ln[6:])
    if (n - K) % 2: continue
    st["fallas previas con H par"] += 1; hecho = False
    for K2 in sorted(set(sec), reverse=True):
        sec2 = list(sec); sec2.remove(K2); sec2.append(K); sec2.sort(reverse=True)
        pisos, info = pila_marriba(n, K2, sec2)
        if pisos is None and (n - K2) % 2 == 1: pisos, info = pila_marriba2(n, K2, sec2)
        if pisos is not None:
            st["resueltas con otra terminal"] += 1; st["K' = K - %d" % (K - K2)] += 1; hecho = True; break
    if not hecho: pend.append((n, K, sec))
print(json.dumps(st)); out = open("otra_terminal.log", "w"); print(json.dumps(st), file=out)
for p in pend: print("pendiente", json.dumps(p), file=out)
print(len(pend), "pendientes"); 
for p in pend[:6]: print(p)
