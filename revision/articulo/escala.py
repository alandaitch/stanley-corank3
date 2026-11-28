"""Control de la afirmacion (a) de la seccion 7: peso comun b. H_{N[b]}(y) = [b]_y^3 H_N(y^b), con h por fuerza bruta."""
import itertools
import random
from math import comb
import control as C


def h_bruto_pesado(n, lines, b):
    # elementos: (punto, copia). Un conjunto genera si sus puntos presentes generan N.
    N = n * b
    linesets = [frozenset(L) for L in lines]
    d = N - 3
    f = [0] * (d + 1)
    for mask in range(1 << N):
        S = frozenset(e // b for e in range(N) if mask >> e & 1)
        if len(S) >= 3 and not any(S <= L for L in linesets):
            f[N - bin(mask).count("1")] += 1
    return [sum(f[i] * (-1) ** (j - i) * comb(d - i, j - i) for i in range(j + 1)) for j in range(d + 1)]


def predicho(n, lines, b):
    h = C.hvec_formula(n, [len(L) for L in lines])
    hb = [0] * (b * (len(h) - 1) + 1)
    for i, x in enumerate(h):
        hb[b * i] = x
    q = [1] * b
    for _ in range(3):
        hb = C.polimul(hb, q)
    while hb and hb[-1] == 0:
        hb.pop()
    return hb


rng = random.Random(5)
casos = [C.pg(2), (4, C.completar(4, [])), (5, C.completar(5, [[0, 1, 2]])), (6, C.completar(6, [[0, 1, 2], [2, 3, 4]]))]
for _ in range(6):
    casos.append(C.azar(rng, rng.randint(4, 7), 3))
ok = 0
for n, lines in casos:
    for b in (1, 2, 3):
        if n * b > 21:
            continue
        a, p = h_bruto_pesado(n, lines, b), predicho(n, lines, b)
        assert a == p, (n, b, a, p)
        ok += 1
print("escala comun: %d casos, formula H_{N[b]} = [b]^3 H_N(y^b) coincide con fuerza bruta en todos" % ok)
