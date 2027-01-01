# Paso 1: instancias donde certificado_cw falla y search halla pila (P1). Muestra las pilas.
# Uso: python3 gp_ag_patrones.py SEMILLA CANTIDAD K MAXR MAXL [TOPE]
import random, sys, os, signal, json
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); tope = int(sys.argv[6]) if len(sys.argv) > 6 else 30
rng = random.Random(seed); hall = []; intentos = 0
while len(hall) < cnt and intentos < 20000:
    intentos += 1
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    if len(g.L) < 3: continue
    a = {r: rng.randint(1, maxr) for r in g.R}
    esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
    for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
    if CW.certificado_cw(g, a) is not None: continue
    try:
        signal.alarm(tope); r = search(g, a, first=False); signal.alarm(0)
    except Tope:
        print("tope", pos, a); continue
    if not r: print("SIN PILA", pos, a); continue
    hall.append({"pos": pos, "nlib": len([x for x in g.L if x[0] == "f"]), "a": a,
                 "sigmas": [list(s) for s, _ in r],
                 "pila0": [[q, [sorted(c) for c in pi]] for q, pi in r[0][1]]})
    print(len(hall), "intentos", intentos, flush=True)
json.dump(hall, open(os.path.join(AQUI, "gp_ag_patrones_%d_k%d.json" % (seed, k)), "w"))
