# Experimento 8: patrón invertido (gruesos abajo, un fino por unidad exterior arriba) a mayor escala.
# Sistemas de ladrillos con nacimientos (ILP chico). Subconjuntos de PG(2,q). Verifica cada pila contra h.
# Rectas terminales: la de masa máxima y otras tres al azar.
import sys, json, random, time
from base import *
from ladrillos import resolver, armar, disponer
from collections import Counter
semilla, cuantos, nmin, nmax, patron = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
mmax = int(sys.argv[6]) if len(sys.argv) > 6 else 16
rng = random.Random(semilla)
out = open("exp8_%s_%d.log" % (patron, semilla), "w")
C = Counter(); vistos = set(); c = 0
t00 = time.time()
while c < cuantos:
    q = rng.choice([3, 5, 5, 7]); P, _ = pg_lines(q)
    m = rng.randint(9, min(len(P), mmax)); pts, lines = sub_pg(q, m, rng)
    w = {p: rng.choice([1, 2]) for p in pts}
    n = sum(w.values())
    if n > nmax or n < nmin:
        continue
    c += 1
    hh = target_h(Geo(pts, lines, w))
    masa = lambda L: sum(w[p] for p in L)
    cand = [max(lines, key=masa)] + rng.sample(lines, min(3, len(lines)))
    for L0 in cand:
        n, K, sec = perfil(lines, w, L0)
        f = sum(1 for p in pts if w[p] == 1 and p not in L0)
        g = sum(1 for p in pts if w[p] == 2 and p not in L0)
        if f + g == 0:
            continue
        taus = [1]*f + [2]*g if patron == "dc" else [2]*g + [1]*f
        key = (n, K, tuple(sec), tuple(taus))
        if key in vistos:
            continue
        vistos.add(key)
        k = len(taus)
        t0 = time.time()
        tabla, why = resolver(n, K, sec, taus, nacimientos=tuple(range(1, k + 1)), tl=60)
        if tabla is not None:
            try:
                fl = disponer(n, K, taus, armar(tabla))
                if any(len(comp) < 2 for _, comp in fl):
                    why = "piso de una parte"
                elif not all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1)):
                    why = "no anidado"
                else:
                    why = check_ideal(stack_ideal(fl), hh)[1]
            except AssertionError as e:
                why = "armado: %s" % (e,)
        C[why if why in ("ok", "infactible", "tiempo") else "otro:" + why[:30]] += 1
        print(json.dumps({"q": q, "pts": sorted(pts), "w": [w[p] for p in sorted(pts)], "L0": sorted(L0), "n": n, "K": K,
                          "f": f, "g": g, "res": why, "t": round(time.time() - t0, 1)}), file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t00), file=out, flush=True)
print(patron, dict(C))
