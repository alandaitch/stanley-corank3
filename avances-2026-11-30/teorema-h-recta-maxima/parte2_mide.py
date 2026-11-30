"""Parte 2: p fuera de toda recta maxima (g_1 < J + 1). Tablero MT (L_0 = recta mas larga por p).
Mide, por fuente: D original y (C1)+(C2); criterio OD; estructura de la ronda 1 (ofertas k^r, k-1, k-2, ...);
q_1 (prefijo pagado en la ronda 1); margen de Fase II; Conjetura F (e >= W' + x_1' al comenzar la Fase II).
Uso: python3 parte2_mide.py"""
import random
from collections import Counter
from comun import (catalogo, tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2, check_criterio_OD,
                   pg_rectas, restringir)
from fase1 import fase1


def fuera_subcaso(T):
    J = len(T["nu"]) - 1
    return J >= 1 and T["r"] < J + 1 and T["k"] >= 2


def ronda1_ofertas(k, r, holes, J):
    hs = set(holes)
    filas = sorted([k] * r + [l for l in range(1, k) if l not in hs], reverse=True)
    return filas[:J + 1]


def ronda1_W_x1(k, r, holes, nu):
    """Ronda 1 sin (HM): devuelve (q, W_1, x_1) con x_1 la mayor fila libre al terminar la ronda."""
    from bisect import bisect_left
    J = len(nu) - 1
    hs = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in hs])
    f = [free[-(i + 1)] for i in range(J + 1)]
    q = 0
    while q < J and nu[q + 1] >= f[q + 1]:
        q += 1
    W = 0
    if q >= 1:
        W += f[0] - f[1]
        del free[len(free) - (q + 1):]
    for i in range(q + 1, J + 1):
        for _ in range(2 if i == 1 else 1):
            pos = bisect_left(free, nu[i])
            W += free[pos] - nu[i]
            del free[pos]
    return q, W, (free[-1] if free else 0)


def evalua(T, cnt, peores, etiqueta):
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    cnt["casos"] += 1
    cnt["D_termina"] += ok
    if not ok:
        print(f"  FALLA D ({etiqueta}): rays={T['rays']} tam={sorted(T['tam'], reverse=True)[:10]} {razon}", flush=True)
        return
    c = check_criterio_OD(k, r, holes, nu)
    cnt["OD"] += c["ok_od"]
    f = ronda1_ofertas(k, r, holes, J)
    esperado = [k] * r + [k - j for j in range(1, J - r + 2)]
    cnt["ronda1_k^r_k-1_..."] += (f == esperado[:J + 1])
    q1 = 0
    while q1 < J and nu[q1 + 1] >= f[q1 + 1]:
        q1 += 1
    cnt[f"q1={min(q1, 3)}"] += 1
    if q1 == 1 and nu[1] - f[1] > 0:
        _, W1, x1 = ronda1_W_x1(k, r, holes, nu)
        cnt["q1=1_con_faseII"] += 1
        cnt["q1=1: e < W_1 + x_1"] += (e < W1 + x1)
        # Teorema HF (parcial): (a) h = 0; (b) g_1 >= 3 con condiciones sobre g_2 y J
        g1, g2 = r, len(holes) + 1
        a = (len(holes) == 0)
        b = g1 >= 3 and (g2 <= g1 - 2 or (g2 == g1 - 1 and 3 * g1 >= J + 8) or (g2 == g1 and 3 * g1 >= 2 * J + 7))
        cnt["HF(a)"] += a
        cnt["HF(b)"] += b
        cnt["HF(a o b)"] += (a or b)
        if (a or b) and e < W1 + x1:
            cnt["FALLA_HF"] += 1
            print("  FALLA HF", etiqueta, T["rays"][:6], k, r, J, e, W1, x1, flush=True)
    F = fase1(k, r, holes, nu)
    if F["fase2"]:
        cnt["faseII"] += 1
        mF = e - F["W"] - F["x1"]
        cnt["conjF_viola"] += (mF < 0)
        m2 = e - F["W"] - F["Dp"]
        for nom, val in (("margen_faseII", m2), ("conjF", mF)):
            if nom not in peores or val < peores[nom][0]:
                peores[nom] = (val, etiqueta, T["rays"][:6], k, r, J, e)
    if not c["ok_od"]:
        if "OD_falla" not in peores or c["mr1"] < peores["OD_falla"][0]:
            peores["OD_falla"] = (c["mr1"], etiqueta, T["rays"][:6], k, r, J, e)


def main():
    rng = random.Random(20261201)
    # 1. catalogo
    cnt, peores = Counter(), {}
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if fuera_subcaso(T):
                evalua(T, cnt, peores, f"cat m={m}")
    print("catalogo m<=10, fuera del subcaso:", dict(cnt), flush=True)
    for kk in sorted(peores):
        print("   peor", kk, peores[kk])
    # 2. restricciones al azar de PG(2,q)
    for q, M, NT in [(4, 13, 300), (5, 18, 300), (7, 25, 200), (7, 40, 150), (8, 40, 100), (9, 50, 80),
                     (11, 60, 60), (13, 80, 40)]:
        cnt, peores = Counter(), {}
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 6):
                if sum(1 for x in L if p in x) < 2:
                    continue
                T = tablero_MT_desde_rectas(L, p)
                if fuera_subcaso(T):
                    evalua(T, cnt, peores, f"PG({q}) M={M}")
        print(f"PG(2,{q}) M={M}, fuera del subcaso:", dict(cnt), flush=True)
        for kk in sorted(peores):
            print("   peor", kk, peores[kk])
    # 3. familia G: p, una recta completa F* sin p, rayos cortos y puntos al azar
    for q, NT in [(5, 300), (7, 300), (9, 200), (11, 150), (13, 100)]:
        cnt, peores = Counter(), {}
        pts, R = pg_rectas(q)
        p = pts.index((0, 0, 1))
        por_p = [l for l in R if p in l]
        sin_p = [l for l in R if p not in l]
        otros = [x for x in range(len(pts)) if x != p]
        for _ in range(NT):
            Y = set()
            for l in rng.sample(sin_p, rng.randint(1, 3)):
                Y |= {x for x in l if rng.random() < rng.choice([1.0, 1.0, 0.8])}
            for l in rng.sample(por_p, rng.randint(0, 3)):
                Y |= {x for x in l if x != p and rng.random() < rng.choice([0.3, 0.5, 0.7])}
            Y |= {x for x in otros if rng.random() < rng.choice([0.0, 0.03, 0.08, 0.15])}
            sub = sorted(Y | {p})
            L = restringir(R, sub)
            if max(len(x) for x in L) == len(sub):
                continue
            T = tablero_MT_desde_rectas(L, sub.index(p))
            if fuera_subcaso(T):
                evalua(T, cnt, peores, f"G q={q}")
        print(f"familia G q={q}, fuera del subcaso:", dict(cnt), flush=True)
        for kk in sorted(peores):
            print("   peor", kk, peores[kk])


if __name__ == "__main__":
    main()
