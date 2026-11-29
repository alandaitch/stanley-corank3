# Control final de la segunda ronda. Para cada perfil con b' < 0 prueba, en orden:
#  1) arena: pisos finos de arena + D' bicolor (Teorema Q; patrón M↑);
#  2) bloques: bloques finos grandes bajo ladrillos gruesos (patrón M↑; con H par, el piso fino de abajo es de arena);
#  3) haz: piso fino real por una unidad exterior + cadenas propias (H impar; patrón M↑; usa la geometría);
#  4) otra terminal: los métodos 1 y 2 con otra recta terminal (vale para Stanley; no es M↑ literal).
# Cada pila se verifica contra h. Modos: catalogo | azar
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import Geo, geo_pg_subset, check_ideal, stack_ideal, target_h
from perfiles import lineas
from marriba import pila_marriba, sigma
from marriba2 import pila_marriba2, pila_marriba2_par
from impar import mejor_impar
from collections import Counter

def resolver(n, K, sec, G):
    H = n - K
    pisos, _ = pila_marriba(n, K, sec)
    if pisos is not None: return "arena", pisos
    if H % 2 == 1:
        pisos, _ = pila_marriba2(n, K, sec)
        if pisos is not None: return "bloques", pisos
        if G is not None:
            pisos, _ = mejor_impar(G)
            if pisos is not None: return "haz", pisos
    elif sigma(n, K, sec) > 0:
        pisos, _ = pila_marriba2_par(n, K, sec)
        if pisos is not None: return "bloques", pisos
    for K2 in sorted(set(sec), reverse=True):
        sec2 = list(sec); sec2.remove(K2); sec2.append(K); sec2.sort(reverse=True)
        pisos, _ = pila_marriba(n, K2, sec2)
        if pisos is None and (n - K2) % 2 == 1: pisos, _ = pila_marriba2(n, K2, sec2)
        if pisos is not None: return "otra terminal", pisos
    return None, None

st = Counter(); pend = []
if __name__ != "__main__":
    pass
elif sys.argv[1] == "catalogo":
    P = [o for o in json.load(open("../dprima-grueso/perfiles_9.json")) if o["bp"] < 0]
    cat = pickle.load(open("../../catalog3_9.pkl", "rb"))
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]; H = n - K; sg = sigma(n, K, sec)
        clase = "H impar" if H % 2 else ("H par sigma=0" if sg == 0 else "H par sigma>0")
        m, gi, bits = o["ej"]; Ls = lineas(m, cat[m][gi])
        w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
        G = Geo(range(m), [set(x) for x in Ls], w)
        metodo, pisos = resolver(n, K, sec, G)
        st[clase] += 1; st["%s: %s" % (clase, metodo or "falla")] += 1
        if metodo is None: pend.append((n, K, sec))
else:
    for ln in open("../dprima-grueso/azar_Marriba_1.log"):
        o = json.loads(ln)
        w = {p: (2 if p in set(o["dobles"]) else 1) for p in o["puntos"]}
        G = geo_pg_subset(o["q"], o["puntos"]).reweight(w)
        ws = sorted((G.wl(L) for L in G.lines), reverse=True); n, K = G.n, ws[0]; sec = [x for x in ws[1:] if x >= 3]
        H = n - K; sg = sigma(n, K, sec)
        clase = "H impar" if H % 2 else ("H par sigma=0" if sg == 0 else "H par sigma>0")
        metodo, pisos = resolver(n, K, sec, G)
        if pisos is not None and not check_ideal(stack_ideal(pisos), target_h(G))[0]: metodo = None
        st[clase] += 1; st["%s: %s" % (clase, metodo or "falla")] += 1
        if metodo is None: pend.append((n, K, sec))
if __name__ == "__main__":
    print(json.dumps(st, sort_keys=True)); out = open("control_final_%s.log" % sys.argv[1], "w"); print(json.dumps(st, sort_keys=True), file=out)
    for p in pend: print("pendiente", json.dumps(p), file=out)
    print(len(pend), "pendientes")
