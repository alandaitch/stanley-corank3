# Censo de tres familias de certificados para N = L ∪ R con R en posicion general:
#   OM  = pila de recta fija (omega-pila, 1 eje, (P1));  CW = cadenas de pelado sobre H2 (3 ejes);  CWR = dos escalas (3 ejes).
# Ninguna usa el buscador exhaustivo. Si las tres fallan, se llama al buscador exhaustivo de otra IA con tope.
# Uso: python3 censo_familias.py SEMILLA CANT K MINR MAXR MINL MAXL PROB_UNITARIO [TOPE_CW] [TOPE_P1]
import random, sys, os, time, signal, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF, cadenas_w as CW, cadenas_wr as WR
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import full_check_3axis
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
seed, cnt, k, minr, maxr, minl, maxl = map(int, sys.argv[1:8]); pu = float(sys.argv[8])
tcw = int(sys.argv[9]) if len(sys.argv) > 9 else 4; tp1 = int(sys.argv[10]) if len(sys.argv) > 10 else 30
rng = random.Random(seed); hechas = 0; t0 = time.time()
res = {"OM y CW": 0, "solo OM": 0, "solo CW": 0, "solo CWR": 0, "OM y CWR": 0, "P1 por busqueda": 0, "sin_P1": 0, "tope": 0}
cw_tope = 0; malos = 0; chk = 0; ej = []
while hechas < cnt:
    pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
    if len(g.L) < 3: continue
    a = {r: rng.randint(minr, maxr) for r in g.R}
    for u in g.L: a[u] = 1 if rng.random() < pu else rng.randint(minl, maxl)
    hechas += 1
    om = RF.buscar_omega(g, a, iteraciones=4000, rng=rng)
    if om is not None:
        ok, msg = RF.controlar(g, a, om)
        if not ok: malos += 1; print("OMEGA-PILA MALA", pos, a, msg, flush=True); om = None
    cw = None; p = None
    try:
        signal.alarm(tcw); c = WR.certificado_cwr(g, a); signal.alarm(0)
        if c is not None:
            cw, p = c
            if sum(a.values()) <= 70:
                ok, msg = full_check_3axis(g, a, cw); chk += 1
                if not ok: malos += 1; print("CERTIFICADO CW/CWR MALO", pos, a, msg, flush=True); cw = None
    except Tope: cw_tope += 1
    if om is not None and cw is not None: res["OM y CW" if p == 0 else "OM y CWR"] += 1
    elif om is not None: res["solo OM"] += 1
    elif cw is not None: res["solo CW" if p == 0 else "solo CWR"] += 1
    else:
        try:
            signal.alarm(tp1); r = search(g, a); signal.alarm(0); key = "P1 por busqueda" if r else "sin_P1"
        except Tope: key = "tope"
        res[key] += 1
        if len(ej) < 8: ej.append((key, {"k": k, "posiciones": pos, "libres": len([u for u in g.L if u.startswith("f")]), "pesos": a}))
print("censo k=%d R %d..%d L %d..%d (unitario con prob %.2f): %d instancias; %s; CW/CWR cortado por tope %d; Gamma 3 ejes chequeados %d; malos %d  (%.0f s)" % (k, minr, maxr, minl, maxl, pu, cnt, res, cw_tope, chk, malos, time.time() - t0), flush=True)
for key, e in ej: print("   %s: %s" % (key, json.dumps(e)), flush=True)
