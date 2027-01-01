"""Familia abstracta F1: rayos (g1, g2, 1^t), una recta F de t+2 puntos por a*, b* y los t singletes,
T triangulos (a, b, z) y rectas de 2 puntos. Realizable si g1 >= g2, t <= g1 - 1 y 0 <= T <= t (g2 - 1)
(t emparejamientos disjuntos de B' en A' por coloreo de aristas de K_{g2-1, g1-1}).
Perfil: k = g2 + t, r = g1, Z = {1..g2-1}, nu_1 = t + T, nu_i = t + 1 - i (2 <= i <= t), e = g1 g2 + (g1+g2-2) t - 2T."""
import sys
from comun import run_original_D, verify_chains_C1_C2, check_criterio_OD, holgura


def perfil(g1, g2, t, T):
    k = g2 + t
    holes = list(range(1, g2))
    nu = [0, t + T] + [t + 1 - i for i in range(2, t + 1)]
    e = g1 * g2 + (g1 + g2 - 2) * t - 2 * T
    assert holgura(k, g1, holes, nu) == e, (g1, g2, t, T)
    return k, g1, holes, nu, e


if __name__ == "__main__":
    G = int(sys.argv[1])
    casos = fallos = od_fallos = 0
    peor = None
    for g1 in range(2, G + 1):
        for g2 in range(2, g1 + 1):
            for t in range(1, g1):
                for T in range(0, t * (g2 - 1) + 1):
                    k, r, holes, nu, e = perfil(g1, g2, t, T)
                    ok, ch, razon, W = run_original_D(k, r, holes, nu)
                    ok = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
                    casos += 1
                    if not ok:
                        fallos += 1
                        print("FALLA D", g1, g2, t, T, razon, flush=True)
                        continue
                    c = check_criterio_OD(k, r, holes, nu)
                    od_fallos += (not c["ok_od"])
                    marg = e - W
                    if peor is None or marg < peor[0]:
                        peor = (marg, g1, g2, t, T, e, W)
    print(f"F1 con g1 <= {G}: casos={casos} fallas D={fallos} fallas criterio OD={od_fallos} peor e-W={peor}")
