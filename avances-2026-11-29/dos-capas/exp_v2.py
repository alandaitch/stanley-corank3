# Algoritmo V a mayor escala: subconjuntos al azar de PG(2,q) con pesos 1 y 2.
# Recta terminal de masa máxima. Sin programa entero grande: D′ a medias, marcas y bolsillos.
# Cada pila se verifica contra h calculado desde la geometría.
import sys, json, random, time
from collections import Counter
from math import comb
from base import *
from alg_v import resolver_v
from criterio_v import criterio
semilla, cuantos, mmin, mmax, pdoble = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
rng = random.Random(semilla)
out = open("exp_v2_%d.log" % semilla, "w")
C = Counter(); t00 = time.time(); c = 0
while c < cuantos:
    q = rng.choice([5, 7, 7, 11]); P, _ = pg_lines(q)
    m = rng.randint(mmin, min(len(P), mmax)); pts, lines = sub_pg(q, m, rng)
    w = {p: (2 if rng.random() < pdoble else 1) for p in pts}
    masa = lambda L: sum(w[p] for p in L)
    L0 = max(lines, key=masa)
    n, K, sec = perfil(lines, w, L0)
    k = n - K
    bp = K*k + comb(k, 2) - sum(comb(x, 2) - 1 for x in sec)
    c += 1
    t0 = time.time()
    fl, info = resolver_v(n, K, sec)
    if fl is None:
        res = "falla"
    else:
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_h(Geo(pts, lines, w)))[1] if an else "no anidado"
    crit = criterio(n, K, sec, k % 2)
    C[(res if res in ("ok", "falla", "no anidado") else "mal ideal", "b'<0" if bp < 0 else "b'>=0")] += 1
    print(json.dumps({"q": q, "m": m, "n": n, "K": K, "bp": bp, "dobles": sum(1 for p in pts if w[p] == 2), "res": res,
                      "f": list(info) if fl is not None else None, "motivo": info if fl is None else None,
                      "criterio": crit, "t": round(time.time() - t0, 1),
                      "pts": sorted(pts) if res != "ok" else None, "w": [w[p] for p in sorted(pts)] if res != "ok" else None}), file=out, flush=True)
print(dict((str(k_), v) for k_, v in C.items()), "segundos", round(time.time() - t00), file=out, flush=True)
print(dict((str(k_), v) for k_, v in C.items()), "segundos", round(time.time() - t00))
