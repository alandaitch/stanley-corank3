# Junta las instancias que no tienen certificado CW ni CWR, para que la proxima IA las estudie.
# Para cada una guarda la configuracion, los pesos y si el buscador exhaustivo hallo pila (P1) dentro del tope.
# Uso: python3 pendientes_cwr.py SEMILLA CANTIDAD K MAXR MAXL TOPE_SEG  (agrega lineas JSON a pendientes_cwr.jsonl)
import random, sys, os, json, signal, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import cadenas_wr as WR
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
seed, cnt, k, maxr, maxl, tope = map(int, sys.argv[1:7])
rng = random.Random(seed); res = {"CW": 0, "CWR": 0, "P1": 0, "sin_P1": 0, "tope": 0}; hechas = 0; t0 = time.time()
with open(os.path.join(AQUI, "pendientes_cwr.jsonl"), "a") as fo:
    while hechas < cnt:
        pos = config_al_azar(rng, k); nl = rng.randint(0, 2); g = GeoGen(k, pos, nl)
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        hechas += 1
        c = WR.certificado_cwr(g, a)
        if c is not None: res["CW" if c[1] == 0 else "CWR"] += 1; continue
        try:
            signal.alarm(tope); r = search(g, a); signal.alarm(0); key = "P1" if r else "sin_P1"
        except Tope: key = "tope"
        res[key] += 1
        fo.write(json.dumps({"k": k, "posiciones": pos, "libres": nl, "pesos": a, "resultado": key,
                             "sigma_P1": list(r[0][0]) if key == "P1" else None}) + "\n"); fo.flush()
print("k = %d, R en 1..%d, pesados de L en 2..%d, tope %d s: %s  (%.0f s)" % (k, maxr, maxl, tope, res, time.time() - t0), flush=True)
