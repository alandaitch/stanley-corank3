# Analiza la regla "ficha_dec" por eleccion de r_1 y desempate. Uso: python3 gp_ag_cand2.py SEMILLA CANTIDAD KMAX
import random, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from gp_ag_candidatas import pila, CLAVES, GeoGen, config_al_azar, check_1axis
seed, cnt, kmax = map(int, sys.argv[1:4]); rng = random.Random(seed)
st = {"todas_r1": 0, "r1_max": 0, "r1_min": 0, "alguna": 0, "ninguna": 0}; malos = []
for it in range(cnt):
    k = rng.randint(4, kmax)
    g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))
    G = rng.choice([2, 3, 4, 6, 10]); mu = G + 1
    a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
    for u in g.L: a[u] = rng.randint(1, G)
    for clave in ["ficha_dec"]:
        oks = {}
        for r1 in g.R:
            resto = sorted([r for r in g.R if r != r1], key=lambda r: -a[r])
            oks[r1] = check_1axis(g, a, pila(g, a, [r1] + resto, CLAVES[clave]))[0]
        rmax = max(g.R, key=lambda r: a[r]); rmin = min(g.R, key=lambda r: a[r])
        st["todas_r1"] += all(oks.values()); st["r1_max"] += oks[rmax]; st["r1_min"] += oks[rmin]
        st["alguna"] += any(oks.values())
        if not any(oks.values()): st["ninguna"] += 1; malos.append((k, g.lines, a))
print(cnt, st)
for m in malos[:3]: print(m[2])
