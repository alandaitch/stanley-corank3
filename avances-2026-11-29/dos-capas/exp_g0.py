# Algoritmo V con todas las unidades en la recta terminal (caso sigma = 0, pila toda gruesa, f = 0).
# Subconjuntos al azar de PG(2,q). L0 es una recta de masa máxima que contiene todas las unidades.
# Controla también la desigualdad (V-b) de la Proposición V1.1. Cada pila se verifica contra h.
import sys, json, random, time
from collections import Counter
from math import comb
from base import *
from alg_v import algoritmo_v, Falla
semilla, cuantos, mmin, mmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(semilla)
out = open("exp_g0_%d.log" % semilla, "w")
C = Counter(); Vb = Counter(); t00 = time.time(); c = 0; intentos = 0
while c < cuantos and intentos < 200000:
    intentos += 1
    q = rng.choice([5, 7, 7, 11, 11]); P, _ = pg_lines(q)
    m = rng.randint(mmin, min(len(P), mmax)); pts, lines = sub_pg(q, m, rng)
    L0 = max(lines, key=len)
    u0 = rng.randint(1, len(L0))
    U = set(rng.sample(sorted(L0), u0))
    w = {p: (1 if p in U else 2) for p in pts}
    masa = lambda L: sum(w[p] for p in L)
    if masa(L0) < max(masa(L) for L in lines):
        continue
    n, K, sec = perfil(lines, w, L0)
    H = n - K
    if H < 4:
        continue
    c += 1
    g = H//2
    p = [x//2 for x in sec if x >= 4]
    Jf = max([x - 2 for x in p], default=0)
    bv = (K//2)*g + comb(g, 2) - sum(comb(x, 2) - 1 for x in p)
    Vb["(V-b) vale" if (Jf == 0 or bv >= g//2 + comb(Jf, 2) + Jf - 1) else "(V-b) falla"] += 1
    t0 = time.time()
    try:
        fl = algoritmo_v(n, K, sec, 0)
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_h(Geo(pts, lines, w)))[1] if an else "no anidado"
    except Falla as e:
        res = "falla: %s" % e
    a0 = len(L0) - u0
    C[(res if res == "ok" else res[:40], "a0<=1" if a0 <= 1 else "a0>=2")] += 1
    print(json.dumps({"q": q, "m": m, "n": n, "K": K, "u0": u0, "a0": a0, "x": g, "Jf": Jf, "bv": bv, "res": res,
                      "t": round(time.time() - t0, 1), "pts": sorted(pts) if res != "ok" else None,
                      "unidades": sorted(U) if res != "ok" else None}), file=out, flush=True)
print(dict((str(k_), v) for k_, v in C.items()), dict(Vb), "segundos", round(time.time() - t00), file=out, flush=True)
print(dict((str(k_), v) for k_, v in C.items()), dict(Vb), "segundos", round(time.time() - t00))
