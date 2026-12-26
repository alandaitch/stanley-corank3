"""Control de los enunciados de RESULTADO_5.md.

Familia F(q): S = plano de orden q menos dos rectas l, l' y un punto y de la recta po (o = l n l').
  [TAB]  Tablero explicito: k = q(q-2), r = q-2, Z = {q, 2q, ..., (q-3)q}, J = q-2, e = q^2-2 y tamanos de rectas.
         Se compara con la geometria real en PG(2,q), q in {4, 5, 7, 8, 9}.
  [OD0]  Formula cerrada del margen de (OD-0): e - kappa_0 - (q^2 - q - 8)/2 > 0.
  [DGEN] (D-gen) del Lema OD-2 para 2 <= i <= q_1 = q - 3, con la cota c_2(i) < 1 + q^1.5.
  [D]    D original termina con (C1)+(C2) y el criterio OD vale, 4 <= q <= 64.
  [DS]   Teorema DS (huecos espaciados): (E1) min Z > J y saltos de torre >= J; (E2) e > kappa_0 + C(J,2) + h + J - 2;
         (E3) d_i - [i >= r] >= 1 + c*(i) + h + J - i para 2 <= i <= q_1. Implican OD y que D termina.
  [DG]   Criterio DG: (OD-0) sin ronda 1 y (E3). Es cerrado e implica OD.
Medicion: en restricciones densas al azar de PG(2,q), q >= 8: (OD-0) sin ronda 1, OD-2, OD, DS y DG.
Uso: python3 control_resultado5.py"""
import math
import random
from collections import Counter
from comun import (tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2, check_criterio_OD, nu_from_ms,
                   pg_rectas, restringir)
from parte2_mide import fuera_subcaso

CNT = Counter()
FALLAS = []


def falla(msg):
    FALLAS.append(msg)
    print("FALLA:", msg, flush=True)


def tablero_F(q):
    k = q * (q - 2)
    holes = [q * (q - 2 - c) for c in range(1, q - 2)]
    tam = [q] * (q - 2) + [q - 1] * (q * q - 2 * q) + [q - 2] * q
    nu = nu_from_ms([t - 1 for t in tam])
    return k, q - 2, holes, nu, len(tam)


def geometria_F(q):
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    por_p = [l for l in R if p in l]
    l1, l2 = [l for l in R if p not in l][:2]
    o = next(iter(l1 & l2))
    po = next(l for l in por_p if o in l)
    y = next(x for x in po if x not in (p, o))
    quitar = set(l1) | set(l2) | {y}
    sub = [x for x in range(len(pts)) if x not in quitar]
    return tablero_MT_desde_rectas(restringir(R, sub), sub.index(p))


def c2(i, nu1):
    c = 0
    while (c + 1) + (i + 1) * (c + 1) * c // 2 <= nu1 - 1:
        c += 1
    return c


def condicion_E3(k, r, holes, nu):
    J = len(nu) - 1
    h = len(holes)
    f = (sorted([k] * r + [l for l in range(1, k) if l not in set(holes)], reverse=True) + [0] * (J + 1))[:J + 1]
    q1 = 0
    while q1 < J and nu[q1 + 1] >= f[q1 + 1]:
        q1 += 1
    for i in range(2, q1 + 1):
        ci = c2(i, nu[i] - f[i])
        if nu[i - 1] - nu[i] - (1 if i >= r else 0) < 1 + ci + h + J - i:
            return False
    return True


