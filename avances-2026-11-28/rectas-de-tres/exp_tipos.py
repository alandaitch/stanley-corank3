"""Experimento 5: tipos de pila validos en todo el cono de pesos (regla Pa).

Etiqueta los puntos por rango: 0 es el primer centro, 1 y 2 los mas pesados.
Para cada geometria etiquetada busca tipos que anidan en todas las muestras del cono.
Uso: python3 exp_tipos.py geometria muestras semilla
"""
import itertools
import random
import sys

from bloques import cortes, pisos_de_orden, tabla_rectas
from nucleo import ag23, fano


def muestra(m, rng):
    modo = rng.choice(["casi", "ancho", "pot", "chico", "escalon"])
    if modo == "casi":
        base = rng.choice([20, 100, 1000])
        v = [base + rng.randint(0, rng.choice([1, 3, base // 4])) for _ in range(m - 1)]
    elif modo == "ancho":
        v = [rng.randint(1, 1000) for _ in range(m - 1)]
    elif modo == "pot":
        v = [int(1.7 ** rng.uniform(0, 12)) + 1 for _ in range(m - 1)]
    elif modo == "chico":
        v = [rng.randint(1, 4) for _ in range(m - 1)]
    else:
        k = rng.randint(1, m - 2)
        hi, lo = rng.randint(2, 50), rng.randint(1, 50)
        v = [hi + lo] * k + [lo] * (m - 1 - k)
    v.sort(reverse=True)
    return [1] + v


def tipos(pisos):
    listas = [list(itertools.permutations(range(len(bl)))) for _, bl, _ in pisos]
    return itertools.product(*listas)


def anida(a, pisos, tipo):
    prev = None
    for (j, bl, _), perm in zip(pisos, tipo):
        c = cortes(a, [bl[i] for i in perm])
        if prev is not None:
            for lp in c:
                if not any(lp <= l <= lp + a[j] for l in prev):
                    return False
        prev = c
    return True


def main():
    nombre, muestras, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    m, R = {"fano": fano, "ag23": ag23}[nombre]()
    otros = tabla_rectas(m, R)
    vistos = set()
    # etiquetados: 0,1,2 colineales; el resto en cualquier orden. Se agrupan por forma canonica.
    for perm in itertools.permutations(range(m)):
        if otros[perm[0]][perm[1]] != (perm[2],):
            continue
        inv = {p: i for i, p in enumerate(perm)}
        R2 = tuple(sorted(tuple(sorted(inv[x] for x in L)) for L in R))
        if R2 in vistos:
            continue
        vistos.add(R2)
    print(nombre, "geometrias etiquetadas", len(vistos), flush=True)
    W = [muestra(m, rng) for _ in range(muestras)]
    sin = 0
    for R2 in sorted(vistos):
        pisos = pisos_de_orden(m, list(R2), list(range(m)))
        vivos = list(tipos(pisos))
        n0 = len(vivos)
        for a in W:
            vivos = [t for t in vivos if anida(a, pisos, t)]
            if not vivos:
                break
        if not vivos:
            sin += 1
            print("SIN TIPO COMUN", R2, flush=True)
        else:
            print("ok", len(vivos), "de", n0, "ej", [[pisos[s][1][i] for i in perm] for s, perm in enumerate(vivos[0])], flush=True)
    print("geometrias sin tipo comun:", sin, "de", len(vistos))


if __name__ == "__main__":
    main()
