"""Variante V4 en el regimen lexicografico: R1 despues del primer centro y G primero en cada piso.

Los ordenes de los demas bloques son libres. Busqueda completa con memoria.
Mide las instancias con pila V4 para algun primer centro y los primeros centros con pila V4.
Compara con la Regla A y con la ausencia de terna danina.
Uso: python3 exp_v4_lex.py familia pruebas semilla
"""
import json
import os
import random
import sys

from base import AQUI
from exp_alternado import pesos_lex
from exp_regla_lex import pila_regla_A
from exp_todo_orden import geos_de
from exp_variantes import Variante
from pisos import Pisos


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    cnt = {"instancias": 0, "con_V4": 0, "con_regla_A": 0, "centros": 0, "centros_V4": 0, "centros_regla_A": 0,
           "centros_sin_terna": 0, "sin_terna_y_sin_V4": 0}
    malos = []
    for i in range(pruebas):
        m, R = gen()
        a = pesos_lex(m, rng)
        P = Pisos(m, R, a)
        V = Variante(P, "V4")
        Q = (1 << m) - 1
        cnt["instancias"] += 1
        alguna = alguna_A = False
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            cnt["centros"] += 1
            v4 = any(V.vivo(Qn, o) for o in P.ordenes_anidados(Q, p, None))
            ra, terna = pila_regla_A(P, p)
            cnt["centros_V4"] += v4
            cnt["centros_regla_A"] += ra
            cnt["centros_sin_terna"] += not terna
            cnt["sin_terna_y_sin_V4"] += (not terna) and not v4
            alguna = alguna or v4
            alguna_A = alguna_A or ra
        cnt["con_V4"] += alguna
        cnt["con_regla_A"] += alguna_A
        if not alguna and len(malos) < 5:
            malos.append({"m": m, "rectas": R, "a": a})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "malos": malos}
    json.dump(out, open(os.path.join(AQUI, "registros", "v4_lex_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:2]:
        print("malo", x)


if __name__ == "__main__":
    main()
