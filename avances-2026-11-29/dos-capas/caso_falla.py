# Caso sin sistema de ladrillos en el patrón invertido: mira otros patrones y el MILP.
import sys, json, time
from base import *
from ladrillos import resolver, armar, disponer
from milp2 import solve_stack
o = [json.loads(l) for l in open(sys.argv[1]) if '"infactible"' in l][int(sys.argv[2]) if len(sys.argv) > 2 else 0]
q = o["q"]; pts = o["pts"]; w = dict(zip(pts, o["w"]))
P, lines_all = pg_lines(q)
lines = [frozenset(x) for x in restrict(pts, lines_all)]
L0 = frozenset(o["L0"])
n, K, sec = perfil(lines, w, L0)
f, g = o["f"], o["g"]
print("n", n, "K", K, "f", f, "g", g, "sec", sec)
print("unidades", [p for p in pts if w[p] == 1], "L0", sorted(L0))
print("rectas", [sorted(L) for L in lines if len(L) > 2])
hh = target_h(Geo(pts, lines, w))
for nombre, taus in (("inv", [2]*g + [1]*f), ("dc", [1]*f + [2]*g)):
    k = len(taus)
    tabla, why = resolver(n, K, sec, taus, nacimientos=tuple(range(1, k + 1)), tl=60)
    print(nombre, "ladrillos:", why)
if len(sys.argv) > 3:
    t0 = time.time()
    fl, why = solve_stack(n, K, sec, thick=True, time_limit=int(sys.argv[3]), fixed_tau=patron_tau([2]*g + [1]*f))
    print("MILP inv:", why, round(time.time() - t0))
    if fl:
        fl = [(int(a), [int(x) for x in comp]) for a, comp in fl]
        print(check_ideal(stack_ideal(fl), hh)[1])
        for t, comp in fl:
            print("  ", t, comp)
