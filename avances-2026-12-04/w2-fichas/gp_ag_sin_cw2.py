# Repite el generador de gp_ag_cw_rs1.py y examina las instancias sin CW ni CW' (base RS1).
import random, sys, os, signal
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
import cadenas_w as CW, gp_ag_cw_rs1 as CW2
from gp_ag_hueco import rs1_aplica
from gp5_4_ag_buscar import search
for seed, cnt, k, maxr, maxl in [(33, 300, 5, 20, 4), (35, 200, 5, 30, 4)]:
    rng = random.Random(seed); n = 0
    while n < cnt:
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        esp = rng.sample(g.L, rng.randint(3, min(7, len(g.L))))
        for u in g.L: a[u] = rng.randint(2, maxl) if u in esp else 1
        if CW.certificado_cw(g, a) is not None: continue
        n += 1
        if CW2.certificado(g, a) is None:
            print("sin CW':", pos, a, "| RS1 (mas desempates):", rs1_aplica(g, a), "| pila (P1):", bool(search(g, a)), flush=True)
