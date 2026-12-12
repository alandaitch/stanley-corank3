# Teorema RS1: pila (P1) con sigma = (r_1; resto decreciente), un punto pesado h (opcional) primero,
# la clase de la ficha que muere (D_s) ultima, y el resto en cualquier orden.
# Hipotesis (H): en cada etapa s < k, toda clase distinta de la de h y de D_s pesa <= a(r_{s+1}) + 1;
#                (C): si h no esta en D_s ni en D_{s+1}, s+1 < k, y D_s tiene punto u de L: a(u) <= a(D_{s+1}).
# Uso: python3 gp_ag_rs1.py control SEMILLA CANTIDAD   |   python3 gp_ag_rs1.py negativo SEMILLA CANTIDAD
import random, sys, os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen, config_al_azar
from gp5_4_ag_lib import check_1axis, full_check_1axis

def punto_L(g, x, y):
    setR = set(g.R)
    lin = [l for l in g.lines if x in l and y in l][0]
    u = [p for p in lin if p not in setR]
    return u[0] if u else None

def etapas_clases(g, sigma):
    Q = set(g.points); out = []
    for q in sigma:
        out.append(g.classes(Q, q)); Q.discard(q)
    return out

def hipotesis(g, a, sigma, h):
    k = len(sigma); cls = etapas_clases(g, sigma); w = lambda c: sum(a[x] for x in c)
    for s in range(k - 1):
        d = a[sigma[s + 1]]
        D = [c for c in cls[s] if sigma[s + 1] in c][0]
        for c in cls[s]:
            if c is D or (h is not None and h in c): continue
            if w(c) > d + 1: return False
        if h is not None and h in D: continue
        u = punto_L(g, sigma[s], sigma[s + 1])
        if u is None or s + 1 == k - 1: continue
        D1 = [c for c in cls[s + 1] if sigma[s + 2] in c][0]
        if h is not None and h in D1: continue
        if a[u] > w(D1): return False
    return True

def pila_rs1(g, a, sigma, h, rng=None):
    k = len(sigma); cls = etapas_clases(g, sigma); st = []
    for s in range(k):
        cl = list(cls[s])
        if rng: rng.shuffle(cl)
        H = [c for c in cl if h is not None and h in c]
        D = [c for c in cl if s + 1 < k and sigma[s + 1] in c]
        if s == k - 1 or (H and D and H[0] is D[0]):
            # D contiene a h (o ultima etapa): primero la clase de h; ultima la clase pura {u_{s-1}} si existe
            primero = H[0] if H else None
            u = punto_L(g, sigma[s - 1], sigma[s]) if s >= 1 else None
            ult = [c for c in cl if u is not None and c == frozenset([u]) and c is not primero]
            ultimo = ult[0] if ult else None
        else:
            primero = H[0] if H else None; ultimo = D[0] if D else None
        medio = [c for c in cl if c is not primero and c is not ultimo]
        st.append((sigma[s], ([primero] if primero else []) + medio + ([ultimo] if ultimo else [])))
    return st

def instancia(rng, modo):
    k = rng.randint(3, 7)
    g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))
    while len(g.L) < 2: g = GeoGen(k, config_al_azar(rng, k), rng.randint(0, 2))  # L debe ser una recta
    mu = rng.randint(2, 12)
    # pesos de R con muchos empates o casi empates
    base = [rng.randint(mu, mu + rng.choice([0, 2, 6, 20])) for _ in g.R]
    a = {r: b for r, b in zip(g.R, base)}
    for u in g.L: a[u] = rng.randint(1, max(1, mu - 1))
    h = rng.choice(g.L + [None]) if g.L else None
    if h is not None: a[h] = rng.randint(1, 60)
    return g, a, h

if __name__ == "__main__":
    modo, seed, cnt = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    hechas = fallas = chequeos = malos_g = intentos = borde = 0
    while hechas < cnt:
        intentos += 1
        g, a, h = instancia(rng, modo)
        r1 = rng.choice(g.R)
        sigma = [r1] + sorted([r for r in g.R if r != r1], key=lambda r: (-a[r], rng.random()))
        if modo == "control":
            # empujar al borde: subir pesos de L mientras valga la hipotesis
            if not hipotesis(g, a, sigma, h): continue
            for u in rng.sample(g.L, len(g.L)):
                if u == h: continue
                while True:
                    a[u] += 1
                    if not hipotesis(g, a, sigma, h): a[u] -= 1; break
            hechas += 1
            st = pila_rs1(g, a, sigma, h, rng)
            ok, msg = check_1axis(g, a, st)
            if not ok: fallas += 1; print("FALLA", sigma, h, a, msg)
            if sum(a.values()) <= 70:
                ok2, msg2 = full_check_1axis(g, a, st); chequeos += 1
                if not ok2: malos_g += 1; print("GAMMA MALO", sigma, h, a, msg2)
        else:
            # control negativo: instancias donde la hipotesis falla por poco (una clase del medio excede en 2)
            if not hipotesis(g, a, sigma, h): continue
            us = [u for u in g.L if u != h]
            if not us: continue
            u = rng.choice(us)
            while hipotesis(g, a, sigma, h) and a[u] < 200: a[u] += 1
            if a[u] >= 200: continue
            hechas += 1
            st = pila_rs1(g, a, sigma, h, rng)
            if not check_1axis(g, a, st)[0]: fallas += 1
    print("%s: instancias %d (intentos %d), fallas del Lema 4 %d, Gamma completos %d, malos %d" % (modo, hechas, intentos, fallas, chequeos, malos_g))
