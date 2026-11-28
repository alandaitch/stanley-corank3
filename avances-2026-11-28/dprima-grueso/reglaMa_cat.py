# Regla M invertida: mismos g pisos gruesos, pero los finos van abajo y los gruesos arriba.
import sys, json, time
sys.path.insert(0, "../pesos-uno-y-dos")
from pilas_milp import solve_stack
from nucleo import check_ideal, stack_ideal, target_from_hist
from perfiles import sigma
src, a, b, tl = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
P = [o for o in json.load(open(src)) if o["bp"] < 0]
P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
out = open("reglaMa_%d_%d.log" % (a, b), "w")
for o in P[a:b]:
    n, K, sec = o["n"], o["K"], o["sec"]; H = n - K; sg = sigma(n, K, sec)
    g = H//2 if (H % 2 == 1 or sg == 0) else H//2 - 1
    p = [1]*(H - 2*g) + [2]*g
    ft = {}; h = 0
    for t in p: ft[h] = t - 1; h += t
    for x in range(H): ft.setdefault(x, 0)
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=tl, fixed_tau=ft)
    r = why if fl is None else check_ideal(stack_ideal(fl), target_from_hist(n, list(sec) + [K]))[1]
    o.update({"Ma": r, "g": g})
    print(json.dumps(o), file=out, flush=True)
