# Control del Teorema gamma: si toda diferencia positiva entre sumas de subconjuntos de pesos de R es >= a(L),
# entonces CUALQUIER orden omega de los lugares de L, con sigma = (r_1; resto decreciente), da una pila (P1) de 1 eje.
# Casos que se generan: (a) todos los puntos de R con el mismo peso w >= a(L); (b) pesos multiplos de m >= a(L);
# (c) pesos "genericos": m * 2^i con m >= a(L). El orden omega y r_1 son al azar. Verificador: el de otra IA.
# Control negativo: lo mismo con m < a(L).
# Uso: python3 teorema_gamma.py SEMILLA CANTIDAD K [negativo]
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
import recta_fija as RF
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import check_1axis, full_check_1axis

def gamma_R(pesos):
    """Menor diferencia positiva entre sumas de dos subconjuntos (coeficientes -1, 0, 1)."""
    vals = {0}
    for w in pesos: vals = {v + e * w for v in vals for e in (-1, 0, 1)}
    pos = [v for v in vals if v > 0]
    return min(pos)

if __name__ == "__main__":
    seed, cnt, k = map(int, sys.argv[1:4]); neg = len(sys.argv) > 4
    rng = random.Random(seed); hechas = ok1 = chkG = okG = fallan = 0; tipos = {}
    while hechas < cnt:
        pos = config_al_azar(rng, k); g = GeoGen(k, pos, rng.randint(0, 2))
        if len(g.L) < 3: continue
        a = {u: rng.randint(1, 4) for u in g.L}; aL = sum(a.values())
        m = aL + rng.randint(0, 3) if not neg else max(2, aL - rng.randint(1, max(1, aL // 2)))
        tipo = rng.choice("abc"); tipos[tipo] = tipos.get(tipo, 0) + 1
        if tipo == "a": ws = [m] * k
        elif tipo == "b": ws = [m * rng.randint(1, 3) for _ in range(k)]
        else:
            ex = list(range(k)); rng.shuffle(ex); ws = [m * (2 ** e) for e in ex]
        for r, w in zip(g.R, ws): a[r] = w
        if not neg: assert gamma_R(ws) >= aL
        r1 = rng.choice(g.R); sigma = [r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], rng.random()))
        tb = RF.tablas(g, a, sigma); om = RF.lugares(tb); rng.shuffle(om); rango = {x: i for i, x in enumerate(om)}
        etapas = [(c, [cl for _, _, cl in sorted(fila, key=lambda x: rango[x[0]])]) for c, fila in zip(sigma, tb)]
        hechas += 1
        ok, msg = check_1axis(g, a, etapas)
        if not ok:
            fallan += 1
            if not neg: print("FALLA:", pos, a, sigma, om, msg, flush=True)
            continue
        ok1 += 1
        if sum(a.values()) <= 130:
            chkG += 1; ok, msg = full_check_1axis(g, a, etapas); okG += ok
            if not ok: print("Gamma MALO", pos, a, msg, flush=True)
    if neg: print("control negativo gamma, k = %d: %d instancias con m < a(L); el orden al azar falla en %d" % (k, cnt, fallan))
    else: print("Teorema gamma, k = %d: %d instancias %s, omega al azar; Lema 4 vale en %d; Gamma completo chequeado %d, correcto %d; fallas %d" % (k, cnt, dict(sorted(tipos.items())), ok1, chkG, okG, fallan))
