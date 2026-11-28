"""Conteos exactos para la construccion por coloreo (Teorema 7).

Para cada corrango c y cada n calcula si las condiciones de conteo valen en el peor caso:
toda pareja (rho, lam) con C(c+1,2) rho + c lam <= C(n, c-1).
Uso: python3 copaving_counts.py cmax nmax
"""
import sys
from math import comb


def class_table(c, D):
    """T[d][s] = monomios de grado d en c variables con sum (i-1) e_i = s mod (c+1), para d = 0..D."""
    q = c + 1
    T = [[0] * q for _ in range(D + 1)]
    T[0][0] = 1
    for i in range(c):
        # multiplicar por 1 / (1 - z^i t): nuevo[d][s] = viejo[d][s] + nuevo[d-1][s-i]
        for d in range(1, D + 1):
            row, prev = T[d], T[d - 1]
            T[d] = [row[s] + prev[(s - i) % q] for s in range(q)]
    return T


def worst_case_ok(c, n, T):
    r = n - c
    if r < 2:
        return True
    q = c + 1
    K1, Kr = T[r - 1], T[r]
    total = comb(n, c - 1)
    tot_r = comb(c + r - 1, r)
    rho_max = total // comb(c + 1, 2)
    for t in range(q):
        avail = tot_r - Kr[t] - Kr[(t - 1) % q]
        # las dos condiciones son lineales en rho y la holgura decrece con rho: alcanza con los extremos
        ok = True
        for rho in {0, 1, max(0, rho_max - 2), max(0, rho_max - 1), rho_max}:
            if rho > rho_max:
                continue
            lam_max = (total - comb(c + 1, 2) * rho) // c
            if rho > K1[t] or lam_max > avail - (c - 1) * rho:
                ok = False
                break
        if ok:
            return True
    return False


if __name__ == "__main__":
    cmax, nmax = int(sys.argv[1]), int(sys.argv[2])
    for c in range(3, cmax + 1):
        T = class_table(c, nmax)
        bad = [n for n in range(c + 2, nmax + 1) if not worst_case_ok(c, n, T)]
        print("c =", c, "| n con conteo insuficiente en el peor caso:", bad, "| rango r =", [n - c for n in bad], flush=True)
