# Conjetura RL (todo peso de L < todo peso de R): cobertura por RS1 y por CW' (base RS1); el resto va al buscador.
# Uso: python3 gp_ag_rl.py SEMILLA CANTIDAD KMAX [TOPE]
import random, sys, os, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp_ag_hueco import rs1_aplica
import gp_ag_cw_rs1 as CW2
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
seed, cnt, kmax = map(int, sys.argv[1:4]); tope = int(sys.argv[4]) if len(sys.argv) > 4 else 30
rng = random.Random(seed); res = {"RS1": 0, "CW'": 0, "P1": 0, "sin_P1": 0, "tope": 0}; t0 = time.time()
for it in range(cnt):
    k = rng.randint(4, kmax)
    g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))
    while len(g.L) < 2: g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))
    G = rng.choice([2, 3, 4, 6, 10]); mu = G + 1
    a = {r: rng.randint(mu, mu + rng.choice([0, 1, 2, 5, 15])) for r in g.R}
    for u in g.L: a[u] = rng.randint(1, G)
    if rs1_aplica(g, a): res["RS1"] += 1; continue
    if CW2.certificado(g, a) is not None: res["CW'"] += 1; continue
    try:
        signal.alarm(tope); r = search(g, a); signal.alarm(0); key = "P1" if r else "sin_P1"
        if not r: print("RL SIN PILA:", g.lines, a, flush=True)
    except Tope: key = "tope"
    res[key] += 1
print("RL k<=%d: %s (%.0f s)" % (kmax, res, time.time() - t0), flush=True)
