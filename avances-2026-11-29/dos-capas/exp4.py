# Experimento 4: patrón invertido (gruesos abajo, un fino por unidad exterior arriba).
# Compara con el patrón de dos capas. MILP, toda recta terminal.
import sys, json, random, time
from base import *
from pilas_milp import solve_stack
semilla, cuantos, tl, nmax = [int(x) for x in sys.argv[1:5]]
rng = random.Random(semilla)
out = open("exp4_%d.log" % semilla, "w")
cats = {m: catalogo(m) for m in (6, 7, 8)}
vistos = {}
from collections import Counter
C = Counter()
c = 0
while c < cuantos:
    m = rng.choice([6, 7, 7, 8])
    lines = rng.choice(cats[m])
    w = {p: rng.choice([1, 2]) for p in range(m)}
    n = sum(w.values())
    if n > nmax or all(v == 1 for v in w.values()) or all(v == 2 for v in w.values()):
        continue
    c += 1
    hh = target_h(Geo(range(m), lines, w))
    for L0 in lines:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in range(m) if w[p] == 1 and p not in L0)
        g = sum(1 for p in range(m) if w[p] == 2 and p not in L0)
        if f == 0 or g == 0:
            continue
        key = (n, K, tuple(sec), f)
        if key not in vistos:
            fl, why = solve_stack(n, K, sec, thick=True, time_limit=tl, fixed_tau=patron_tau([2]*g + [1]*f))
            if fl is not None:
                fl = [(int(a), [int(x) for x in comp]) for a, comp in fl]
                why = check_ideal(stack_ideal(fl), hh)[1]
            vistos[key] = why
            C[why] += 1
            if why != "ok":
                print(json.dumps({"m": m, "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in range(m)],
                                  "L0": sorted(L0), "n": n, "K": K, "sec": sec, "f": f, "g": g, "res": why}), file=out, flush=True)
print(dict(C), file=out, flush=True)
print(dict(C))
