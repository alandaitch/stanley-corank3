# Barrido exhaustivo del cuadrangulo tipo Fano: R = 4 puntos en posicion general, L = sus 3 puntos diagonales (cada uno en 2 rectas de R).
# Es la configuracion mas chica donde (F) puede no tener solucion. Pesos: R en 1..MR (todas las 4-uplas), L en 1..ML (ternas ordenadas).
# Para cada instancia, en este orden: recta fija con sigma decreciente; recta fija con sigma cualquiera; buscador exhaustivo de pilas (P1) (otra IA);
# y, si no hay pila (P1): certificado CW y CWR (3 ejes). Cuenta las instancias sin ningun certificado.
# Uso: python3 barrido_fano.py MR ML
import sys, os, itertools, time, json
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF, cadenas_w as CW, cadenas_wr as WR
from sondeo_general import GeoGen
from gp5_4_ag_lib import full_check_3axis
from gp5_4_ag_buscar import search
g = GeoGen(4, [[(0, 1), (2, 3)], [(0, 2), (1, 3)], [(0, 3), (1, 2)]], 0)
MR, ML = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
def recta_fija(a, solo_dec):
    for sigma in itertools.permutations(g.R):
        if solo_dec and any(a[sigma[i]] < a[sigma[i + 1]] for i in range(1, 3)): continue
        tb = RF.tablas(g, a, list(sigma)); items = RF.lugares(tb)
        for om in itertools.permutations(items):
            rango = {x: i for i, x in enumerate(om)}
            if RF.fallas(tb, a, list(sigma), rango) == 0: return True
    return False
c = {"instancias": 0, "recta fija, sigma decreciente": 0, "recta fija, otro sigma": 0, "otra pila (P1)": 0, "sin (P1), con CW": 0, "sin (P1), con CWR": 0, "SIN CERTIFICADO": 0}
chk = 0; sin = []; sinp1 = []
for wl in itertools.product(range(1, ML + 1), repeat=3):
    if not (wl[0] <= wl[1] <= wl[2]): continue
    for wr in itertools.product(range(1, MR + 1), repeat=4):
        a = dict(zip(g.R, wr)); a.update(dict(zip(g.L, wl))); c["instancias"] += 1
        if recta_fija(a, True): c["recta fija, sigma decreciente"] += 1; continue
        if recta_fija(a, False): c["recta fija, otro sigma"] += 1; continue
        if search(g, a): c["otra pila (P1)"] += 1; continue
        if len(sinp1) < 12: sinp1.append(dict(a))
        cert = WR.certificado_cwr(g, a)
        if cert is None: c["SIN CERTIFICADO"] += 1; sin.append(dict(a)); continue
        c["sin (P1), con CW" if cert[1] == 0 else "sin (P1), con CWR"] += 1
        if sum(a.values()) <= 80:
            ok, msg = full_check_3axis(g, a, cert[0]); chk += 1; assert ok, (a, msg)
print("barrido Fano 4+3, R en 1..%d, L en 1..%d: %s; ideales de 3 ejes chequeados %d  (%.0f s)" % (MR, ML, c, chk, time.time() - t0), flush=True)
for e in sinp1[:6]: print("   sin pila (P1):", json.dumps(e), flush=True)
for e in sin[:20]: print("   SIN CERTIFICADO:", json.dumps(e), flush=True)
