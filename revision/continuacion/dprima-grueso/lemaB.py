# Tarea 3: Lema B y Proposiciones 3.1 y 4.1.
# (a) Identidad algebraica: para masas y x_c al azar, resolver (7.1) desde arriba (con signo libre)
#     y comparar sum c*y_c con T - sum ceil((c-1)/2) x_c.
# (b) PVE reales: pilas halladas por el buscador propio en geometrías al azar, verificadas contra h.
# (c) Presupuesto T - A_T de las reglas M y M-arriba contra las fórmulas (K-sigma)/2, K-sigma/2,
#     (n-1-sigma)/2 y n-2-sigma/2, con sigma geométrico.
import random, json
from geo import Esp, pg2, restringir, espacio_azar, datos, h_dual, tau
from pve import buscar_milp, ideal, verificar, patrones

rng = random.Random(5); malos = 0
for _ in range(20000):
    sec = [rng.randint(3, 12) for _ in range(rng.randint(1, 15))]
    La = lambda l: sum(1 for m in sec if m >= l)
    C = max(sec) + 3
    x = {c: rng.randint(0, 4) for c in range(1, C)}
    y = {c: 0 for c in range(0, C + 2)}
    for c in range(C, 1, -1):  # x_c + y_c + y_{c-1} = La(c+1)
        y[c - 1] = La(c + 1) - x.get(c, 0) - y[c]
    A = sum(c * y[c] for c in range(1, C + 1))
    T = sum(tau(m) for m in sec)
    if A != T - sum(((c - 1) + 1) // 2 * x[c] for c in x): malos += 1
print(json.dumps({"(a) identidad": 20000, "fallas": malos}))

pg = pg2(5); F, pts, idx, lines = pg
cnt = 0; fal = 0; pres = {"M": [0, 0], "Ma": [0, 0]}
while cnt < 150:
    m = rng.randint(8, 11)
    B = restringir(rng.sample(range(len(pts)), m), lines) if rng.random() < .5 else espacio_azar(m, rng)
    w = [rng.choice([1, 2, 2]) for _ in range(m)]
    try: E = Esp(m, B, w)
    except AssertionError: continue
    D = datos(E); n, K, H, sec, sg = D["n"], D["K"], D["H"], D["sec"], D["sigma"]
    if n > 22 or H < 3: continue
    T = sum(tau(v) for v in sec)
    g = (H - 1) // 2 if H % 2 else H // 2 - 1
    if H % 2 == 1 or sg > 0:
        for regla, pat in (("M", (2,) * g + (1,) * (H - 2 * g)), ("Ma", (1,) * (H - 2 * g) + (2,) * g)):
            W = n; AT = 0
            for t in pat:
                W -= t; AT += W if t == 2 else 0
            if H % 2: f = (K - sg) / 2 if regla == "M" else (n - 1 - sg) / 2
            else: f = K - sg / 2 if regla == "M" else n - 2 - sg / 2
            pres[regla][0] += 1; pres[regla][1] += (T - AT != f)
    pat = rng.choice(list(patrones(H)))
    r, pis = buscar_milp(n, K, sec, pat, tl=30)
    if pis is None: continue
    assert verificar(ideal(n, pis), h_dual(E))[0]
    izq = sum(c // 2 for t, comp in pis if t == 1 for c in comp)
    W = n; AT = 0
    for t, comp in pis:
        W -= t; AT += W if t == 2 else 0
    cnt += 1; fal += (izq != T - AT)
print(json.dumps({"(b) pilas verificadas": cnt, "fallas Lema B": fal}))
print(json.dumps({"(c) presupuesto [casos, fallas]": pres}))
