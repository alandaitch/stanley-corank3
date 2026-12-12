# Control del Lema NI: en una pila de recta fija, la condicion de fichas solo hace falta en los bordes de las clases con exceso >= 2.
# (NI) Para cada etapa s y cada clase X de la etapa s con a(X) >= a(r_{s+1}) + 2, en el lugar u:
#      el peso de las fichas a la izquierda de u no crece de la etapa s a la s+1, y el de las fichas a la derecha de u tampoco.
# Afirmacion: (NI) implica el Lema 4 en todas las transiciones. Se compara tambien con (F) (la condicion en todos los bordes).
# Uso: python3 lema_ni.py SEMILLA CANTIDAD K MAXR MAXL
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import check_1axis

def condiciones(g, a, sigma, tb, rango):
    """Devuelve (NI, F)."""
    setR = set(g.R); ni = True; F = True
    filas = [sorted(f, key=lambda x: rango[x[0]]) for f in tb]
    def ficha(cl):
        t = [x for x in cl if x in setR]; return a[t[0]] if t else 0
    for s in range(len(tb) - 1):
        d = a[sigma[s + 1]]
        pos_s = {lugar: ficha(cl) for lugar, w, cl in filas[s]}; pos_n = {lugar: ficha(cl) for lugar, w, cl in filas[s + 1]}
        def izq(tabla, r): return sum(w for lugar, w in tabla.items() if rango[lugar] < r)
        def der(tabla, r): return sum(w for lugar, w in tabla.items() if rango[lugar] > r)
        for lugar, w, cl in filas[s]:
            if w >= d + 2:
                r = rango[lugar]
                if izq(pos_n, r) > izq(pos_s, r) or der(pos_n, r) > der(pos_s, r): ni = False
        tot_s = sum(pos_s.values())
        for r in range(1, len(rango)):                 # borde entre el lugar r-1 y el r
            Bs = sum(w for lugar, w in pos_s.items() if rango[lugar] < r); Bn = sum(w for lugar, w in pos_n.items() if rango[lugar] < r)
            if not (0 <= Bs - Bn <= d): F = False
    return ni, F

if __name__ == "__main__":
    seed, cnt, k, maxr, maxl = map(int, sys.argv[1:6]); rng = random.Random(seed)
    hechas = 0; n_ni = n_F = n_ok = ni_y_falla = F_sin_ni = 0
    while hechas < cnt:
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {r: rng.randint(1, maxr) for r in g.R}
        for u in g.L: a[u] = rng.randint(1, maxl)
        r1 = rng.choice(g.R); sigma = [r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], rng.random()))
        tb = RF.tablas(g, a, sigma); om = RF.lugares(tb); rng.shuffle(om); rango = {x: i for i, x in enumerate(om)}
        etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(sigma, tb)]
        ok, msg = check_1axis(g, a, etapas); ni, F = condiciones(g, a, sigma, tb, rango)
        hechas += 1; n_ok += ok; n_ni += ni; n_F += F
        if ni and not ok: ni_y_falla += 1; print("CONTRAEJEMPLO al Lema NI:", pos, a, sigma, om, msg, flush=True)
        if F and not ni: F_sin_ni += 1
    print("Lema NI, k = %d, R en 1..%d, L en 1..%d, omega al azar: %d instancias; Lema 4 exacto vale en %d; (NI) vale en %d; (F) vale en %d; (NI) sin Lema 4: %d; (F) sin (NI): %d" % (k, maxr, maxl, cnt, n_ok, n_ni, n_F, ni_y_falla, F_sin_ni))
