"""Control del lema de orientación de los márgenes. Python 3 y z3-solver."""
from itertools import product
import z3 as z

I = range(3)


def mayor(a, b):
    return z.If(a >= b, a, b)


def positivo(a):
    return mayor(a, 0)


def verificar(con_libres, activos):
    s = z.SolverFor("QF_LIA")
    n, R, M = z.Ints("n R M")
    Z, T, r, t, P, F = (z.IntVector(x, 3) for x in ("Z", "T", "r", "t", "P", "F"))
    s.add(n >= 3, R >= M, M >= 0, (M == 0) == (R == 0), (R > 0) == con_libres)
    s.add(sum(t) <= n)
    for i in I:
        j, k = (i + 1) % 3, (i + 2) % 3
        s.add(t[i] >= 0, P[i] >= 0, F[i] == n - t[j] - t[k] - Z[i], F[i] >= 2 * P[i])
        if i < activos:
            s.add(r[i] >= 1, Z[i] >= r[i] + 2, T[i] >= r[i] - 1, Z[i] >= T[i] + 3)
        else:
            s.add(r[i] == 0, T[i] == 0, Z[i] == 0)
    gasto = sum(Z) + sum(T) + sum(P) + 2 * sum(positivo(x - 1) for x in t) + 2 * R
    s.add(gasto <= 2 * n - 1)
    fallos = 0
    for A in (I if con_libres else [None]):
        for bits in product((1, 2), repeat=3):
            demanda = [R if i == A else 0 for i in I]
            ancho = R + 2
            for k in I:
                # El lado i asume la separación en el vértice k frente a j.
                i = (k + bits[k]) % 3
                j = 3 - k - i
                guarda = mayor(mayor(M, 2), r[j]) if j == A else r[j]
                demanda[i] += positivo(guarda - t[k])
                if A is not None and k != A:
                    ancho += mayor(t[k] - 2, r[j] if i == A else 0)
            exceso = []
            for i in range(activos):
                d = demanda[i]
                par = z.And(F[i] == 2 * P[i], P[i] > 0, d > 0)
                exceso.append(F[i] < d + z.If(par, 1, 0))
            if A is not None and A >= activos:
                exceso.append(ancho > n)
            s.add(z.Or(exceso))
            fallos += 1
    resultado = s.check()
    print("libres", con_libres, "activos", activos, "opciones", fallos, resultado)
    if resultado != z.unsat:
        if resultado == z.sat:
            print(s.model())
        raise RuntimeError("No se verificó el lema")


if __name__ == "__main__":
    print("Z3", z.get_version_string())
    verificar(False, 3)
    verificar(True, 2)
    verificar(True, 3)
