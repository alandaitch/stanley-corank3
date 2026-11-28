"""Experimento 8: verifica el Teorema B y sus corolarios.

Familias: dos (cada punto en dos rectas de tres puntos como maximo, pesos libres),
          pad (cualquier geometria con rectas de tres puntos, pesos con a_i + 1 >= a_(i+2) + a_(i+3)).
Uso: python3 exp_puntas.py pruebas semilla
"""
import itertools
import json
import os
import random
import sys

from bloques import orden_r1, pila_anidada
from nucleo import AQUI, Geo, ag23, azar_triples, fano, hvec_recursivo, ideal_de_pila, pesos, rango3, sts13, sts15, verificar_ideal
from puntas import construir, pesados_por_piso


def azar_dos(m, rng):
    """Espacio al azar: cada punto en dos rectas de tres puntos como maximo."""
    pares, grado, rectas = set(), [0] * m, []
    cand = list(itertools.combinations(range(m), 3))
    rng.shuffle(cand)
    for L in cand:
        ps = list(itertools.combinations(L, 2))
        if any(p in pares for p in ps) or any(grado[x] >= 2 for x in L):
            continue
        pares.update(ps)
        rectas.append(L)
        for x in L:
            grado[x] += 1
    return m, rectas


def pesos_pad(m, rng):
    """Pesos con a_i + 1 >= a_(i+2) + a_(i+3) en orden decreciente. El primer centro es libre."""
    v = sorted([rng.randint(1, 3), rng.randint(1, 3), rng.randint(1, 3)])
    while len(v) < m - 1:
        minimo = v[-2] + v[-3] - 1
        v.append(max(v[-1], minimo) + rng.choice([0, 0, 1, rng.randint(0, 5)]))
    v = v[::-1]
    a = v + [rng.randint(1, 30)]
    rng.shuffle(a)
    return a


def a_tuplas(pila, a):
    return [(j, tuple(sum(a[x] for x in b) for b in sec)) for j, sec in pila]


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    cuenta = {"dos": [0, 0, 0], "pad": [0, 0, 0]}  # casos, construidas y anidadas, verificadas contra h
    for i in range(pruebas):
        fam = "dos" if i % 2 == 0 else "pad"
        if fam == "dos":
            m, R = azar_dos(rng.randint(6, 18), rng)
            if not rango3(m, R):
                continue
            a = pesos(m, rng, rng.choice(["casi", "casi2", "perm", "ancho", "geo", "u5", "pocos", "uno"]))
            primeros = range(m)
        else:
            m, R = rng.choice([fano(), ag23(), sts13(), sts15(), azar_triples(rng.randint(7, 14), rng)])
            if not rango3(m, R):
                continue
            a = pesos_pad(m, rng)
            # primer centro: el punto fuera de la sucesion (cualquier punto sirve si la condicion vale sin el)
            primeros = []
            for p in range(m):
                v = sorted((a[x] for x in range(m) if x != p), reverse=True)
                if all(v[i] + 1 >= v[i + 2] + v[i + 3] for i in range(len(v) - 3)):
                    primeros.append(p)
            assert primeros
        for p in primeros:
            orden = orden_r1(m, R, a, p)
            assert max(pesados_por_piso(m, R, a, orden)) <= 2, (fam, m, R, a, p)
            pila = construir(m, R, a, orden)
            assert pila is not None and pila_anidada(a, pila), (fam, m, R, a, p)
            cuenta[fam][0] += 1
            cuenta[fam][1] += 1
            if sum(a) <= 120 and cuenta[fam][2] < 300:
                g = Geo(m, R, a)
                r = verificar_ideal(ideal_de_pila(g, a_tuplas(pila, a)), hvec_recursivo(g))
                assert r == "ok", (r, fam, m, R, a, p)
                cuenta[fam][2] += 1
    print("casos, anidadas, verificadas contra h:", cuenta)
    json.dump(cuenta, open(os.path.join(AQUI, "registros", "puntas_%d.json" % semilla), "w"))


if __name__ == "__main__":
    main()
