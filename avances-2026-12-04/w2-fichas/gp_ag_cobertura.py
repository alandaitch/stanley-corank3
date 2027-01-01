# Cobertura por regimen (geometrias generales de sondeo_general): CW, RS1 solo, CW' con base RS1, ninguno.
# Para las instancias sin ninguno de los tres: busqueda exhaustiva de pila (P1) con tope.
# Uso: python3 gp_ag_cobertura.py SEMILLA CANTIDAD K MAXR MAXL [TOPE]
import random, sys, os, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW
from gp_ag_hueco import rs1_aplica
import gp_ag_cw_rs1 as CW2
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); tope = int(sys.argv[6]) if len(sys.argv) > 6 else 30
rng = random.Random(seed); res = {"CW": 0, "RS1": 0, "CW'": 0, "P1": 0, "sin_P1": 0, "tope": 0}; t0 = time.time(); n = 0
while n < cnt:
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    if len(g.L) < 3: continue
    a = {r: rng.randint(1, maxr) for r in g.R}
    esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
    for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
    n += 1
    if CW.certificado_cw(g, a) is not None: res["CW"] += 1; continue
    if rs1_aplica(g, a): res["RS1"] += 1; continue
    if CW2.certificado(g, a) is not None: res["CW'"] += 1; continue
    try:
        signal.alarm(tope); r = search(g, a); signal.alarm(0); key = "P1" if r else "sin_P1"
        if not r: print("SIN CW, RS1, CW' NI PILA (P1):", pos, a, flush=True)
        else: print("solo P1:", pos, a, flush=True)
    except Tope: key = "tope"
    res[key] += 1
print("k=%d R 1..%d L 2..%d: %s (%.0f s)" % (k, maxr, maxl, res, time.time() - t0), flush=True)
