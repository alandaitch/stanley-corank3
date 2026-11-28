"""Experimento 4: regla Pa para el primer centro.

Pa: el primer centro es el tercer punto de la recta por los dos puntos mas pesados.
Uso: python3 exp_tercero.py pruebas semilla
"""
import random
import sys

from bloques import PorBloques, orden_r1, pila_anidada, tabla_rectas
from nucleo import ag23, fano, pesos, sts13, sts15

FORMAS = ["libre", "Gprimero", "Gultimo", "Gpunta"]


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    for nombre, (m, R) in (("fano", fano()), ("ag23", ag23()), ("sts13", sts13()), ("sts15", sts15())):
        otros = tabla_rectas(m, R)
        falla = {f: 0 for f in FORMAS}
        ej = None
        for i in range(pruebas):
            a = pesos(m, rng, rng.choice(["casi", "perm", "ancho", "pot"]))
            if len(set(a)) < m:
                continue
            r = sorted(range(m), key=lambda x: -a[x])
            p = otros[r[0]][r[1]][0]
            for f in FORMAS:
                B = PorBloques(m, R, a, orden_r1(m, R, a, p), modo=f, limite=500000)
                try:
                    pila = B.resolver()
                except TimeoutError:
                    pila = None
                if pila is None:
                    falla[f] += 1
                    if f == "libre" and ej is None:
                        ej = (a, p)
        print(nombre, pruebas, falla, ej, flush=True)


if __name__ == "__main__":
    main()
