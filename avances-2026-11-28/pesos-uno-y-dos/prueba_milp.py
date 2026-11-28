import time
from nucleo import *
from dprima import *
from pilas_milp import solve_stack
def run(G, name, thick=True):
    n, K, sec = profile(G)
    t0 = time.time()
    fl, why = solve_stack(n, K, sec, thick=thick, time_limit=120)
    dt = time.time() - t0
    if fl is None:
        print(name, "n=%d K=%d b'=%d" % (n, K, bprime(n, K, sec)), why, "%.1fs" % dt); return
    ok = check_ideal(stack_ideal(fl), target_h(G))
    print(name, "n=%d K=%d b'=%d" % (n, K, bprime(n, K, sec)), ok, "%.1fs" % dt, [(a, c) for a, c in fl][:4])
pts, lines = pg_lines(2)
F = geo_pg_subset(2, list(range(7)))
run(F, "Fano simple")
run(F.reweight({p: 2 for p in range(7)}), "Fano doble")
run(F.reweight({p: 2 if p else 1 for p in range(7)}), "Fano 6 dobles")
run(F.reweight({p: 2 if p else 1 for p in range(7)}), "Fano 6 dobles solo finos", thick=False)
pts3, l3 = pg_lines(3)
P3 = geo_pg_subset(3, list(range(13)))
inf = [p for p in range(13) if pts3[p][0] == 0]
run(P3.reweight({p: 2 if p in inf else 1 for p in range(13)}), "PG3 recta doble")
run(P3.reweight({p: 2 for p in range(13)}), "PG3 doble")
