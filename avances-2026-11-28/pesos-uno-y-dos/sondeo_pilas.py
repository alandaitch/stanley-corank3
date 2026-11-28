# Sondeo de pilas de escaleras (finas y mixtas) en geometrías auténticas con pesos 1 y 2.
# Para cada caso: b', criterio C6, D' voraz, pila fina exacta (si b'>=0), pila mixta exacta.
# Toda pila hallada se verifica con el ideal completo contra el vector por la fórmula.
import random, sys, time, json
from math import comb
from nucleo import *
from dprima import *
from pilas_milp import solve_stack
seed = int(sys.argv[1]); N = int(sys.argv[2]); nmax = int(sys.argv[3])
rng = random.Random(seed)
seen = set()
out = open("sondeo_pilas_%d.log" % seed, "w")
def log(*a):
    print(*a, file=out, flush=True)
cnt = 0
while cnt < N:
    kind = rng.choice(["pg3", "pg5", "pg7", "abs"])
    if kind == "abs":
        npts = rng.randint(7, 14)
        blocks = [rng.choice([3, 3, 4, 4, 5]) for _ in range(rng.randint(2, 8))]
        try:
            G = random_linear_space(npts, blocks, rng)
        except AssertionError:
            continue
    else:
        q = int(kind[2])
        pts, lines = pg_lines(q)
        m = rng.randint(7, min(len(pts), 15))
        sub = rng.sample(range(len(pts)), m)
        try:
            G = geo_pg_subset(q, sub)
        except AssertionError:
            continue
    frac = rng.random()
    w = {p: (2 if rng.random() < frac else 1) for p in G.pts}
    t = sum(1 for p in G.pts if w[p] == 2)
    if t < 4 or t == len(G.pts):   # hasta tres dobles y todos dobles ya están resueltos
        continue
    G = G.reweight(w)
    n, K, sec = profile(G)
    if n > nmax:
        continue
    key = (n, K, tuple(sorted(sec)))
    if key in seen:
        continue
    seen.add(key)
    k = n - K
    J = max([x-2 for x in sec], default=0)
    bp = bprime(n, K, sec)
    c6 = J < k and bp >= k//2 + comb(J, 2) + J - 1
    fl, why = dprime_floors(n, K, sec)
    dok = fl is not None and check_ideal(stack_ideal(fl), target_h(G))[0]
    res = {"n": n, "K": K, "sec": sorted(sec, reverse=True), "t": t, "bp": bp, "C6": c6, "Dp": dok}
    hv = target_h(G)
    if not dok:
        if bp >= 0:
            t0 = time.time()
            f2, w2 = solve_stack(n, K, sec, thick=False, time_limit=60)
            res["fina"] = w2 if f2 is None else check_ideal(stack_ideal(f2), hv)[1]
            res["tf"] = round(time.time()-t0, 1)
        t0 = time.time()
        f3, w3 = solve_stack(n, K, sec, thick=True, time_limit=90)
        res["mixta"] = w3 if f3 is None else check_ideal(stack_ideal(f3), hv)[1]
        res["tm"] = round(time.time()-t0, 1)
        if f3 is not None:
            res["pisos"] = [(int(a), [int(x) for x in c]) for a, c in f3]
    log(json.dumps(res))
    cnt += 1
