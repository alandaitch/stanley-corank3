"""Ejemplos de RESULTADO_2.md.
E1: el ejemplo X1 de RESULTADO.md (PG(2,7)): Lemas M y MU, Corolario HC1.
Y16: caso de F2 en PG(2,16) en el regimen k que no cubren HC ni OD (si HB exacto). Coordenadas en GF(16)
     con la representacion de comun.py (enteros 0..15, polinomio x^4 + x + 1).
P4: casi-lapiz de 4 puntos (p fuera de la recta maxima): la Conjetura F falla y D termina.
Uso: python3 ejemplos2.py"""
from comun import (pg_rectas, restringir, tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD, es_espacio_lineal)
from fase1 import fase1
from cobertura_criterios import criterio_B, cola
from ejemplos import E1


def informe(nombre, q, coords):
    pts, R = pg_rectas(q)
    idx = {P: i for i, P in enumerate(pts)}
    sub = sorted(set(idx[P] for P in coords))
    L = restringir(R, sub)
    assert es_espacio_lineal(len(sub), L)
    T = tablero_MT_desde_rectas(L, sub.index(idx[(0, 0, 1)]))
    reporta(nombre, T)


def reporta(nombre, T):
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    h = len(holes)
    g1, g2 = r, h + 1
    q1 = sum(1 for i in range(1, J + 1) if nu[i] >= k)
    F = fase1(k, r, holes, nu)
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    print(f"\n=== {nombre} ===")
    print(f"rayos={T['rays'][:10]} k={k} r={r} J={J} h={h} e={e} q1={q1} (HM)={r >= J + 1}")
    print(f"nu={nu[1:]}  Z={sorted(holes)}")
    if J >= 2:
        beta1 = nu[1] - nu[2]
        rho2 = nu[2] % k
        print(f"beta_1={beta1} rho_2=nu_2 mod k={rho2} prediccion Lema MU={beta1 + rho2 - (k if rho2 > 0 else 0)}")
    if F["fase2"]:
        print(f"Fase II: mu={F['mu']} W'={F['W']} x1'={F['x1']} D_par={F['Dp']} S_par={F['Se']}"
              f" | Conjetura F: e - W' - x1' = {e - F['W'] - F['x1']}")
    print(f"regimen k (RK)={F['todo_k']}")
    if J >= 2 and nu[2] >= k and F["todo_k"]:
        V = [nu[i] % k for i in range(2, J + 1) if nu[i] % k]
        cota = h * (J - 1) + (q1 - 1) * (J - q1) + (q1 - 1) * (q1 - 2) // 2
        E = max(g1 * g2, -(-(g1 * k - nu[2]) // 2))
        print(f"W(V')={cola(k, holes, V)} cota de HC={cota} E={E} -> HC: {E >= cota + k} | HC1: {q1 == 2 and k <= 2 * g2 + 1}")
        print(f"HB (cota, exacto, detalle) = {criterio_B(k, r, holes, nu, e)}")
    c = check_criterio_OD(k, r, holes, nu)
    print(f"OD: OD-1={c['ok_r1']} (margen {c['mr1']}), OD-2={c['ok_desc']}")
    print(f"D termina = {ok} (W = {W})")


Y16 = [(0, 1, 0), (2, 11, 1), (3, 6, 1), (3, 10, 1), (5, 13, 1), (7, 11, 1), (8, 15, 1), (10, 11, 1), (13, 1, 1),
       (13, 2, 1), (13, 3, 1), (13, 4, 1), (13, 5, 1), (13, 6, 1), (13, 7, 1), (13, 8, 1), (13, 9, 1), (13, 10, 1),
       (13, 11, 1), (13, 12, 1), (13, 14, 1), (13, 15, 1), (14, 1, 1), (14, 11, 1), (15, 9, 1), (15, 14, 1)]


def base_f2(q):
    """p = (0,0,1); L_0 y R_2: las dos primeras rectas por p en el orden de pg_rectas."""
    pts, R = pg_rectas(q)
    p = pts.index((0, 0, 1))
    por_p = [l for l in R if p in l]
    return [pts[x] for x in sorted(set(por_p[0]) | set(por_p[1]))]


if __name__ == "__main__":
    informe("E1 = X1 de RESULTADO.md, PG(2,7)", 7, E1)
    informe("Y16: F2 en PG(2,16), fuera de HC y de OD", 16, sorted(set(base_f2(16) + Y16)))
    # casi-lapiz de 4 puntos: p y una recta {x, y, z} sin p
    L = [frozenset((1, 2, 3)), frozenset((0, 1)), frozenset((0, 2)), frozenset((0, 3))]
    reporta("P4: casi-lapiz de 4 puntos", tablero_MT_desde_rectas(L, 0))
