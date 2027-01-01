"""Parte 2: busqueda adversaria con p fuera de toda recta maxima.
S = {p} u L_0' u Y en PG(2,q): L_0' es la recta x-axis por p sin d0 puntos; Y fuera de L_0.
Se exige g_1 < J + 1 (alguna recta sin p mas larga que la recta mas larga por p).
Objetivo (modo 'od'): margen del criterio OD (min de mr1 y md). Objetivo (modo 'd'): margen de Fase II de D.
Informa toda falla de D y todo caso donde falla OD.
Uso: python3 parte2_descenso.py q d0 reinicios semilla modo"""
import sys
import random
from comun import (pg_rectas, restringir, tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD)
from fase1 import fase1


def evalua(R, base, Y, p, modo):
    sub = sorted(set(base) | set(Y))
    L = restringir(R, sub)
    if max(len(x) for x in L) == len(sub):
        return None, None
    T = tablero_MT_desde_rectas(L, sub.index(p))
    J = len(T["nu"]) - 1
    if J < 1 or T["r"] >= J + 1 or T["k"] < 2:
        return None, None
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    if not ok:
        return -10 ** 6, T
    if modo == "od":
        c = check_criterio_OD(k, r, holes, nu)
        return min(c["mr1"], c["md"]), T
    F = fase1(k, r, holes, nu)
    if F["fase2"]:
        return e - F["W"] - F["Dp"], T
    return e - W, T


def main():
    q = int(sys.argv[1]); d0 = int(sys.argv[2]); reinicios = int(sys.argv[3]); semilla = int(sys.argv[4])
    modo = sys.argv[5]
    rng = random.Random(semilla)
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    por_p = [l for l in R if p in l]
    L0 = sorted(por_p[0])
    sin_p = [l for l in R if p not in l]
    otros = [x for x in range(len(pts)) if x not in por_p[0]]
    peor = None
    for _ in range(reinicios):
        quitar = rng.sample([x for x in L0 if x != p], d0)
        base = [x for x in L0 if x not in quitar]
        Y = set()
        for l in rng.sample(sin_p, rng.choice([1, 1, 2])):
            Y |= {x for x in l if x not in por_p[0]}
        for l in rng.sample(por_p[1:], rng.choice([0, 1, 1, 2])):
            Y |= {x for x in l if x != p and rng.random() < rng.choice([0.5, 0.8])}
        Y |= {x for x in otros if rng.random() < rng.choice([0.0, 0.03, 0.06])}
        val, T = evalua(R, base, Y, p, modo)
        if val is None:
            continue
        while True:
            mejor = (val, None)
            for x in otros:
                Y2 = set(Y) ^ {x}
                if len(Y2) < 3:
                    continue
                v2, T2 = evalua(R, base, Y2, p, modo)
                if v2 is not None and v2 < mejor[0]:
                    mejor = (v2, x)
            if mejor[1] is None:
                break
            Y ^= {mejor[1]}
            val, T = evalua(R, base, Y, p, modo)
            if val <= -10 ** 6:
                print("FALLA D:", q, d0, sorted(pts[x] for x in base + sorted(Y)), flush=True)
                return
        if peor is None or val < peor[0]:
            peor = (val, T["rays"][:8], T["k"], T["r"], len(T["nu"]) - 1, sorted(T["tam"], reverse=True)[:6], T["e"])
            if modo == "od" and val <= 0:
                print("  OD falla:", q, d0, peor, "puntos:", sorted(pts[x] for x in base + sorted(Y)), flush=True)
    print(f"q={q} d0={d0} modo={modo} reinicios={reinicios}: peor margen={peor}", flush=True)


if __name__ == "__main__":
    main()
