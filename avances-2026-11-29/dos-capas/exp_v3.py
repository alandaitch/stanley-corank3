# Cobertura conjunta en el catálogo de 7 a 9 puntos: D′ fino (informe) o Algoritmo V.
# Cada pila se verifica contra h. Recta terminal de masa máxima.
import sys, json, os, time
from collections import Counter
from base import *
from nucleo import target_from_hist
from alg_v import resolver_v
sys.path.insert(0, os.path.join(RAIZ, "avances-2026-11-28", "pesos-uno-y-dos"))
from dprima import dprime_chains, chains_to_floors
P = json.load(open(os.path.join(RAIZ, "avances-2026-11-28", "dprima-grueso", "perfiles_9.json")))
P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
out = open("exp_v3.log", "w")
C = Counter(); t0 = time.time()
def verificado(fl, n, K, sec):
    if fl is None or any(len(c) < 2 for _, c in fl):
        return False
    if not all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1)):
        return False
    return check_ideal(stack_ideal(fl), target_from_hist(n, list(sec) + [K]))[0]
for o in P:
    n, K, sec = o["n"], o["K"], o["sec"]
    fino = False
    try:
        ch, why = dprime_chains(n, K, sec)
        if ch is not None:
            fl = chains_to_floors(n, K, ch)
            fino = verificado(fl, n, K, sec)
    except Exception:
        fino = False
    fl, info = resolver_v(n, K, sec)
    grueso = verificado(fl, n, K, sec) if fl is not None else False
    C[("fino" if fino else "-", "V" if grueso else "-", "b'<0" if o["bp"] < 0 else "b'>=0")] += 1
    if not fino and not grueso:
        print(json.dumps({"n": n, "K": K, "sec": sec, "bp": o["bp"], "inst": o["inst"]}), file=out, flush=True)
print(dict((str(k), v) for k, v in sorted(C.items())), "segundos", round(time.time() - t0), file=out, flush=True)
for k, v in sorted(C.items()):
    print(k, v)
