# Regla M (máximo grosor): g = floor(H/2) pisos gruesos al fondo, salvo H par con sigma != 0,
# donde g = H/2 - 1. Los pisos finos restantes van arriba. Se decide con el MILP y se verifica contra h.
import random, sys, json
from nucleo import *
from dprima import profile, bprime
from pilas_milp import solve_stack
def sigma(G, n, K):
    t = sum(1 for p in G.pts if G.w[p] == 2)
    s = sum(sum(1 for p in L if G.w[p] == 1)//2 for L in G.lines)
    return t + s - K//2 - (n - K)//2
seed, N, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); seen = set(); out = open("regla_M_%d.log" % seed, "w"); c = 0
while c < N:
    q = rng.choice([2, 3, 3, 5]); P, lines = pg_lines(q)
    m = rng.randint(6, min(len(P), 11)); sub = rng.sample(range(len(P)), m)
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    mode = rng.choice(["mix", "mix", "uno"])
    w = {p: (1 if mode == "uno" else rng.choice([1, 2, 2])) for p in sub}; G = G.reweight(w)
    n, K, sec = profile(G)
    if n > nmax: continue
    key = (n, K, tuple(sorted(sec)), mode)
    if key in seen: continue
    seen.add(key); H = n - K; sg = sigma(G, n, K)
    g = H // 2 if (H % 2 == 1 or sg == 0) else H // 2 - 1
    ft = {h: 0 for h in range(H)}
    for i in range(g): ft[2*i] = 1
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=90, fixed_tau=ft)
    res = {"modo": mode, "n": n, "K": K, "H": H, "bp": bprime(n, K, sec), "sigma": sg, "g": g,
           "M": why if fl is None else check_ideal(stack_ideal(fl), target_h(G))[1]}
    if fl is not None: res["pisos"] = [(int(a), [int(x) for x in cc]) for a, cc in fl]
    if fl is None and why == "infactible":
        res["geo"] = {"q": q, "puntos": sorted(sub), "dobles": sorted(p for p in sub if w[p] == 2)}
    print(json.dumps(res), file=out, flush=True); c += 1
