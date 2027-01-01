"""Control de RESULTADO_6.md.
[DD]  S en PG(2,q) con m < q/2 puntos faltantes, p en S, q >= 8: e = q^2, agujeros >= q - m y espaciados
      en q - m o mas, (OD-0) sin ronda 1, (E3), DG y D original con (C1)+(C2).
[MED] Cobertura de DG con m = (c+1) q faltantes, c in {0, 1, 2}.
Uso: python3 control_resultado6.py"""
import random
from collections import Counter
from comun import tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2, check_criterio_OD, pg_rectas, restringir
from control_resultado5 import condicion_E3

CNT, FALLAS = Counter(), []


def caso(R, n, faltan, p, tag, estricto):
    sub = [x for x in range(n) if x not in faltan]
    T = tablero_MT_desde_rectas(restringir(R, sub), sub.index(p))
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    if len(nu) < 2 or k < 2:
        return
    od = check_criterio_OD(k, r, holes, nu)
    dg = od["ok_r0"] and condicion_E3(k, r, holes, nu)
    CNT[f"{tag} casos"] += 1
    CNT[f"{tag} DG"] += dg
    if estricto:
        q, m = r, len(faltan)
        Z = sorted(holes)
        if e != q * q or Z[0] < q - m or any(Z[j + 1] - Z[j] < q - m for j in range(len(Z) - 1)):
            FALLAS.append(f"[estructura] {tag}")
        ok, ch, razon, W = run_original_D(k, r, holes, nu)
        if not dg or not (ok and verify_chains_C1_C2(k, r, holes, nu, ch)):
            FALLAS.append(f"[DD] {tag}")


def main():
    rng = random.Random(2026113007)
    for q, NT in [(8, 300), (9, 300), (11, 200), (13, 150), (16, 80), (17, 60)]:
        pts, R = pg_rectas(q)
        n = len(pts)
        for _ in range(NT):
            m = rng.randint(0, (q - 1) // 2)
            faltan = set(rng.sample(range(n), m))
            p = rng.choice([x for x in range(n) if x not in faltan])
            caso(R, n, faltan, p, f"DD q={q}", True)
        for c in (0, 1, 2):
            for _ in range(NT // 3):
                faltan = set(rng.sample(range(n), (c + 1) * q))
                p = rng.choice([x for x in range(n) if x not in faltan])
                caso(R, n, faltan, p, f"MED q={q} m={(c + 1)}q", False)
    for kk in sorted(CNT):
        print(f"   {kk}: {CNT[kk]}", flush=True)
    print("FALLAS:", len(FALLAS), FALLAS[:5], flush=True)


if __name__ == "__main__":
    main()
