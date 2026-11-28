"""Experimento 11: cobertura del Teorema B.

Mide en que fraccion de instancias algun primer centro cumple la hipotesis.
Uso: python3 exp_cobertura.py pruebas semilla
"""
import json
import os
import random
import sys

from bloques import orden_r1
from nucleo import AQUI, MODOS, ag23, fano, pesos, sts13, sts15
from puntas import hipotesis_B


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    out = {}
    for nombre, (m, R) in (("fano", fano()), ("ag23", ag23()), ("sts13", sts13()), ("sts15", sts15())):
        out[nombre] = {}
        for modo in MODOS:
            n = 0
            for _ in range(pruebas):
                a = pesos(m, rng, modo)
                if any(hipotesis_B(m, R, a, orden_r1(m, R, a, p)) for p in range(m)):
                    n += 1
            out[nombre][modo] = round(n / pruebas, 3)
        print(nombre, out[nombre], flush=True)
    json.dump(out, open(os.path.join(AQUI, "registros", "cobertura_%d.json" % semilla), "w"), indent=1)


if __name__ == "__main__":
    main()
