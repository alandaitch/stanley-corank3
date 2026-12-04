# Mapa del caso de TRES puntos de L con peso distinto de 1 (el resto de L pesa 1), en la geometria gp5 4.
# Para cada instancia prueba, en orden:
#   (a) pila (P1) en 1 eje, con el buscador exhaustivo de otra IA;
#   (b) certificado W1 sobre H2: pelar uno de los tres por el eje x; los otros dos son primera y ultima clase;
#       condicion exacta: para cada etapa s hay una suma prefija M de rayos del pelado con C_s <= M <= C_s + f_s;
#   (c) Teorema RP.
# Informa cuantas instancias no tienen ninguno de los tres. Uso: python3 tres_intermedios.py SEMILLA CANTIDAD MAXR MAXL
import random, sys, os, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo, full_check_3axis
from gp5_4_ag_buscar import search

def w1_sobre_h2(g, a, tres, rng=None):
    """Devuelve (pelado, h1, h2, sigma, orden de rayos) si existe; si no, None. Solo usa las cuentas de pared."""
    R = list(g.R); setR = set(R); aR = sum(a[r] for r in R)
    for p in tres:
        h = [u for u in tres if u != p]
        rayos = [c for c in g.classes(set(g.points), p) if c <= setR]
        for h1, h2 in ((h[0], h[1]), (h[1], h[0])):
            for r1 in R:
                sigma = [r1] + sorted([r for r in R if r != r1], key=lambda r: -a[r])
                # f_s = a(h1) + ficha sobre h1 en la etapa s
                f = []; Q = set(g.points) - {p}
                for q in sigma:
                    c1 = [c for c in g.classes(Q, q) if h1 in c][0]
                    f.append(sum(a[x] for x in c1)); Q.discard(q)
                C = list(itertools.accumulate(a[q] for q in sigma))
                for ro in itertools.permutations(rayos):
                    M = list(itertools.accumulate(sum(a[x] for x in c) for c in ro))
                    if all(any(C[s] <= m <= C[s] + f[s] for m in M) for s in range(len(sigma))):
                        return p, h1, h2, sigma, ro
    return None

def etapas_w1(g, a, cert):
    p, h1, h2, sigma, ro = cert
    setR = set(g.R); Q = set(g.points)
    cl = g.classes(Q, p); Lc = [c for c in cl if not (c <= setR)]
    et = [(p, 0, (2, 1), list(ro) + Lc)]; Q.discard(p)
    for q in sigma:
        cl = g.classes(Q, q)
        c1 = [c for c in cl if h1 in c]; c2 = [c for c in cl if h2 in c]
        medio = [c for c in cl if h1 not in c and h2 not in c]
        et.append((q, 1, (2, 0), c1 + medio + c2)); Q.discard(q)
    return et

if __name__ == "__main__":
    seed, cnt, maxr, maxl = map(int, sys.argv[1:5])
    rng = random.Random(seed)
    g = Geo({"A", "B", "C", "h1", "h2", "h3", "h4"}, 0)
    res = {"P1": 0, "W1": 0, "RP": 0, "nada": 0}; chequeados = 0; malos = 0; ejemplos = []; t0 = time.time()
    for it in range(cnt):
        a = {r: rng.randint(1, maxr) for r in g.R}
        for u in g.L: a[u] = 1
        modo = rng.choice(["ABC", "azar"])
        tres = ["A", "B", "C"] if modo == "ABC" else rng.sample(g.L, 3)
        for u in tres: a[u] = rng.randint(2, maxl)
        aR = sum(a[r] for r in g.R); mx = max(a[r] for r in g.R)
        if search(g, a): res["P1"] += 1; continue
        c = w1_sobre_h2(g, a, tres)
        if c is not None:
            res["W1"] += 1
            if sum(a.values()) <= 64:
                ok, msg = full_check_3axis(g, a, etapas_w1(g, a, c)); chequeados += 1
                if not ok: malos += 1; print("CERTIFICADO W1 MALO", a, c[:4], msg)
            continue
        if sum(1 for u in g.L if a[u] < aR - mx) <= 1: res["RP"] += 1; continue
        res["nada"] += 1
        if len(ejemplos) < 8: ejemplos.append((modo, tres, {x: a[x] for x in list(g.R) + tres}))
    print("tres puntos de L con peso distinto de 1 (R en 1..%d, los tres en 2..%d): %s; certificados W1 chequeados con Gamma %d, malos %d  (%.0f s)" % (maxr, maxl, res, chequeados, malos, time.time() - t0))
    for e in ejemplos: print("   sin (P1), sin W1 sobre H2 y sin RP:", e)
