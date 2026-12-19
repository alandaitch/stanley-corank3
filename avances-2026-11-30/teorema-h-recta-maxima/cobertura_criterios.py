"""Cobertura de los criterios cerrados en el subcaso r = g_1 >= J + 1.

Criterios:
  A  : Teorema A (nu_2 < k, o J = 1).
  B  : Teorema B, forma con cota (q_1 >= 2, regimen k (RK) y e >= n'(h + m' - eta) + k).
  B' : Teorema B, forma exacta (RK y e >= W(V') + k, con W(V') la suma de cola del Lema C).
  OD : Teorema OD de avances-2026-11-29/algoritmo-t (criterio cerrado con ronda 1).
Para cada caso tambien corre D original y verifica (C1)+(C2).
Uso: python3 cobertura_criterios.py"""
import random
from collections import Counter
from comun import (catalogo, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD, pg_rectas, restringir, ronda1)
from fase1 import fase1
from explora_f2 import base, genera_X
from abstracto import genera
from caza_abstracta import parametros


def cola(k, holes, vals):
    """Suma de cola del Lema C(1): desperdicio total de las salidas de vals."""
    Z = set(holes)
    a = Counter(vals)
    Q = W = 0
    for l in range(1, k):
        Q = max(0, Q + a[l] - (0 if l in Z else 1))
        W += Q
    return W


def criterio_B(k, r, holes, nu, e):
    """Teorema B. Devuelve (B_cota, B_exacto, detalle).
    B_cota  : RK y e >= n'(h + m' - eta) + k.
    B_exacto: RK y e >= W(V') + k, con W(V') la suma de cola (Lema C(1)), sin simular D."""
    J = len(nu) - 1
    if J < 2 or nu[2] < k:
        return False, False, "q1<2"
    F = fase1(k, r, holes, nu)
    if not F["todo_k"]:
        return False, False, "fuera de RK"
    V = [nu[i] % k for i in range(2, J + 1) if nu[i] % k]
    Z = set(holes)
    m = len(V)
    eta = len(set(V) & Z)
    n = m - len(set(v for v in V if v not in Z))
    cota = n * (len(holes) + m - eta)
    WK = cola(k, holes, V)
    if F["fase2"] and F["W"] != WK:
        raise AssertionError("W' distinto de la suma de cola")
    if WK > cota:
        raise AssertionError("cota de W' violada")
    return e >= cota + k, e >= WK + k, f"W_K={WK} cota={cota} e={e} k={k}"


def evalua(T, cnt, etiqueta):
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    a = (J == 1 or nu[2] < k)
    b, bp, _ = (False, False, "") if a else criterio_B(k, r, holes, nu, e)
    od = check_criterio_OD(k, r, holes, nu)["ok_od"]
    F2 = fase1(k, r, holes, nu)
    if F2["fase2"]:
        cnt["faseII"] += 1
        cnt["conjF_viola"] += (e - F2["W"] - F2["x1"] < 0)
    cnt["casos"] += 1
    cnt["D_termina"] += ok
    cnt["A"] += a
    cnt["B"] += b
    cnt["B_exacto"] += bp
    cnt["OD"] += od
    cnt["A_o_B"] += (a or b)
    cnt["A_o_B_o_OD"] += (a or b or od)
    cnt["A_o_Bexacto_o_OD"] += (a or bp or od)
    if not (a or bp or od):
        cnt["sin_cubrir"] += 1
        q1 = ronda1(k, r, holes, nu)[0]
        F = fase1(k, r, holes, nu)
        print(f"  sin cubrir ({etiqueta}): rays={T['rays'][:8]} k={k} J={J} h={len(holes)} q1={q1} "
              f"RK={F['todo_k']} e={e} holgura_faseII={e - F['W'] - F.get('Dp', 0) if F['fase2'] else None}",
              flush=True)


def main():
    rng = random.Random(4242)
    fuentes = []
    cnt = Counter()
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if en_subcaso(T):
                evalua(T, cnt, "cat")
    print("catalogo m<=10:", dict(cnt), flush=True)
    cnt = Counter()
    for q, M, NT in [(5, 18, 150), (7, 28, 120), (7, 40, 80), (8, 40, 60), (9, 50, 50), (11, 70, 30)]:
        pts, R = pg_rectas(q)
        for _ in range(NT):
            sub = rng.sample(range(len(pts)), M)
            L = restringir(R, sub)
            if max(len(x) for x in L) == M:
                continue
            for p in rng.sample(range(M), 4):
                if sum(1 for x in L if p in x) < 2:
                    continue
                T = tablero_MT_desde_rectas(L, p)
                if en_subcaso(T):
                    evalua(T, cnt, f"PG({q}) M={M}")
    print("PG(2,q) al azar:", dict(cnt), flush=True)
    cnt = Counter()
    for q in (5, 7, 8, 9, 11, 13, 16, 17):
        B = base(q)
        pts, R, p, L0, R2 = B[:5]
        for _ in range(250 if q <= 11 else 120):
            X = genera_X(q, rng.choice(["azar", "rectas", "rayos", "mixto", "mixto"]), rng, B)
            sub = sorted(set(L0) | set(R2) | set(X))
            L = restringir(R, sub)
            T = tablero_MT_desde_rectas(L, sub.index(p))
            if en_subcaso(T):
                evalua(T, cnt, f"F2 q={q}")
    print("F2 en PG(2,q):", dict(cnt), flush=True)
    cnt = Counter()
    for _ in range(4000):
        modo = rng.choice(["sq", "mixto", "denso"])
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        T = tablero_MT_desde_rectas(L, 0)
        if en_subcaso(T) and T["k"] >= 2:
            evalua(T, cnt, f"abstracto {modo}")
    print("abstracta al azar:", dict(cnt), flush=True)


if __name__ == "__main__":
    main()
