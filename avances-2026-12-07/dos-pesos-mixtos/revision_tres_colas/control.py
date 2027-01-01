"""Chequeo independiente de los extremos aritméticos de Tres colas."""
from itertools import product
from math import isqrt


def dos(J, g):
    E = (J+1)*(J+3-g)+(g == 0)+1
    for a in range(1, J-1):
        T = 2+isqrt(E*a-1)
        for l in range(1, a+1):
            X = 3*J-a-2*l-g
            puestos = l*X+l*(l-1)//2
            par = (7*X+5*(J-l))//6
            yield E-puestos-T-par, (J, a, l, g)


def comparar(J, tres):
    E = J*J+2*J+2
    for a in range(2, J-1):
        for s, z, u in product((max(a+1, 5), J), (a,) if tres else (a, J),
                               (max(a+2, 6), J)):
            G = s*z+(z+s)*u-a*(z+u)-2*(s-a)-3
            grupos = [J+2, s+1]+([] if tres else [z])+[u if tres else u-1]
            pares = (sum(grupos)**2-sum(x*x for x in grupos))//2
            extra = 2*(J+2)
            if tres:
                F = pares-extra-(s+1-3)-(2*u+1-3)
                M = 2*E+3*F
            else:
                F = pares-extra-(s+1-6)-2*z-(3*u-6)
                M = 3*E+2*F
            lhs = 3*(M-5*(G+12))
            assert lhs >= 0
            yield lhs**2-1600*a*E, (J, a, s, z, u)


def revisar():
    for g in range(3):
        total = 0
        bajo = (10**20, ())
        for J in range(6, 256):
            for par in dos(J, g):
                assert par[0] >= 0, par
                bajo = min(bajo, par)
                total += 1
        print("presupuesto", g, total, bajo)
    for tres in (False, True):
        total = 0
        bajo = (10**20, ())
        for J in range(6, 256):
            for par in comparar(J, tres):
                assert par[0] >= 0, par
                bajo = min(bajo, par)
                total += 1
        print("grupos", 3 if tres else 4, total, bajo)


if __name__ == "__main__":
    revisar()


def avanzar(A, B, letra):
    if letra == 0:
        if A == B == 0:
            yield 0, 0
        if A:
            yield A-1, B
        if B:
            yield A, B-1
    elif letra in (1, 5):
        yield A, B
        if A % 2 == B % 2 == 1:
            d = 1 if letra == 1 else -1
            yield A+d, B-d
    else:
        yield A+(letra in (2, 4)), B+(letra in (3, 4))


def paridad(n):
    tabla = {((0, 0, 0),): 1}
    for i in range(n):
        nueva = {}
        for opciones, num in tabla.items():
            for letra, r in enumerate((0, 1, 2, 2, 3, 1)):
                f = {}
                for A, B, exceso in opciones:
                    for a, b in avanzar(A, B, letra):
                        valor = exceso + 6 * (a%2 + b%2) - 7*r
                        par = a, b
                        f[par] = min(f.get(par, valor), valor)
                assert min(f.values()) <= 0
                alt = tuple(sorted((a, b, d) for (a, b), d in f.items()))
                nueva[alt] = nueva.get(alt, 0) + num
        tabla = nueva
        assert sum(tabla.values()) == 6**(i+1)
        if i in (4, 9, n-1):
            print("paridad", i+1, sum(tabla.values()), len(tabla))


if __name__ == "__main__":
    paridad(11)
