# Teorema H2: R en posicion general; todos los puntos de L pesan 1 salvo a lo sumo dos (h1, h2, de peso cualquiera).
# Pila (P1): sigma = (r_1 cualquiera; resto en peso decreciente); en cada etapa, la clase de h1 primero, la de h2 ultima,
# y las demas clases EN CUALQUIER ORDEN (aca: al azar). Control con el verificador de otra IA (gp5_4_ag_lib.py).
# Uso: python3 dos_pesados_en_L.py SEMILLA CANTIDAD
import random, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from gp5_4_ag_lib import Geo, check_1axis, full_check_1axis

def pila_h2(geo, a, sigma, pesados, rng):
    Q = set(geo.points); stages = []
    h1 = pesados[0] if len(pesados) > 0 else None
    h2 = pesados[1] if len(pesados) > 1 else None
    for q in sigma:
        cl = geo.classes(Q, q)
        c1 = [c for c in cl if h1 in c]; c2 = [c for c in cl if h2 in c]
        medio = [c for c in cl if h1 not in c and h2 not in c]
        rng.shuffle(medio)
        stages.append((q, c1 + medio + c2)); Q.discard(q)
    return stages

if __name__ == "__main__":
    seed, cnt = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ok = mal = gam = neg = negt = 0
    for it in range(cnt):
        pres = set(x for x in ["A", "B", "C", "h1", "h2", "h3", "h4"] if rng.random() < 0.75)
        g = Geo(pres, rng.randint(0, 3))
        if len(g.L) < 2: continue
        a = {r: rng.randint(1, 7) for r in g.R}
        for u in g.L: a[u] = 1
        pesados = rng.sample(g.L, rng.randint(0, 2))
        for u in pesados: a[u] = rng.randint(1, 15)
        R = list(g.R); r1 = rng.choice(R)
        sigma = [r1] + sorted([r for r in R if r != r1], key=lambda r: -a[r])
        st = pila_h2(g, a, sigma, pesados, rng)
        r, msg = check_1axis(g, a, st)
        if not r: mal += 1; print("FALLA", sorted(pres), a, sigma, pesados, msg); continue
        ok += 1
        if sum(a.values()) <= 60:
            r2, m2 = full_check_1axis(g, a, st)
            if r2: gam += 1
            else: mal += 1; print("FALLA Gamma", a, sigma, m2)
        # control negativo: un tercer punto de L con peso mayor que 1, puesto en el medio
        otros = [u for u in g.L if u not in pesados]
        if otros:
            b = dict(a); b[rng.choice(otros)] = rng.randint(4, 15); negt += 1
            if not check_1axis(g, b, pila_h2(g, b, sigma, pesados, rng))[0]: neg += 1
    print("Teorema H2: pilas correctas %d, fallas %d, Gamma completo correcto %d; control negativo (tercer punto pesado): %d fallan de %d" % (ok, mal, gam, neg, negt))
