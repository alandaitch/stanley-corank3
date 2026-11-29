# Alcance del Teorema A: ¿sin (O2) (quitar siempre la última unidad) falla r_j >= phi_j?
import random, time, sys
from math import comb
from rv_core import dprima, pisos, medidas
from rv_geo import pg2, perfil
rng = random.Random(int(sys.argv[1])); t0 = time.time(); seg = float(sys.argv[2])
planos = {q: pg2(q) for q in (5, 7, 11)}
tot = viol = 0; ej = None
while time.time() - t0 < seg:
    if rng.random() < 0.5:
        q = rng.choice((5, 7, 11)); pts, lines = planos[q]
        k = rng.randint(10, min(len(pts), 70)); sub = sorted(rng.sample(range(len(pts)), k))
        idx = {p: i for i, p in enumerate(sub)}
        LS = [frozenset(idx[p] for p in y if p in idx) for y in lines]; LS = [y for y in LS if len(y) >= 2]
        if any(len(y) == k for y in LS): continue
        big = max(len(y) for y in LS); L0 = rng.choice([y for y in LS if len(y) == big])
        K, x, ms = perfil(k, LS, L0)
    else:
        x = rng.randint(2, 40); K = rng.randint(2, 30)
        ms = [rng.randint(1, max(1, rng.randint(1, K - 1))) for _ in range(rng.randint(1, 60))]
        if max(ms) + 1 > K: continue
        falta = K * x + comb(x, 2) - sum(comb(mm + 1, 2) for mm in ms)
        if falta < 0: continue
        ms += [1] * falta
    try:
        run = dprima(K, x, ms)
    except AssertionError:
        continue
    for o in (list(range(len(run["cadenas"]))), sorted(range(len(run["cadenas"])), key=lambda i: run["cadenas"][i][0])):
        med = medidas(K, x, run, pisos(K, x, run["cadenas"], o, "cola")); tot += 1
        if any(med["r"][j] < med["phi"][j] for j in range(1, x + 1)):
            viol += 1; ej = ej or (K, x, sorted(ms)[-6:])
print("sin O2: violaciones", viol, "de", tot, "ejemplo", ej)
