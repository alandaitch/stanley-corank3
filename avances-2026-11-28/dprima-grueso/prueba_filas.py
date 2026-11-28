import sys, json, time
sys.path.insert(0, "../pesos-uno-y-dos")
from nucleo import check_ideal, stack_ideal, target_from_hist
from filas import *
from perfiles import sigma
src, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
P = [o for o in json.load(open(src)) if o["bp"] < 0]
P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
from collections import Counter
st = Counter()
out = open("filas_M_%d_%d.log" % (a, b), "w")
for o in P[a:b]:
    n, K, sec = o["n"], o["K"], o["sec"]
    taus = patron_M(n, K, sigma(n, K, sec))
    niv, why = resolver(n, K, sec, taus)
    r = why
    if niv is not None:
        fl = pisos(taus, columnas(niv))
        r = check_ideal(stack_ideal(fl), target_from_hist(n, list(sec) + [K]))[1]
        o["pisos"] = fl
    o["filas"] = r; st[r] += 1
    print(json.dumps(o), file=out, flush=True)
print(dict(st))
