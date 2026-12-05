# Pregunta: bajo RL, ¿todo orden pi_{s+1} de la etapa s+1 tiene un orden pi_s de la etapa s que lo cubre (Lema 4)?
# Si fuera cierto, la busqueda hacia atras nunca falla y vale RL para todo sigma.
# Uso: python3 gp_ag_paso_atras.py SEMILLA CANTIDAD KMAX
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_buscar import stage_classes, _covering_seqs, _cuts
seed, cnt, kmax = map(int, sys.argv[1:4]); rng = random.Random(seed)
tot = ok = 0; ej = []
for it in range(cnt):
    k = rng.randint(4, kmax)
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    G = rng.choice([2, 3, 4, 6]); mu = G + 1
    a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
    for u in g.L: a[u] = rng.randint(1, G)
    sigma = g.R[:]; rng.shuffle(sigma)
    cls = stage_classes(g, sigma)
    for s in range(k - 1):
        W1 = [sum(a[p] for p in c) for c in cls[s + 1]]
        for rep in range(3):
            rng.shuffle(W1)
            hay = next(_covering_seqs([sum(a[p] for p in c) for c in cls[s]], _cuts(W1), a[sigma[s + 1]]), None) is not None
            tot += 1; ok += hay
            if not hay and len(ej) < 4: ej.append((s, sigma, [sorted(c) for c in cls[s]], W1, a))
print("pares (etapa, orden siguiente):", tot, "con cobertura:", ok)
for e in ej: print(e)
