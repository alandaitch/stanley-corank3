"""Mapa de los casos con nu_2 >= k (q_1 >= 2) en la familia F2 (mismas semillas que explora_f2.py).
Para cada caso: regimen k (RK), criterio OD, niveles p donde falla OD-1, Teorema B y margen exacto de Fase II.
Uso: python3 mapa_od.py"""
import math
import random
from bisect import bisect_left
from collections import Counter
from comun import restringir, tablero_MT_desde_rectas, en_subcaso, check_criterio_OD, run_original_D
from control_teorema_od import _c_max_table
from explora_f2 import base, genera_X
from fase1 import fase1
from cobertura_criterios import criterio_B


def od1_por_p(k, r, holes, nu):
    """Margen e - RHS de (OD-1) para cada p (misma cuenta que check_criterio_OD)."""
    J = len(nu) - 1
    h_set = set(holes)
    rows = sorted([k] * r + [l for l in range(1, k) if l not in h_set])
    e = sum(rows) - (2 * nu[1] + sum(nu[2:]))
    f1 = [rows[-(i + 1)] for i in range(J + 1)]
    q1 = 0
    while q1 < J and nu[q1 + 1] >= f1[q1 + 1]:
        q1 += 1
    W1 = (f1[0] - f1[1]) if q1 >= 1 else 0
    rem = rows[:len(rows) - (q1 + 1)] if q1 >= 1 else rows[:]
    res = []
    for i in range(q1 + 1, J + 1):
        v = nu[i]
        pos = bisect_left(rem, v)
        w = rem[pos]
        del rem[pos]
        W1 += w - v
        res.append(w)
    nu1 = [0] + [nu[i] - f1[i] for i in range(1, q1 + 1)]
    while q1 >= 1 and nu1[q1] == 0:
        q1 -= 1
    if q1 == 0:
        return {}
    top = rem[-1]
    lim = k if top == k else top + 1
    h2 = sorted(z for z in (h_set | set(res)) if z < lim)
    nh2 = [l for l in range(1, lim) if l not in set(h2)]
    h2_low = len(h2) if q1 > len(nh2) else sum(1 for z in h2 if z < nh2[q1 - 1])
    c2 = _c_max_table(h2, q1)
    rk = sum(1 for x in rem if x == k)
    sub = k if (rk >= 2 and nu1[1] >= k) else 0
    kap = min(k // 2, len(rem) // 2, math.isqrt(max(0, nu1[1] - 1 - sub)))
    out = {}
    for p in range(1, q1 + 1):
        rhs = (W1 + kap + q1 * (q1 - 1) // 2 - p * (p - 1) // 2 - p + (len(h2) - h2_low) + p * h2_low
               + sum(c2[1:q1 - p + 1]))
        out[p] = e - rhs
    return out


def main():
    cnt = Counter()
    detalles = []
    plan = [(q, 300, m) for q in (5, 7, 9, 11) for m in ("azar", "rectas", "rayos", "mixto")]
    plan += [(q, 400, "mixto") for q in (13, 16, 17)]
    for q, NT, modo in plan:
        rng = random.Random(q * 7919 + sum(map(ord, modo)))
        B = base(q)
        pts, R, p, L0, R2 = B[:5]
        for _ in range(NT):
            X = genera_X(q, modo, rng, B)
            sub = sorted(set(L0) | set(R2) | set(X))
            L = restringir(R, sub)
            T = tablero_MT_desde_rectas(L, sub.index(p))
            if not en_subcaso(T):
                continue
            k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
            J = len(nu) - 1
            if J < 2 or nu[2] < k:
                continue
            cnt["nu2>=k"] += 1
            F = fase1(k, r, holes, nu)
            c = check_criterio_OD(k, r, holes, nu)
            rk = F["todo_k"]
            b, bp, _ = criterio_B(k, r, holes, nu, e)  # _ trae W_K en el detalle
            ok = run_original_D(k, r, holes, nu)[0]
            cnt["D_termina"] += ok
            cnt[("RK", rk)] += 1
            cnt[("RK", rk, "OD", c["ok_od"])] += 1
            if rk:
                cnt[("RK", True, "B", b)] += 1
                cnt[("RK", True, "B_exacto", bp)] += 1
                wk = int(_.split("W_K=")[1].split()[0])
                cnt["min (e - W_K - k) en RK"] = min(cnt.get("min (e - W_K - k) en RK", 10 ** 9), e - wk - k)
                if F["fase2"]:
                    marg = e - F["W"] - F["Dp"]
                    cnt["min_margen_faseII_RK"] = min(cnt.get("min_margen_faseII_RK", 10 ** 9), marg)
            if F["fase2"]:
                cnt["min (e - W' - x1') en Fase II"] = min(cnt.get("min (e - W' - x1') en Fase II", 10 ** 9),
                                                         e - F["W"] - F["x1"])
            if not c["ok_od"]:
                m = od1_por_p(k, r, holes, nu)
                malos = sorted(pp for pp, v in m.items() if v <= 0)
                cnt[("OD-1 falla en p", tuple(malos))] += 1
                cnt[("OD falla", "B", b)] += 1
                cnt[("OD falla", "B_exacto", bp)] += 1
                detalles.append((q, T["rays"][:6], k, J, len(holes), e, rk, malos, b, bp,
                                 (e - F["W"] - F["Dp"]) if F["fase2"] else None))
    for kk in sorted(cnt, key=str):
        print(kk, cnt[kk])
    print("\nCasos donde falla OD (q, rayos, k, J, h, e, RK, p con OD-1 <= 0, B cota, B exacto, margen Fase II):")
    for d in detalles:
        print("  ", d)


if __name__ == "__main__":
    main()
