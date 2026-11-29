# Teorema A, Proposiciones 1 y 3 y Corolario 4 en espacios grandes: subconjuntos de PG(2,q), redes,
# planos completos y afines, y datos numéricos sin geometría (sólo corridas terminadas de D').
import sys, random, time, itertools
from math import comb
from rv_core import dprima, pisos, medidas, chequear
from rv_geo import pg2, ag2_red, completar, perfil

modo = sys.argv[1]
semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 1
segundos = float(sys.argv[3]) if len(sys.argv) > 3 else 60
rng = random.Random(semilla)
t0 = time.time()
casos = fallas = noterm = 0
peor = {}


def correr(K, x, ms, etiqueta):
    global casos, fallas, noterm
    Jv = max(ms) - 1 if ms else 0
    for var in ("literal", "recorte"):
        try:
            run = dprima(K, x, ms, var)
        except AssertionError:
            noterm += 1
            continue
        nc = len(run["cadenas"])
        ords = list(itertools.permutations(range(nc))) if nc <= 4 else \
            [list(range(nc)), sorted(range(nc), key=lambda i: -run["cadenas"][i][0])] + \
            [rng.sample(range(nc), nc) for _ in range(4)]
        for o in ords:
            for o2 in ("ultima_medio", "primera_medio"):
                fl = pisos(K, x, run["cadenas"], list(o), o2)
                med = medidas(K, x, run, fl)
                f = chequear(K, x, ms, run, fl, med, max(Jv, 0))
                casos += 1
                if f:
                    fallas += 1
                    if fallas <= 5:
                        print("FALLA", etiqueta, K, x, var, f[:3], flush=True)
                key = "W-cota_chica" if run["nres"] <= Jv else "W-cota"
                val = med["W"] - (x // 2 + comb(max(Jv, 0) + (0 if run["nres"] <= Jv else 1), 2))
                if key not in peor or val > peor[key][0]:
                    peor[key] = (val, etiqueta, K, x)


if modo == "pg":
    planos = {q: pg2(q) for q in (3, 5, 7, 11)}
    while time.time() - t0 < segundos:
        q = rng.choice((5, 7, 7, 11))
        pts, lines = planos[q]
        k = rng.randint(10, min(len(pts), 70))
        sub = set(rng.sample(range(len(pts)), k))
        idx = {p: i for i, p in enumerate(sorted(sub))}
        LS = [frozenset(idx[p] for p in y if p in idx) for y in lines]
        LS = [y for y in LS if len(y) >= 2]
        if any(len(y) == k for y in LS):
            continue
        big = max(len(y) for y in LS)
        L0 = rng.choice([y for y in LS if len(y) == big])
        K, x, ms = perfil(k, LS, L0)
        correr(K, x, ms, ("pg", q, k))
        # versión S°: t puntos virtuales
        t = rng.randint(1, 4)
        ms2 = [mm for mm in ms] + [1] * (t * x)
        if K + t >= max(ms + [1]) + 1:
            correr(K + t, x, ms2, ("pg°", q, k, t))
elif modo == "redes":
    for q in (5, 7, 11):
        for r in range(2, q + 2):
            m, largas, por = ag2_red(q, r)
            LS = completar(m, [tuple(sorted(y)) for y in largas])
            L0 = [y for y in LS if len(y) == max(len(z) for z in LS)][0]
            K, x, ms = perfil(m, LS, L0)
            correr(K, x, ms, ("red", q, r))
    for q in (3, 5, 7, 11):
        pts, lines = pg2(q)
        m = len(pts)
        correr(q + 1, m - q - 1, [q] * (len(lines) - 1), ("PG", q))
        # afín: quitar una recta
        correr(q, q * q - q, [q - 1] * (q * q + q - 1), ("AG", q))
elif modo == "num":
    # datos numéricos: rectas secundarias arbitrarias con K >= J+2; sólo corridas terminadas
    while time.time() - t0 < segundos:
        x = rng.randint(2, 40)
        K = rng.randint(2, 30)
        nb = rng.randint(1, 60)
        mmax = rng.randint(1, max(1, K - 1))
        ms = [rng.randint(1, mmax) for _ in range(nb)]
        if max(ms) + 1 > K:
            continue
        # identidad de pares (Lema 1 de INF): sum C(m_L+1,2) = K x + C(x,2); se completa con rectas de dos puntos
        falta = K * x + comb(x, 2) - sum(comb(mm + 1, 2) for mm in ms)
        if falta < 0:
            continue
        ms = ms + [1] * falta
        correr(K, x, ms, ("num", K, x, tuple(sorted(ms))[-5:]))
print("modo", modo, "casos", casos, "fallas", fallas, "no terminadas", noterm)
print("máximo de W - cota (debe ser <= 0):", peor)
