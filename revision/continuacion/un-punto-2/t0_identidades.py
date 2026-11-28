"""Controles previos: vector h por dos métodos, identidad (F1) y H_E = H_P."""
import itertools
import random
from math import comb
import rev_base as B


def h_fuerza_bruta(m, rectas, pesos):
    # elementos: copias de cada punto; rango de un conjunto por sus clases
    elems = [v for v in range(m) for _ in range(pesos[v])]
    n = len(elems)

    def rango(S):
        cls = set(elems[i] for i in S)
        if len(cls) <= 1:
            return len(cls)
        for L in rectas:
            if cls <= L:
                return 2
        return 3

    d = n - 3
    f = [0] * (d + 1)
    for k in range(d + 1):
        for A in itertools.combinations(range(n), k):
            comp = [i for i in range(n) if i not in A]
            if rango(comp) == 3:
                f[k] += 1
    # h_j = sum_i (-1)^{j-i} C(d-i, j-i) f_i
    return [sum((-1) ** (j - i) * comb(d - i, j - i) * f[i] for i in range(j + 1)) for j in range(d + 1)]


def main():
    rng = random.Random(1)
    malos = 0
    casos = 0
    # dos métodos para h
    n, R = B.plano_proyectivo(2)
    for pesos in ([1] * 7, [2, 1, 1, 1, 1, 1, 1], [3, 1, 1, 1, 1, 1, 2]):
        casos += 1
        if B.h_N(7, R, pesos) != h_fuerza_bruta(7, R, pesos):
            malos += 1
    m, R = B.plano_afin(3)
    for pesos in ([1] * 9, [2] + [1] * 8):
        casos += 1
        if B.h_N(m, R, pesos) != h_fuerza_bruta(m, R, pesos):
            malos += 1
    print("h por dos métodos:", casos, "casos,", malos, "malos")

    # identidad F1 y H_E = H_P para todo orden
    espacios = []
    for q in (2, 3, 4, 5):
        espacios.append(("PG%d" % q,) + B.plano_proyectivo(q))
        espacios.append(("AG%d" % q,) + B.plano_afin(q))
    n5, R5 = B.plano_proyectivo(5)
    for _ in range(15):
        sub = rng.sample(range(n5), rng.randint(6, 14))
        mm, RR = B.restringir(R5, sub)
        espacios.append(("PG5sub", mm, RR))
    malF1 = malE = cF1 = cE = 0
    for nombre, m, R in espacios:
        if len(R) <= 1:
            continue
        for p in rng.sample(range(m), min(m, 3)):
            W, RQ = B.rectas_Q(m, R, p)
            rayos, ext = B.datos(m, R, p)
            gs = [len(r) for r in rayos]
            HQ = B.h_N(W, RQ, [1] * W) if len(RQ) > 1 else None
            HP = B.h_rango2(gs)
            for g in B.ordenes(gs, 6):
                cE += 1
                if B.serie2(B.escalera(list(g))) != HP:
                    malE += 1
            if HQ is None:
                continue
            for a in (1, 2, 3, 6):
                pesos = [1] * m
                pesos[p] = a
                HN = B.h_N(m, R, pesos)
                rhs = B.poly_add(B.poly_shift(HQ, a), [0])
                for i in range(a):
                    rhs = B.poly_add(rhs, B.poly_shift(HP, i))
                cF1 += 1
                if HN != rhs:
                    malF1 += 1
    print("F1:", cF1, "casos,", malF1, "malos;  H_E=H_P:", cE, "casos,", malE, "malos")


if __name__ == "__main__":
    main()
