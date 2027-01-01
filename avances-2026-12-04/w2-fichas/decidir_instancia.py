# Corrida larga para decidir la instancia de gp_ag_sin_cw2b.py (sin CW ni CW' hallados): ¿tiene pila (P1) en 1 eje?
# Regenera la misma instancia (semilla 35) y corre el buscador exhaustivo de otra IA con un tope largo.
# Uso: python3 decidir_instancia.py TOPE_SEGUNDOS
import random, sys, os, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW, gp_ag_cw_rs1 as CW2
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
tope = int(sys.argv[1])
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
        print("instancia:", pos, "pesos", a, flush=True)
        t0 = time.time()
        try:
            signal.alarm(tope); r = search(g, a); signal.alarm(0)
            print("RESULTADO pila (P1): %s  (%.0f s)" % (bool(r), time.time() - t0), flush=True)
            if r: print("   sigma:", r[0][0], flush=True); print("   pila:", [(q, [sorted(c) for c in pi]) for q, pi in r[0][1]], flush=True)
        except Tope: print("RESULTADO sin decidir: tope de %d s" % tope, flush=True)
        break
print("FIN decidir_instancia", flush=True)
