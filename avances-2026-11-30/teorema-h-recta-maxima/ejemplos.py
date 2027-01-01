"""Ejemplos documentados en RESULTADO.md, con coordenadas explicitas en PG(2,q).
E0: familia S_q (q = 5, 7): Teorema A con q_1 = 1.
E1: ejemplo ajustado en PG(2,7) hallado por descenso.py (holgura 4, salida repetida, W' > (J-1)h).
E2: ejemplo en PG(2,13) donde falla el criterio OD (con ronda 1) y D termina (Teorema B lo cubre).
Uso: python3 ejemplos.py"""
from comun import (pg_rectas, restringir, tablero_MT_desde_rectas, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD, ronda1, es_espacio_lineal)
from fase1 import fase1
from traza import traza_D
from cobertura_criterios import criterio_B


def informe(nombre, q, coords):
    pts, R = pg_rectas(q)
    idx = {P: i for i, P in enumerate(pts)}
    sub = sorted(set(idx[P] for P in coords))
    L = restringir(R, sub)
    assert es_espacio_lineal(len(sub), L)
    ip = sub.index(idx[(0, 0, 1)])
    T = tablero_MT_desde_rectas(L, ip)
    k, r, holes, nu, e = T["k"], T["r"], T["holes"], T["nu"], T["e"]
    J = len(nu) - 1
    h = len(holes)
    q1, W1, res, nu1, libres = ronda1(k, r, holes, nu)
    c = check_criterio_OD(k, r, holes, nu)
    F = fase1(k, r, holes, nu)
    V = [nu[i] % k for i in range(2, J + 1) if nu[i] % k]
    print(f"\n=== {nombre}: {len(sub)} puntos ===")
    print(f"rayos (G_1 = g_1 primero) = {T['rays']}")
    print(f"rectas sin p (tamanos >= 3) = {sorted([t for t in T['tam'] if t >= 3], reverse=True)}")
    print(f"k={k} r={r} J={J} h={h} Z={sorted(holes)} e={e}")
    print(f"nu = {nu[1:]}")
    print(f"ronda 1: q1={q1} W1={W1} filas de salida={res}")
    print(f"criterio OD: OD-0={c['ok_r0']} (margen {c['mr0']}), OD-1={c['ok_r1']} (margen {c['mr1']}), OD-2={c['ok_desc']}")
    print(f"valores de salida V' = nu_i mod k (i>=2) = {V}; repetidos = {len(V) - len(set(V))}")
    print(f"Fase I en regimen k = {F['todo_k']}; W' = {F['W']}; (J-1)h = {(J - 1) * h}")
    if F["fase2"]:
        print(f"Fase II: mu={F['mu']} S_par={F['Se']} x1'={F['x1']} D_pares={F['Dp']} "
              f"holgura e-W'-D_pares={e - F['W'] - F['Dp']}")
    print(f"Teorema A aplica = {J == 1 or nu[2] < k}; Teorema B (cota, exacto, detalle): {criterio_B(k, r, holes, nu, e)}")
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    print(f"D termina = {ok and verify_chains_C1_C2(k, r, holes, nu, ch)} (W = {W}, e - W = {e - W})")
    traza_D(k, r, holes, nu)


def s_q(q):
    pts, R = pg_rectas(q)
    p = (0, 0, 1)
    L0 = [P for P in pts if P[1] == 0 and P[2] == 1] + [(1, 0, 0)]        # y = 0
    R2 = [P for P in pts if P[0] == 0 and P[2] == 1] + [(0, 1, 0)]        # x = 0 (incluye (0,1,0))
    F = [P for P in pts if P[2] == 1 and (P[0] + P[1]) % q == 1] + [(q - 1, 1, 0)]  # x + y = z
    return sorted(set(L0 + R2 + F + [p]))


E1 = [(0, 0, 1), (1, 0, 0), (1, 0, 1), (2, 0, 1), (3, 0, 1), (4, 0, 1), (5, 0, 1), (6, 0, 1),
      (0, 1, 1), (0, 5, 1), (1, 1, 0), (1, 3, 1), (1, 4, 1), (1, 6, 1), (2, 1, 0), (2, 1, 1), (3, 1, 1), (3, 5, 1),
      (4, 2, 1), (5, 3, 1), (5, 6, 1), (6, 3, 1), (6, 4, 1)]

E2_L0 = [(0, 0, 1), (1, 0, 0)] + [(x, 0, 1) for x in range(1, 13)]
E2_R2 = [(0, 0, 1), (12, 1, 0)] + [(x, (13 - x) % 13, 1) for x in range(1, 13)]
E2_X = [(0, 1, 1), (0, 3, 1), (1, 11, 1), (2, 8, 1), (3, 1, 1), (3, 5, 1), (4, 1, 0), (4, 2, 1), (5, 5, 1), (5, 7, 1),
        (5, 12, 1), (6, 9, 1), (8, 3, 1), (8, 6, 1), (8, 8, 1), (9, 1, 1), (10, 2, 1), (10, 10, 1), (11, 7, 1),
        (12, 4, 1), (12, 10, 1)]

if __name__ == "__main__":
    for q in (5, 7):
        informe(f"E0: S_{q} en PG(2,{q})", q, s_q(q))
    informe("E1: ejemplo ajustado en PG(2,7)", 7, E1)
    informe("E2: falla OD en PG(2,13)", 13, sorted(set(E2_L0 + E2_R2 + E2_X)))
