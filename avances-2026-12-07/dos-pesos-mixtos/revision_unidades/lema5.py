#!/usr/bin/env python3
"""Lema 5 de UNIDADES.md: recorrido entero y codificación z3 propia sobre los reales.

  python3 lema5.py enteros NMAX
  python3 lema5.py z3

Desigualdad: con J >= 1, K >= J + 2, 2 <= u <= κ - 1 y n = K + κ,
  max(nu/2 + 1, (K - 1)(J + 1) + 1) > κ/2 + C(J + 1, 2) + C(u, 2).
Se multiplica por 2 para quedar en enteros.
"""
import sys
import time


def enteros(nmax):
    t0 = time.time()
    casos = 0
    margen = None
    ejemplo = None
    margen_A = None
    for n in range(4, nmax + 1):
        for K in range(3, n):
            kappa = n - K
            for J in range(1, K - 1):
                B2 = 2 * (K - 1) * (J + 1) + 2
                base = kappa + J * (J + 1)
                for u in range(2, kappa):
                    A2 = n * u + 2
                    T2 = base + u * (u - 1)
                    casos += 1
                    m = max(A2, B2) - T2          # debe ser > 0
                    if m <= 0:
                        print("FALLA", n, K, J, u)
                        return
                    if margen is None or m < margen:
                        margen, ejemplo = m, (n, K, J, u)
    print("enteros n <= %d: %d casos, 0 fallas" % (nmax, casos))
    print("menor valor de 2·max(A, B) - 2T: %d en (n, K, J, u) = %s" % (margen, ejemplo))
    print("tiempo %.0f s" % (time.time() - t0))


def con_z3():
    import z3
    n, K, k, J, u = z3.Reals("n K kappa J u")
    hip = [J >= 1, K >= J + 2, u >= 2, u <= k - 1, n == K + k]
    A = n * u / 2 + 1
    B = (K - 1) * (J + 1) + 1
    T = k / 2 + J * (J + 1) / 2 + u * (u - 1) / 2
    neg = [A <= T, B <= T]
    s = z3.Solver()
    s.add(*hip)
    s.add(*neg)
    r = s.check()
    print("negación del Lema 5 sobre los reales:", r)
    # controles: sin cada hipótesis, la negación debe ser satisfacible
    for i, nombre in enumerate(["J >= 1", "K >= J + 2", "u >= 2", "u <= κ - 1"]):
        s = z3.Solver()
        s.add(*[h for j, h in enumerate(hip) if j != i])
        s.add(*neg)
        print("  sin %-11s -> %s" % (nombre, s.check()))
    # cada término solo no alcanza
    for nombre, term in [("solo A", A), ("solo B", B)]:
        s = z3.Solver()
        s.add(*hip)
        s.add(term <= T)
        print("  %s: negación -> %s" % (nombre, s.check()))
    # los dos casos de la prueba a mano
    s = z3.Solver()
    s.add(*hip, u >= J + 1, A <= T)
    print("  caso u >= J + 1, A <= T ->", s.check())
    s = z3.Solver()
    s.add(*hip, u <= J, 2 * (A - T) + 2 * (B - T) <= 0)
    print("  caso u <= J, 2(A - T) + 2(B - T) <= 0 ->", s.check())
    # la identidad de 2(A - T)
    s = z3.Solver()
    s.add(*hip, 2 * (A - T) != K * u + (k - u) * (u - 1) + 2 - J * (J + 1))
    print("  identidad de 2(A - T) falla ->", s.check())
    s = z3.Solver()
    s.add(*hip, 2 * (A - T) + 2 * (B - T) !=
          K * u + 2 * (J + 1) * (K - 1 - J) + 4 + k * (u - 2) - 2 * u * (u - 1))
    print("  identidad de la suma falla ->", s.check())


if __name__ == "__main__":
    if sys.argv[1] == "enteros":
        enteros(int(sys.argv[2]))
    else:
        con_z3()
