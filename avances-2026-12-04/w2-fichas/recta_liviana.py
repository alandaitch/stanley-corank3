# Regimen de recta liviana: todos los puntos de L pesan menos que todo punto de R.
# (1) Sondeo: en la geometria gp5 4, busca pila (P1) en 1 eje con el buscador exhaustivo de otra IA.
# (2) Teorema LU: si todas las posiciones estan presentes y todos los puntos de L pesan lo mismo,
#     la pila "ladrillos en orden inverso de borrado, despues arena" cumple el Lema 4 para todo orden sigma.
# Uso: python3 recta_liviana.py sondeo SEMILLA CANTIDAD GMAX     |     python3 recta_liviana.py lu SEMILLA CANTIDAD
import random, sys, os, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo, check_1axis, full_check_1axis
from gp5_4_ag_buscar import search

def pila_lu(geo, a, sigma):
    """Etapa s: clases con ficha en orden inverso de borrado (la que muere, ultima); despues las clases sin ficha."""
    Q = set(geo.points); stages = []; R = set(geo.R)
    for s, q in enumerate(sigma):
        cl = geo.classes(Q, q)
        con = {}; sin = []
        for c in cl:
            t = [x for x in c if x in R]
            if t: con[t[0]] = c
            else: sin.append(c)
        orden = [con[x] for x in reversed(sigma[s + 1:]) if x in con]
        stages.append((q, orden + sorted(sin, key=lambda c: sorted(c))))
        Q.discard(q)
    return stages

if __name__ == "__main__":
    modo = sys.argv[1]; seed = int(sys.argv[2]); cnt = int(sys.argv[3])
    rng = random.Random(seed)
    if modo == "sondeo":
        gmax = int(sys.argv[4]); con = sin = 0; t0 = time.time()
        for it in range(cnt):
            pres = set(x for x in ["A", "B", "C", "h1", "h2", "h3", "h4"] if rng.random() < 0.8) | {rng.choice("ABC")}
            g = Geo(pres, rng.randint(0, 2))
            if len(g.L) < 2: continue
            a = {r: rng.randint(gmax + 1, gmax + 7) for r in g.R}
            for u in g.L: a[u] = rng.randint(1, gmax)
            r = search(g, a)
            if r: con += 1
            else: sin += 1; print("  SIN pila (P1):", sorted(pres), a, flush=True)
        print("sondeo recta liviana (pesos de L en 1..%d, de R en %d..%d): con pila %d, sin pila %d  (%.0f s)" % (gmax, gmax + 1, gmax + 7, con, sin, time.time() - t0))
    else:
        ok = mal = gam = neg = negt = 0
        for it in range(cnt):
            nfree = rng.randint(0, 3)
            g = Geo({"A", "B", "C", "h1", "h2", "h3", "h4"}, nfree)
            peso = rng.randint(1, 6)
            a = {r: rng.randint(1, 6) for r in g.R}
            for u in g.L: a[u] = peso
            sigma = list(g.R); rng.shuffle(sigma)
            st = pila_lu(g, a, sigma)
            r, msg = check_1axis(g, a, st)
            if not r: mal += 1; print("FALLA", a, sigma, msg); continue
            ok += 1
            if sum(a.values()) <= 60:
                r2, m2 = full_check_1axis(g, a, st)
                if r2: gam += 1
                else: mal += 1; print("FALLA Gamma", a, sigma, m2)
            b = dict(a); u = rng.choice(g.L); b[u] = peso + rng.randint(3, 9); negt += 1     # control negativo: un punto de L distinto
            if not check_1axis(g, b, pila_lu(g, b, sigma))[0]: neg += 1
        print("Teorema LU: pilas correctas %d, fallas %d, Gamma completo correcto %d; control negativo: %d fallan de %d" % (ok, mal, gam, neg, negt))
