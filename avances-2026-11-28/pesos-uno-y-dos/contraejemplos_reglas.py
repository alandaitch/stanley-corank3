# Contraejemplos explícitos a reglas de espesores, en geometrías chicas de PG(2,3).
# Regla F (sólo pisos finos): falla si b'<0.  Regla T (todo grueso): falla si sigma != 0.
# Para cada ejemplo se confirma con el MILP y se exhibe una pila mixta verificada.
import random, json
from nucleo import *
from dprima import profile, bprime
from pilas_milp import solve_stack
def sigma(G, n, K):
    t = sum(1 for p in G.pts if G.w[p] == 2)
    s = sum(sum(1 for p in L if G.w[p] == 1)//2 for L in G.lines)
    return t + s - K//2 - (n - K)//2
rng = random.Random(5); found = {"F": None, "T": None}
while not all(found.values()):
    q = 3; P, lines = pg_lines(q); sub = rng.sample(range(len(P)), rng.randint(6, 8))
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    w = {p: rng.choice([1, 2, 2]) for p in sub}; G = G.reweight(w)
    n, K, sec = profile(G); H = n - K
    if n > 15: continue
    bp = bprime(n, K, sec); sg = sigma(G, n, K)
    rule = None
    if bp < 0 and found["F"] is None: rule = "F"
    elif H % 2 == 0 and sg != 0 and found["T"] is None: rule = "T"
    if rule is None: continue
    if rule == "F":
        fl, why = solve_stack(n, K, sec, thick=False, time_limit=60)
    else:
        fl, why = solve_stack(n, K, sec, thick=True, time_limit=60, fixed_tau={h: (1 if h % 2 == 0 else 0) for h in range(H)})
    if fl is not None or why != "infactible": continue
    fm, wm = solve_stack(n, K, sec, thick=True, time_limit=120)
    ok = fm is not None and check_ideal(stack_ideal(fm), target_h(G))[0]
    found[rule] = {"regla": rule, "q": q, "puntos": sorted(sub), "dobles": sorted(p for p in sub if w[p] == 2),
                   "rectas": [sorted(L) for L in G.lines], "n": n, "K": K, "bprima": bp, "sigma": sg,
                   "regla_infactible": True, "pila_mixta": [(int(a), [int(x) for x in c]) for a, c in fm] if ok else None}
    print(json.dumps(found[rule]), flush=True)
