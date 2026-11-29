# Algoritmo V sobre los perfiles del catálogo de 7 a 9 puntos (pesos 1 y 2, recta terminal de masa máxima).
# Cada pila se verifica: ventanas, cierre, pureza y función de Hilbert.
import sys, json, os, time
from collections import Counter
from base import *
from nucleo import target_from_hist
from alg_v import resolver_v
from criterio_v import criterio
a, b = int(sys.argv[1]), int(sys.argv[2])
solo_neg = len(sys.argv) > 3 and sys.argv[3] == "neg"
P = json.load(open(os.path.join(RAIZ, "avances-2026-11-28", "dprima-grueso", "perfiles_9.json")))
P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
if solo_neg:
    P = [o for o in P if o["bp"] < 0]
out = open("exp_v_%d_%d%s.log" % (a, b, "_neg" if solo_neg else ""), "w")
C = Counter(); Cf = Counter()
t0 = time.time()
for o in P[a:b]:
    n, K, sec = o["n"], o["K"], o["sec"]
    fl, info = resolver_v(n, K, sec)
    if fl is None:
        res = "falla"
    else:
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_from_hist(n, list(sec) + [K]))[1] if an else "no anidado"
        Cf[(info[0], len(info[1]))] += 1
    crit = criterio(n, K, sec, (n - K) % 2)
    C[(res if res in ("ok", "falla", "no anidado") else "mal ideal", "b'<0" if o["bp"] < 0 else "b'>=0")] += 1
    if res != "ok":
        print(json.dumps({"n": n, "K": K, "sec": sec, "bp": o["bp"], "res": res, "info": info if fl is None else None}), file=out, flush=True)
print(dict((str(k), v) for k, v in C.items()), "(f, rectas recortadas):", dict((str(k_), v_) for k_, v_ in Cf.items()), "segundos", round(time.time() - t0), file=out, flush=True)
print(dict((str(k), v) for k, v in C.items()), "(f, rectas recortadas):", dict((str(k_), v_) for k_, v_ in Cf.items()), "segundos", round(time.time() - t0))
