# Pregunta: bajo la hipotesis RL (todo peso de L < todo peso de R), ¿hay pila (P1) para TODO orden sigma?
# Uso: python3 gp_ag_todo_sigma.py SEMILLA CANTIDAD KMAX [TOPE]
import random, sys, os, itertools, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_buscar import search_sigma
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
seed, cnt, kmax = map(int, sys.argv[1:4]); tope = int(sys.argv[4]) if len(sys.argv) > 4 else 20
rng = random.Random(seed); st = {"todos": 0, "algunos": 0, "ninguno": 0, "tope": 0}; ej = []
t0 = time.time()
for it in range(cnt):
    k = rng.randint(4, kmax)
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    G = rng.choice([2, 3, 4, 6, 10]); mu = G + 1
    a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
    for u in g.L: a[u] = rng.randint(1, G)
    sigs = list(itertools.permutations(g.R)); rng.shuffle(sigs); sigs = sigs[:30]
    try:
        signal.alarm(tope); fail = set()
        res = [search_sigma(g, a, s, fail) is not None for s in sigs]; signal.alarm(0)
    except Tope:
        st["tope"] += 1; continue
    if all(res): st["todos"] += 1
    elif any(res):
        st["algunos"] += 1
        if len(ej) < 5: ej.append((pos, a, [list(s) for s, r in zip(sigs, res) if not r][:3]))
    else: st["ninguno"] += 1; print("NINGUNO", pos, a, flush=True)
print(cnt, st, "%.0f s" % (time.time() - t0))
for e in ej: print(e)
