"""Lema 9 con las cotas duales (D1) y (D2).

Cotas sobre (rho, lam):
  (L8)  C(c+1,2) rho + c lam <= C(n, c-1)
  (D1)  r lam + rho <= C(n, r-1)
  (D2)  C(r-1,2) rho <= C(n, r-3) si r >= 4;  rho <= 1 si r <= 3;  rho = 0 si r = 1.
Para cada (c, n) busca un residuo t con (N1) y (N2) para todo par (rho, lam) permitido.
Tambien evalua con racionales exactos las dos desigualdades del Lema 9 en n = 3500.
Uso: python3 copaving_dual.py cmax nmax
"""
import sys
from fractions import Fraction
from math import comb
from copaving_counts import class_table


def rho_max(c, n):
    r = n - c
    m = comb(n, c - 1) // comb(c + 1, 2)
    if r == 1:
        return 0
    if r <= 3:
        return min(m, 1)
    return min(m, comb(n, r - 3) // comb(r - 1, 2), comb(n, r - 1))


def lam_max(c, n, rho):
    r = n - c
    a = (comb(n, c - 1) - comb(c + 1, 2) * rho) // c
    b = (comb(n, r - 1) - rho) // r
    return min(a, b)


def ok_dual(c, n, T):
    r = n - c
    q = c + 1
    K1 = T[r - 1]
    Kr = T[r]
    tot_r = comb(c + r - 1, r)
    rm = rho_max(c, n)
    # peor caso de (N2): maximo de lam_max(rho) + (c-1) rho. Recorre todo rho si es chico; si no, usa la cota (L8) sola.
    if rm <= 200000:
        worst = max(lam_max(c, n, rho) + (c - 1) * rho for rho in range(rm + 1))
    else:
        worst = (comb(n, c - 1) - comb(c + 1, 2) * rm) // c + (c - 1) * rm
    for t in range(q):
        if rm <= K1[t] and worst <= tot_r - Kr[t] - Kr[(t - 1) % q]:
            return True
    return False


def inequalities(c, n):
    lhs1 = Fraction(2, c) * Fraction(n * (n - 1), (n - c + 1) * (n - c))
    rhs1 = 1 - Fraction((c + 1) ** 2 * (c - 1), 2 * (n - 2))
    lhs2 = Fraction(2, c) * Fraction(n, n - c + 1)
    rhs2 = 1 - Fraction((c + 1) ** 2, n - 1)
    return lhs1 <= rhs1 and lhs2 <= rhs2


if __name__ == "__main__":
    cmax, nmax = int(sys.argv[1]), int(sys.argv[2])
    for c in range(3, cmax + 1):
        T = class_table(c, nmax)
        bad = [n for n in range(c + 1, nmax + 1) if not ok_dual(c, n, T)]
        print("c =", c, "| n sin residuo t con las cotas duales:", bad, "| desigualdades en n = 3500:", inequalities(c, 3500), flush=True)
    worst = min(c for c in range(13, 3001) if not inequalities(c, 2 * c ** 3)) if any(not inequalities(c, 2 * c ** 3) for c in range(13, 3001)) else None
    print("desigualdades con n = 2c^3 para c = 13..3000:", "valen todas" if worst is None else "falla en c = %d" % worst)
