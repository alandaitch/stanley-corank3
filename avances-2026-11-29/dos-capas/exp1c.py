# Experimento 1c: patrón de dos capas en subconjuntos de PG(2,q) y catálogo de 9 puntos.
# Rectas terminales: una de masa máxima y otras dos al azar. MILP con tiempo acotado.
import sys, json, random, time
from base import *
from pilas_milp import solve_stack
semilla, cuantos, tl, nmin, nmax = [int(x) for x in sys.argv[1:6]]
rng = random.Random(semilla)
out = open("exp1c_%d.log" % semilla, "w")
vistos = {}
c = 0
cat9 = catalogo(9)
while c < cuantos:
    if rng.random() < 0.4:
        m = 9; lines = rng.choice(cat9); pts = list(range(9))
    else:
        q = rng.choice([3, 5]); m = rng.randint(9, 12)
        pts, lines = sub_pg(q, m, rng)
    w = {p: rng.choice([1, 2]) for p in pts}
    n = sum(w.values())
    if n > nmax or n < nmin or all(v == 1 for v in w.values()) or all(v == 2 for v in w.values()):
        continue
    c += 1
    res = []
    hh = target_h(Geo(pts, lines, w))
    masa = lambda L: sum(w[p] for p in L)
    Kmax = max(masa(L) for L in lines)
    cand = [max(lines, key=masa)] + rng.sample(lines, min(2, len(lines)))
    for L0 in cand:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in pts if w[p] == 1 and p not in L0)
        g = sum(1 for p in pts if w[p] == 2 and p not in L0)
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
    print(json.dumps({"m": m, "pts": sorted(pts), "rectas": [sorted(L) for L in lines if len(L) > 2], "w": [w[p] for p in sorted(pts)],
                      "n": n, "Kmax": Kmax, "res": res}), file=out, flush=True)
