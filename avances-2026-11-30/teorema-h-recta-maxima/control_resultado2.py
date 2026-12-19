"""Control de los enunciados de RESULTADO_2.md.

  [M]   Lema M: al comenzar la Fase II, mu <= beta_1 - [el nivel 2 salio con resto > 0].
  [MU]  Lema MU: con q_1 >= 2 y (RK), mu = beta_1 + rho_2 - k [rho_2 > 0], con rho_2 = nu_2 mod k.
  [HC1] Corolario HC1: (HM), q_1 = 2, (RK) y k <= 2 g_2 + 1 implican que D termina.
  [HC]  Teorema HC general: (HM), q_1 >= 2, (RK) y E >= h(J-1) + (q_1-1)(J-q_1) + C(q_1-1,2) + k,
        con E = max(g_1 g_2, techo((g_1 k - nu_2)/2)), implican que D termina.
        Se controla la cota de W' de la prueba y que la hipotesis implica e >= W' + k.
  [R2]  Lema R2 (fuera del subcaso): ofertas de la ronda 1 iguales a k^r, k-1, k-2, ...; la ronda 1 es valida.
Fuentes: catalogo m <= 10, PG(2,q) al azar, familia F2 en PG(2,q), espacios abstractos al azar.
Uso: python3 control_resultado2.py"""
import random
from bisect import bisect_left
from collections import Counter
from comun import (catalogo, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   pg_rectas, restringir)
from fase1 import fase1
from explora_f2 import base, genera_X
from abstracto import genera
from caza_abstracta import parametros

CNT = Counter()
FALLAS = []


def falla(msg):
    FALLAS.append(msg)
    print("FALLA:", msg, flush=True)


def hasta_fase2(k, r, holes, nu):
    """Corre D hasta el comienzo de la Fase II. Devuelve (mu, rho2_salida, W) o None si no hay Fase II."""
    hs = set(holes)
    free = sorted([k] * r + [l for l in range(1, k) if l not in hs])
    nu = list(nu)
    p = len(nu) - 1
    rho2 = 0
    W = 0
    while p >= 1:
        while p >= 1 and nu[p] == 0:
            p -= 1
        if p == 0:
            return None
        if p == 1:
            return nu[1], rho2, W
        f = [free[-(i + 1)] for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= f[q + 1]:
            q += 1
        if q >= 1:
            W += f[0] - f[1]
            for i in range(1, q + 1):
                nu[i] -= f[i]
            del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            v = nu[i]
            if i == 2:
                rho2 = v
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, v)
                W += free[pos] - v
                del free[pos]
            nu[i] = 0
        p = q
    return None


def control(T, etiqueta):
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    h = len(holes)
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    CNT["casos"] += 1
    CNT["D_ok"] += ok
    if not ok:
        falla(f"D no termina: {etiqueta}")
        return
    sub = en_subcaso(T)
    if not sub:
        # [R2]
        hs = set(holes)
        filas = sorted([k] * r + [l for l in range(1, k) if l not in hs], reverse=True)[:J + 1]
        esperado = ([k] * r + [k - j for j in range(1, J + 2)])[:J + 1]
        if filas != esperado:
            falla(f"[R2] ofertas: {etiqueta}")
        CNT["R2_ok"] += 1
    res = hasta_fase2(k, r, holes, nu) if J >= 2 else None
    if res is not None:
        mu, rho2, Wp = res
        beta1 = nu[1] - nu[2]
        if mu > beta1 - (1 if rho2 > 0 else 0):
            falla(f"[M] {etiqueta}")
        CNT["M_ok"] += 1
    if not sub or J < 2 or nu[2] < k:
        return
    q1 = sum(1 for i in range(1, J + 1) if nu[i] >= k)
    F = fase1(k, r, holes, nu)
    if not F["todo_k"]:
        CNT["q1>=2 fuera de RK"] += 1
        return
    CNT["q1>=2 RK"] += 1
    if res is not None:
        mu = res[0]
        rho2 = nu[2] % k
        pred = (nu[1] - nu[2]) + rho2 - (k if rho2 > 0 else 0)
        if mu != pred:
            falla(f"[MU] {etiqueta}: mu={mu} pred={pred}")
        CNT["MU_ok"] += 1
    g1, g2 = r, h + 1
    cota = h * (J - 1) + (q1 - 1) * (J - q1) + (q1 - 1) * (q1 - 2) // 2
    if F["fase2"] and F["W"] > cota:
        falla(f"[HC*] cota de W': {etiqueta}")
    if g1 * g2 >= cota + k:
        CNT["HC_solo_g1g2_hip"] += 1
    E = max(g1 * g2, -(-(g1 * k - nu[2]) // 2))
    if e < E:
        falla(f"[G] e < E: {etiqueta}")
    if E >= cota + k:
        CNT["HC_hip"] += 1
        if F["fase2"] and e < F["W"] + k:
            falla(f"[HC] e < W' + k con la hipotesis: {etiqueta}")
    if q1 == 2 and k <= 2 * g2 + 1:
        CNT["HC1_hip"] += 1
        if g1 * g2 < cota + k:
            falla(f"[HC1] hipotesis sin la desigualdad: {etiqueta}")


def main():
    rng = random.Random(2026120102)
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if len(T["nu"]) > 1 and T["k"] >= 2:
                control(T, f"cat m={m}")
    print("catalogo:", dict(sorted(CNT.items())), flush=True)
    for q, M, NT in [(5, 18, 200), (7, 28, 150), (7, 40, 100), (8, 40, 80), (9, 50, 60), (11, 70, 40)]:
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
                if len(T["nu"]) > 1 and T["k"] >= 2:
                    control(T, f"PG({q}) M={M}")
    print("+ PG al azar:", dict(sorted(CNT.items())), flush=True)
    for q in (5, 7, 8, 9, 11, 13, 16, 17):
        B = base(q)
        pts, R, p, L0, R2 = B[:5]
        for _ in range(250 if q <= 11 else 120):
            X = genera_X(q, rng.choice(["azar", "rectas", "rayos", "mixto", "mixto"]), rng, B)
            sub = sorted(set(L0) | set(R2) | set(X))
            L = restringir(R, sub)
            T = tablero_MT_desde_rectas(L, sub.index(p))
            if len(T["nu"]) > 1:
                control(T, f"F2 q={q}")
    print("+ F2:", dict(sorted(CNT.items())), flush=True)
    for _ in range(3000):
        modo = rng.choice(["sq", "mixto", "denso"])
        g1, G, nl, tl, ntri, fm = parametros(rng, modo)
        tl = [s for s in tl if s <= g1 + 1] or [3]
        m, L = genera(rng, g1, G, nl, tl, ntri, forzar_max=fm)
        T = tablero_MT_desde_rectas(L, 0)
        if len(T["nu"]) > 1 and T["k"] >= 2:
            control(T, f"abstracto {modo}")
    print("+ abstractos:", dict(sorted(CNT.items())), flush=True)
    print("FALLAS:", len(FALLAS))


if __name__ == "__main__":
    main()
