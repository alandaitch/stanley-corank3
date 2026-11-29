# ¿Alcanza con a lo sumo UN piso fino si se elige la recta terminal?
# Para cada perfil se prueban las masas de recta como masa terminal K', de mayor a menor.
# Sólo se aceptan K' con H' impar (un piso fino) o con H' par y sigma' = 0 (ninguno).
# Recetas numéricas: arena y bloques. Cada pila se verifica contra h.
import sys, json
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from marriba import pila_marriba, sigma
from marriba2 import pila_marriba2
from collections import Counter
P = json.load(open("../dprima-grueso/perfiles_9.json"))
solo_neg = len(sys.argv) > 1 and sys.argv[1] == "neg"
st = Counter(); pend = []
for o in P:
    if solo_neg and o["bp"] >= 0: continue
    n, K, sec = o["n"], o["K"], o["sec"]; todas = sorted(list(sec) + [K], reverse=True)
    st["perfiles"] += 1; hecho = False
    for rango, K2 in enumerate(sorted(set(todas), reverse=True)):
        sec2 = list(todas); sec2.remove(K2)
        H2 = n - K2
        if H2 < 1: continue
        if H2 % 2 == 0 and sigma(n, K2, sec2) != 0: continue
        pisos, info = pila_marriba(n, K2, sec2)
        if pisos is None and H2 % 2 == 1: pisos, info = pila_marriba2(n, K2, sec2)
        if pisos is not None:
            st["resueltos"] += 1; st["con la masa numero %d" % (rango + 1)] += 1
            st["pisos finos: %d" % sum(1 for t, c in pisos if t == 1)] += 1; hecho = True; break
    if not hecho: pend.append((n, K, sec, o["bp"]))
print(json.dumps(st, sort_keys=True)); out = open("un_fino%s.log" % ("_neg" if solo_neg else ""), "w"); print(json.dumps(st, sort_keys=True), file=out)
for p in pend: print("pendiente", json.dumps(p), file=out)
print(len(pend), "pendientes", pend[:5])
