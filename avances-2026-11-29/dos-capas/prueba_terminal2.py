# Regla "otra terminal" de `MA` aplicada a los 71 perfiles del catálogo sin pila en exp_v3.log.
# Para cada recta terminal posible prueba el D′ fino de `INF` y el Algoritmo V.
# Verifica cada pila contra h. Escribe prueba_terminal2.log.
import sys, os, json
from collections import Counter
AQUI = os.path.dirname(os.path.abspath(__file__))
from base import *
from nucleo import target_from_hist
from alg_v import resolver_v
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from dprima import dprime_chains, chains_to_floors

def verificado(fl, h):
    if fl is None or any(len(c) < 2 for _, c in fl): return False
    if not all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1)): return False
    return check_ideal(stack_ideal(fl), h)[0]

if __name__ == "__main__":
    P = [json.loads(l) for l in open(os.path.join(AQUI, "exp_v3.log")) if l.startswith('{"n"')]
    out = open(os.path.join(AQUI, "prueba_terminal2.log"), "w"); C = Counter()
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]
        h = target_from_hist(n, list(sec) + [K]); hecho = None
        for K2 in sorted(set(sec), reverse=True):
            if K2 == K: continue
            sec2 = list(sec); sec2.remove(K2); sec2.append(K); sec2.sort(reverse=True)
            sec2 = [w for w in sec2 if w >= 3]
            try:
                ch, why = dprime_chains(n, K2, sec2)
                if ch is not None and verificado(chains_to_floors(n, K2, ch), h): hecho = (K2, "fino"); break
            except Exception: pass
            try:
                fl, info = resolver_v(n, K2, sec2)
                if fl is not None and verificado(fl, h): hecho = (K2, "V"); break
            except Exception: pass
        C["b'<0" if o["bp"] < 0 else "b'>=0"] += 1
        C[("b'<0" if o["bp"] < 0 else "b'>=0") + (": sale con otra terminal" if hecho else ": sigue sin pila")] += 1
        print(json.dumps({"n": n, "K": K, "sec": sec, "bp": o["bp"], "otra_terminal": hecho}), file=out, flush=True)
    print(json.dumps(C, sort_keys=True), file=out); print(json.dumps(C, sort_keys=True))
