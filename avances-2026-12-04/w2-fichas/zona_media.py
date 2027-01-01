# Prueba adversarial en la "zona media": geometria gp5 4 con las siete posiciones presentes y pesos de R de camaras sin solucion de (F)
# (ejemplos de prueba_necesidad.log). Los pesos de L no son ni livianos ni muy pesados: se busca una instancia sin certificado.
# Para cada instancia: recta fija (busqueda local y, si falla, los 5.040 ordenes), CW y CWR con tope, y el buscador exhaustivo con tope.
# Uso: python3 zona_media.py SEMILLA CANTIDAD REGIMEN     (REGIMEN: a, b, c, d, o "s,ESCALA,MIN,MAX")
import random, sys, os, itertools, time, signal, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF, cadenas_wr as WR
from gp5_4_ag_lib import Geo, full_check_3axis, check_1axis
from gp5_4_ag_buscar import search
class Tope(Exception): pass
def _al(s, f): raise Tope()
signal.signal(signal.SIGALRM, _al)
CAMARAS = [(3, 2, 7, 7, 9), (5, 7, 9, 3, 1), (8, 4, 7, 6, 9)]
LP = ["A", "B", "C", "h1", "h2", "h3", "h4"]

def omega_exhaustivo(g, a):
    for r1 in g.R:
        sigma = [r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], r))
        tb = RF.tablas(g, a, sigma); items = RF.lugares(tb)
        for om in itertools.permutations(items):
            rango = {x: i for i, x in enumerate(om)}
            if RF.fallas(tb, a, sigma, rango) == 0:
                return sigma, list(om), [(c, [cl for _, _, cl in sorted(f, key=lambda x: rango[x[0]])]) for c, f in zip(sigma, tb)]
    return None

if __name__ == "__main__":
    seed, cnt, reg = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; rng = random.Random(seed); t0 = time.time()
    res = {"OM": 0, "OM solo por exhaustivo": 0, "CW": 0, "CWR": 0, "ninguna familia, P1 por busqueda": 0, "ninguna familia, sin P1": 0, "ninguna familia, tope": 0}
    cruz = {"OM y CW/CWR": 0, "solo OM": 0, "solo CW/CWR": 0}; ej = []
    for it in range(cnt):
        g = Geo(set(LP), 0); wr = rng.choice(CAMARAS); a = dict(zip(["r1", "r2", "r3", "r4", "e"], wr))
        if reg == "a": ws = rng.sample(range(2, 15), 7)                       # distintos, todos menores que rho - 1
        elif reg == "b": ws = [2, 3, 5, 9, 17, 33, 65]; rng.shuffle(ws)        # escalas separadas
        elif reg == "c": ws = [rng.randint(2, 40) for _ in range(7)]
        elif reg == "d": ws = [rng.choice([1, 1, 2, 3, 5, 8, 13, 21, 34]) for _ in range(7)]
        else:                                                                  # "s,ESCALA,MIN,MAX": pesos de R por ESCALA, L distinto en MIN..MAX
            _, c, lo, hi = reg.split(","); c, lo, hi = int(c), int(lo), int(hi)
            for r in list(a): a[r] *= c
            ws = rng.sample(range(lo, hi + 1), 7)
        a.update(dict(zip(LP, ws)))
        om = RF.buscar_omega(g, a, iteraciones=3000, rng=rng); exh = False
        if om is None:
            om = omega_exhaustivo(g, a); exh = om is not None
        if om is not None:
            ok, msg = check_1axis(g, a, om[2]); assert ok, msg
        cw = None
        try:
            signal.alarm(8); cw = WR.certificado_cwr(g, a); signal.alarm(0)
        except Tope: cw = "tope"
        if cw not in (None, "tope") and sum(a.values()) <= 80:
            ok, msg = full_check_3axis(g, a, cw[0]); assert ok, msg
        if om is not None: res["OM"] += 1; res["OM solo por exhaustivo"] += exh
        if cw not in (None, "tope"): res["CW" if cw[1] == 0 else "CWR"] += 1
        tiene_cw = cw not in (None, "tope")
        if om is not None and tiene_cw: cruz["OM y CW/CWR"] += 1
        elif om is not None: cruz["solo OM"] += 1
        elif tiene_cw: cruz["solo CW/CWR"] += 1
        else:
            try:
                signal.alarm(40); r = search(g, a); signal.alarm(0); key = "ninguna familia, P1 por busqueda" if r else "ninguna familia, sin P1"
            except Tope: key = "ninguna familia, tope"
            res[key] += 1; ej.append((key, "tope CW" if cw == "tope" else "sin CW", a))
    print("zona media, regimen %s: %d instancias; %s; %s  (%.0f s)" % (reg, cnt, res, cruz, time.time() - t0), flush=True)
    for e in ej[:12]: print("   ", e[0], "|", e[1], "|", json.dumps(e[2]), flush=True)
