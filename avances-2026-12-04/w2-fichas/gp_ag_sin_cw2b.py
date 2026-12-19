# Segunda instancia sin CW ni CW' (semilla 35 de gp_ag_cw_rs1.py). Imprime primero la instancia; busca pila con tope.
import random, sys, os, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW, gp_ag_cw_rs1 as CW2
from gp_ag_hueco import rs1_aplica
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
rng = random.Random(35); n = 0; k = 5
while n < 200:
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    if len(g.L) < 3: continue
    a = {r: rng.randint(1, 30) for r in g.R}
    esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
    for u in g.L: a[u] = rng.randint(2, 4) if u in esp else 1
    if CW.certificado_cw(g, a) is not None: continue
    n += 1
    if CW2.certificado(g, a) is None:
        print("sin CW':", pos, "libres", len([x for x in g.L if x[0] == "f"]), a, "| RS1:", rs1_aplica(g, a), flush=True)
        t0 = time.time()
        try:
            signal.alarm(600); r = search(g, a); signal.alarm(0); print("   pila (P1):", bool(r), "%.0f s" % (time.time() - t0), r[0][0] if r else "", flush=True)
        except Tope: print("   busqueda cortada por tope de 600 s", flush=True)
        break
