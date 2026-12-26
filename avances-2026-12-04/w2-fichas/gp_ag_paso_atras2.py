# Como gp_ag_paso_atras.py pero muestra las clases de los ordenes pi_{s+1} sin cobertura.
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_buscar import stage_classes, _covering_seqs, _cuts
seed, cnt, kmax = map(int, sys.argv[1:4]); rng = random.Random(seed)
tot = ok = 0; n = 0
def fmt(c, a): return "+".join(sorted(c)) + "=" + str(sum(a[x] for x in c))
for it in range(cnt):
    k = rng.randint(4, kmax)
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    G = rng.choice([2, 3, 4, 6]); mu = G + 1
    a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
    for u in g.L: a[u] = rng.randint(1, G)
    sigma = g.R[:]; rng.shuffle(sigma)
    cls = stage_classes(g, sigma)
    for s in range(k - 1):
        C1 = list(cls[s + 1])
        for rep in range(3):
            rng.shuffle(C1)
            W1 = [sum(a[p] for p in c) for c in C1]
            hay = next(_covering_seqs([sum(a[p] for p in c) for c in cls[s]], _cuts(W1), a[sigma[s + 1]]), None) is not None
            if not hay and n < 12:
                n += 1
                print("sigma", [ (x, a[x]) for x in sigma], "s=%d delta=%d" % (s, a[sigma[s+1]]))
                print("   etapa s:", [fmt(c, a) for c in cls[s]])
                print("   pi_{s+1} sin cobertura:", [fmt(c, a) for c in C1])
