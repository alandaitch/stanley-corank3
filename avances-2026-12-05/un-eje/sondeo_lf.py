# Sondeo: en puntos al azar de una camara de gp5 175 con "algun anfitrion pesa mas que el tercer punto de R",
# cuenta cuantos tienen pila de recta fija (OM) y cuantos tienen pila LF con |P| = 1, 2.
# Uso: python3 sondeo_lf.py ORDEN CANTIDAD SEMILLA
import sys, time, random, itertools
import uneje_lib as U

def muestra(g, o, rng, maxw=60):
    wR = sorted([rng.randint(1, maxw) for _ in g.R], reverse=True)
    a = {o[i]: wR[i] for i in range(len(o))}
    while True:
        for u in g.L: a[u] = rng.randint(1, 2 * wR[0])
        if any(a[u] > wR[2] for u in g.L): return a

if __name__ == "__main__":
    orden, cant, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    g, pos, nfree = U.geo(175); o = [g.R[int(c)] for c in orden]; rng = random.Random(sem)
    todas = [list(s) for s in itertools.permutations(g.R)]
    cnt = {"OM": 0, "LF1": 0, "LF2": 0, "nada": 0}; t0 = time.time()
    for n in range(cant):
        a = muestra(g, o, rng)
        if U.RF.buscar_omega(g, a, iteraciones=600, rng=rng, sigmas=todas) is not None: cnt["OM"] += 1; continue
        hall = None
        for p in (1, 2):
            for P in itertools.permutations(sorted(g.L, key=lambda u: -a[u]), p):
                hall = U.buscar_LF(g, a, P, todas, rng, iteraciones=300)
                if hall: break
            if hall:
                ok, msg = U.chequear(g, a, hall[0], hall[1]); assert ok, msg
                cnt["LF%d" % p] += 1; break
        if not hall:
            cnt["nada"] += 1; print("nada:", {k: v for k, v in a.items()}, flush=True)
        print(n, cnt, "%.0f s" % (time.time() - t0), flush=True)
