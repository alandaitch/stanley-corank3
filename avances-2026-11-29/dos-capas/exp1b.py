# Experimento 1b: patrón de dos capas en el catálogo de 7 a 9 puntos, masa acotada.
# Para cada recta terminal L0 decide con el MILP si existe la pila (un fino por unidad exterior, abajo).
import sys, json, random, time
from base import *
from pilas_milp import solve_stack
semilla, cuantos, tl, nmin, nmax = [int(x) for x in sys.argv[1:6]]
rng = random.Random(semilla)
out = open("exp1b_%d.log" % semilla, "w")
vistos = {}
c = 0
cats = {m: catalogo(m) for m in (7, 8, 9)}
while c < cuantos:
    m = rng.choice([7, 8, 8, 9, 9, 9])
    lines = rng.choice(cats[m])
    w = {p: rng.choice([1, 2]) for p in range(m)}
    n = sum(w.values())
    if n > nmax or n < nmin or all(v == 1 for v in w.values()) or all(v == 2 for v in w.values()):
        continue
    c += 1
    res = []
    hh = target_h(Geo(range(m), lines, w))
    for L0 in lines:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in range(m) if w[p] == 1 and p not in L0)
        g = sum(1 for p in range(m) if w[p] == 2 and p not in L0)
        if f + g == 0:
            continue
        key = (n, K, tuple(sec), f)
        if key not in vistos:
            t0 = time.time()
            fl, why = solve_stack(n, K, sec, thick=True, time_limit=tl, fixed_tau=patron_tau([1]*f + [2]*g))
            if fl is not None:
                fl = [(int(a), [int(x) for x in comp]) for a, comp in fl]
                why = check_ideal(stack_ideal(fl), hh)[1]
            vistos[key] = (why, fl, round(time.time() - t0, 1))
        why, fl, dt = vistos[key]
        res.append({"L0": sorted(L0), "K": K, "f": f, "g": g, "res": why, "pisos": fl, "t": dt})
    Kmax = max(r["K"] for r in res)
    print(json.dumps({"m": m, "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in range(m)],
                      "n": n, "Kmax": Kmax, "res": res}), file=out, flush=True)
