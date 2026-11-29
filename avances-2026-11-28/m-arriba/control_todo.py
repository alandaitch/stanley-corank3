# Todos los perfiles del catálogo de 4 a 9 puntos con pesos 1 y 2 (también b' >= 0).
# Método 0: D' fino sobre las masas (pila toda fina). Después los métodos de control_final.py.
# Cada pila se verifica contra h.
import sys, json, pickle
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso"); sys.path.insert(0, "../..")
from nucleo import Geo, check_ideal, stack_ideal, target_from_hist
from perfiles import lineas
from haz import dprima_filas, pisos_finos
from control_final import resolver
from collections import Counter

def pila_fina(n, K, sec):
    k = n - K
    free = list(range(1, k)) + [k] * K
    ch, why = dprima_filas(k, [m - 1 for m in sec], free)
    if ch is None: return None
    pf, why = pisos_finos(n, k, ch, [])
    if pf is None: return None
    pisos = [(1, [w for w, t, i in piso]) for piso in pf]
    if any(len(c) < 2 for _, c in pisos): return None
    return pisos

if __name__ == "__main__":
    P = json.load(open("../dprima-grueso/perfiles_9.json"))
    cat = pickle.load(open("../../catalog3_9.pkl", "rb")); st = Counter(); pend = []
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]
        clase = "b'<0" if o["bp"] < 0 else "b'>=0"
        st[clase] += 1
        h = target_from_hist(n, list(sec) + [K])
        pisos = pila_fina(n, K, sec) if o["bp"] >= 0 else None
        if pisos is not None and check_ideal(stack_ideal(pisos), h)[0]:
            st[clase + ": fina"] += 1; continue
        m, gi, bits = o["ej"]; Ls = lineas(m, cat[m][gi])
        w = {p: 1 + ((bits >> p) & 1) for p in range(m)}
        G = Geo(range(m), [set(x) for x in Ls], w)
        try: metodo, pisos = resolver(n, K, sec, G)
        except Exception as e: metodo, pisos = None, None
        st["%s: %s" % (clase, metodo or "falla")] += 1
        if metodo is None: pend.append((n, K, sec, o["bp"]))
    print(json.dumps(st, sort_keys=True)); out = open("control_todo.log", "w"); print(json.dumps(st, sort_keys=True), file=out)
    for p in pend: print("pendiente", json.dumps(p), file=out)
    print(len(pend), "pendientes"); 
    for p in pend[:8]: print(p)
