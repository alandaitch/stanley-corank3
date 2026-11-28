# Regla M sobre perfiles únicos del catálogo con b' < 0. MILP del autor anterior (sólo lectura).
import sys, json, time, random
sys.path.insert(0, "../pesos-uno-y-dos")
from pilas_milp import solve_stack
from nucleo import check_ideal, stack_ideal, target_from_hist
from perfiles import sigma

def regla_M(n, K, sec, tl=120):
    H = n - K; sg = sigma(n, K, sec)
    g = H//2 if (H % 2 == 1 or sg == 0) else H//2 - 1
    ft = {h: 0 for h in range(H)}
    for i in range(g): ft[2*i] = 1
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=tl, fixed_tau=ft)
    if fl is None: return why, None, g
    ok = check_ideal(stack_ideal(fl), target_from_hist(n, list(sec) + [K]))[1]
    return ok, fl, g

if __name__ == "__main__":
    src, a, b, tl = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    P = [o for o in json.load(open(src)) if o["bp"] < 0]
    P.sort(key=lambda o: (o["n"], o["K"], o["sec"]))
    out = open("reglaM_%d_%d.log" % (a, b), "w")
    for o in P[a:b]:
        t = time.time()
        r, fl, g = regla_M(o["n"], o["K"], o["sec"], tl)
        o.update({"M": r, "g": g, "seg": round(time.time()-t, 1), "pisos": fl and [(int(x), [int(y) for y in c]) for x, c in fl]})
        print(json.dumps(o), file=out, flush=True)
