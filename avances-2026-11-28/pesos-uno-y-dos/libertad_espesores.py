# Tarea 1: libertad real de los espesores en geometrías chicas con b'<0.
# Para cada perfil prueba patrones: m2 pisos gruesos al fondo (prefijo) o arriba (sufijo).
# Registra qué m2 son factibles. Cada pila hallada se verifica contra h.
import random, sys, json, time
from nucleo import *
from dprima import profile, bprime
from pilas_milp import solve_stack
seed, N, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed); seen = set(); out = open("libertad_%d.log" % seed, "w")
def pattern(H, m2, where):
    ft = {h: 0 for h in range(H)}
    if where == "fondo":
        for i in range(m2): ft[2*i] = 1
    else:
        top = H - 2*m2
        for i in range(m2): ft[top + 2*i] = 1
    return ft
cnt = 0
while cnt < N:
    q = rng.choice([2, 3, 3, 5]); P, lines = pg_lines(q)
    m = rng.randint(6, min(len(P), 10)); sub = rng.sample(range(len(P)), m)
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    w = {p: rng.choice([1, 2, 2]) for p in sub}; G = G.reweight(w)
    n, K, sec = profile(G); bp = bprime(n, K, sec)
    if bp >= 0 or n > nmax: continue
    key = (n, K, tuple(sorted(sec)))
    if key in seen: continue
    seen.add(key); hv = target_h(G); H = n - K
    res = {"n": n, "K": K, "sec": sorted(sec, reverse=True), "bp": bp, "t": sum(1 for p in sub if w[p] == 2)}
    for where in ("fondo", "arriba"):
        feas = []
        for m2 in range(0, H // 2 + 1):
            fl, why = solve_stack(n, K, sec, thick=True, time_limit=30, fixed_tau=pattern(H, m2, where))
            if fl is not None:
                ok = check_ideal(stack_ideal(fl), hv)[0]
                feas.append(m2 if ok else "ERR%d" % m2)
            elif why == "tiempo":
                feas.append("?%d" % m2)
        res[where] = feas
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=60)
    res["libre"] = why if fl is None else [int(a) for a, c in fl]
    print(json.dumps(res), file=out, flush=True); cnt += 1
