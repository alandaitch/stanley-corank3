"""Familia F2 en PG(2,q): S = {p} u L_0 u R_2 u X, con L_0, R_2 rectas completas por p y X fuera de ellas.
Toda recta sin p corta a L_0 y a R_2: e = q^2. Siempre en el subcaso (g_1 = q >= J + 1).
Modos de X: 'azar' (densidad), 'rectas' (union de t rectas sin p, recortadas), 'rayos' (puntos en pocos rayos),
'mixto' (rectas + puntos sueltos)."""
import sys
import random
from collections import Counter
from comun import (pg_rectas, restringir, tablero_MT_desde_rectas, en_subcaso, run_original_D,
                   verify_chains_C1_C2, check_criterio_OD, es_espacio_lineal)


def base(q):
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    por_p = [l for l in R if p in l]
    L0, R2 = por_p[0], por_p[1]
    otros_rayos = por_p[2:]
    sin_p = [l for l in R if p not in l]
    fuera = [x for x in range(len(pts)) if x not in L0 and x not in R2]
    return pts, R, p, L0, R2, otros_rayos, sin_p, fuera


def genera_X(q, modo, rng, B):
    pts, R, p, L0, R2, otros_rayos, sin_p, fuera = B
    fuera_set = set(fuera)
    if modo == "azar":
        dens = rng.choice([0.05, 0.1, 0.2, 0.3, 0.5, 0.7])
        return [x for x in fuera if rng.random() < dens]
    if modo == "rectas":
        t = rng.randint(1, max(1, q // 2 + 1))
        X = set()
        for l in rng.sample(sin_p, t):
            frac = rng.choice([1.0, 1.0, 0.8, 0.6])
            X |= {x for x in l if x in fuera_set and rng.random() < frac}
        return sorted(X)
    if modo == "rayos":
        nr = rng.randint(1, max(1, len(otros_rayos) // 2))
        X = set()
        for l in rng.sample(otros_rayos, nr):
            frac = rng.choice([1.0, 0.7, 0.4])
            X |= {x for x in l if x in fuera_set and rng.random() < frac}
        # algunos puntos sueltos
        X |= {x for x in fuera if rng.random() < 0.03}
        return sorted(X)
    if modo == "mixto":
        X = set()
        for l in rng.sample(sin_p, rng.randint(1, 3)):
            X |= {x for x in l if x in fuera_set}
        nr = rng.randint(0, 2)
        for l in rng.sample(otros_rayos, nr):
            X |= {x for x in l if x in fuera_set and rng.random() < 0.7}
        X |= {x for x in fuera if rng.random() < rng.choice([0.0, 0.05, 0.1])}
        return sorted(X)
    raise ValueError(modo)


def corre(q, modo, NT, semilla, verbose=False):
    rng = random.Random(semilla)
    B = base(q)
    pts, R, p, L0, R2 = B[:5]
    cnt = Counter()
    peor = None
    peor_crit = None
    for _ in range(NT):
        X = genera_X(q, modo, rng, B)
        sub = sorted(set(L0) | set(R2) | set(X))
        L = restringir(R, sub)
        ip = sub.index(p)
        T = tablero_MT_desde_rectas(L, ip)
        if not en_subcaso(T):
            cnt["fuera_subcaso"] += 1
            continue
        k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
        ok, ch, razon, W = run_original_D(k, r, holes, nu)
        ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
        cnt["casos"] += 1
        if not ok:
            cnt["FALLA_D"] += 1
            print("FALLA D", q, modo, "rays", T["rays"], "tam", sorted(T["tam"], reverse=True)[:8], razon, flush=True)
            continue
        c = check_criterio_OD(k, r, holes, nu)
        cnt["OD0"] += c["ok_r0"]
        cnt["OD1"] += c["ok_r1"]
        cnt["OD2"] += c["ok_desc"]
        cnt["OD"] += c["ok_od"]
        marg = T["e"] - W
        if peor is None or marg < peor[0]:
            peor = (marg, len(sub), T["rays"][:5], T["e"], W)
        mc = min(c["mr1"], c["md"])
        if peor_crit is None or mc < peor_crit[0]:
            peor_crit = (mc, c["mr1"], c["md"], len(sub), T["rays"][:5], nu[:5])
    print(f"q={q} modo={modo} NT={NT}: {dict(cnt)} peor e-W={peor} peor margen criterio={peor_crit}", flush=True)
    return cnt


if __name__ == "__main__":
    q = int(sys.argv[1]); NT = int(sys.argv[2])
    for modo in sys.argv[3].split(","):
        corre(q, modo, NT, q * 7919 + sum(map(ord, modo)))
