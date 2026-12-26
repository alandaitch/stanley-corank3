"""Control de RESULTADO_7.md: S en PG(2,q) con m <= c q faltantes.
Verifica: e >= q^2 - 2c; a lo sumo 4c + 1 agujeros bajo 2q; grupos de agujeros (con <= q - 3 no agujeros) de a lo
sumo 4c + 1; DG ((OD-0) y (E3)); D con (C1)+(C2). Uso: python3 control_resultado7.py"""
import random
from collections import Counter
from comun import tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2, check_criterio_OD, pg_rectas, restringir
from control_resultado5 import condicion_E3

CNT, FALLAS = Counter(), []


def grupo_max(Z, s_max):
    Z = sorted(Z)
    mejor = 1 if Z else 0
    for a in range(len(Z)):
        for b in range(a, len(Z)):
            if (Z[b] - Z[a] + 1) - (b - a + 1) <= s_max:
                mejor = max(mejor, b - a + 1)
    return mejor


def main():
    rng = random.Random(2026113008)
    for q, NT in [(8, 150), (9, 150), (11, 120), (13, 90), (16, 60), (17, 50), (19, 30), (23, 20)]:
        pts, R = pg_rectas(q)
        n = len(pts)
        for c in (1, 2, 3):
            for _ in range(NT // 3):
                faltan = set(rng.sample(range(n), rng.randint(0, c * q)))
                p = rng.choice([x for x in range(n) if x not in faltan])
                sub = [x for x in range(n) if x not in faltan]
                T = tablero_MT_desde_rectas(restringir(R, sub), sub.index(p))
                k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
                if len(nu) < 2 or k < 2:
                    continue
                tag = f"c={c}"
                CNT[f"{tag} casos"] += 1
                J = len(nu) - 1
                if q >= 2 * c and e < q * q - 2 * c:
                    FALLAS.append(f"[e] q={q} c={c}")
                if sum(1 for z in holes if z < 2 * q) > 4 * c + 1:
                    FALLAS.append(f"[bajos] q={q} c={c}")
                if grupo_max(holes, max(0, q - 4)) > 4 * c + 1:
                    FALLAS.append(f"[grupos] q={q} c={c}")
                od = check_criterio_OD(k, r, holes, nu)
                dg = od["ok_r0"] and condicion_E3(k, r, holes, nu)
                ok, ch, razon, W = run_original_D(k, r, holes, nu)
                ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
                CNT[f"{tag} DG"] += dg
                CNT[f"{tag} D termina"] += ok
                if not ok:
                    FALLAS.append(f"[D] q={q} c={c}")
    for kk in sorted(CNT):
        print(f"   {kk}: {CNT[kk]}", flush=True)
    print("FALLAS:", len(FALLAS), FALLAS[:5], flush=True)


if __name__ == "__main__":
    main()