def criterio_DS(k, r, holes, nu, e):
    """Teorema DS. Devuelve (vale, motivo)."""
    J = len(nu) - 1
    h = len(holes)
    Z = sorted(holes)
    if Z and (Z[0] <= J or any(Z[j + 1] - Z[j] < J for j in range(len(Z) - 1))):
        return False, "E1"
    kap0 = min(k // 2, math.isqrt(max(0, nu[1] - 1 - (k if (r >= 2 and nu[1] >= k) else 0))))
    if not e > kap0 + J * (J - 1) // 2 + h + J - 2:
        return False, "E2"
    f = (sorted([k] * r + [l for l in range(1, k) if l not in set(holes)], reverse=True) + [0] * (J + 1))[:J + 1]
    q1 = 0
    while q1 < J and nu[q1 + 1] >= f[q1 + 1]:
        q1 += 1
    for i in range(2, q1 + 1):
        ci = c2(i, nu[i] - f[i])
        if nu[i - 1] - nu[i] - (1 if i >= r else 0) < 1 + ci + h + J - i:
            return False, "E3"
    return True, ""


def main():
    for q in (4, 5, 7, 8, 9):
        T = geometria_F(q)
        k, r, holes, nu, e = tablero_F(q)
        if (T["k"], T["r"], T["holes"], T["nu"], T["e"]) != (k, r, holes, nu, e):
            falla(f"[TAB] q={q}")
        if sorted(T["tam"]) != sorted([q] * (q - 2) + [q - 1] * (q * q - 2 * q) + [q - 2] * q):
            falla(f"[TAB tamanos] q={q}")
        CNT["TAB geometria = formula"] += 1
    for q in range(4, 65):
        k, r, holes, nu, e = tablero_F(q)
        J = q - 2
        if nu[1] != q ** 3 - 3 * q * q - 2 * q + 4 or e != q * q - 2:
            falla(f"[TAB nu_1] q={q}")
        # (OD-0): margen en p = 1 con h_0 = 0 y c_0(s) = 1
        kap0 = min(k // 2, math.isqrt(max(0, nu[1] - 1 - k)))
        if not (2 * e > 2 * kap0 + q * q - q - 8):
            falla(f"[OD0] q={q}")
        od = check_criterio_OD(k, r, holes, nu)
        # q_1 y (D-gen)
        f = sorted([k] * r + [l for l in range(1, k) if l not in set(holes)], reverse=True)[:J + 1]
        q1 = 0
        while q1 < J and nu[q1 + 1] >= f[q1 + 1]:
            q1 += 1
        if q1 != q - 3:
            falla(f"[q_1] q={q}")
        for i in range(2, q1 + 1):
            ci = c2(i, nu[i] - k)
            if not ci < 1 + q ** 1.5:
                falla(f"[c_2] q={q} i={i}")
            if not (e >= 1 + ci + (q - 2) + (q1 - i)):
                falla(f"[DGEN] q={q} i={i}")
        ok, ch, razon, W = run_original_D(k, r, holes, nu)
        ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
        if not ok or not od["ok_od"] or not od["ok_r0"]:
            falla(f"[D/OD] q={q}")
        CNT["F(q), 4 <= q <= 64: D termina, OD-0 y OD valen"] += 1
        ds, mot = criterio_DS(k, r, holes, nu, e)
        CNT[f"F(q): DS vale" if ds else f"F(q): DS falla por {mot}"] += 1
        if q in (8, 16, 32, 64):
            print(f"   q={q}: k={k} J={J} e={e} q_1={q1} margen OD-0={od['mr0']} margen OD-2={od['md']}", flush=True)
    # medicion en restricciones densas al azar
    rng = random.Random(2026113006)
    for q, M, NT in [(8, 40, 120), (9, 50, 100), (11, 70, 60), (13, 100, 30), (13, 140, 20)]:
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
                if not fuera_subcaso(T):
                    continue
                od = check_criterio_OD(T["k"], T["r"], T["holes"], T["nu"])
                tag = f"PG({q}) M={M}"
                CNT[f"azar {tag}: casos"] += 1
                CNT[f"azar {tag}: OD-0 sin ronda 1"] += od["ok_r0"]
                CNT[f"azar {tag}: OD-2"] += od["ok_desc"]
                CNT[f"azar {tag}: OD"] += od["ok_od"]
                ds, mot = criterio_DS(T["k"], T["r"], T["holes"], T["nu"], T["e"])
                CNT[f"azar {tag}: DS" if ds else f"azar {tag}: DS falla por {mot}"] += 1
                if ds and not od["ok_od"]:
                    falla(f"[DS sin OD] {tag}")
                dg = od["ok_r0"] and condicion_E3(T["k"], T["r"], T["holes"], T["nu"])
                CNT[f"azar {tag}: DG"] += dg
                if dg and not od["ok_od"]:
                    falla(f"[DG sin OD] {tag}")
    for kk in sorted(CNT):
        print(f"   {kk}: {CNT[kk]}", flush=True)
    print("FALLAS:", len(FALLAS), flush=True)


if __name__ == "__main__":
    main()
