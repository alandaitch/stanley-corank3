"""Experimento 10: Teorema B en espacios con rectas de 4 y 5 puntos.

Toma geometrias del catalogo con alguna recta de 4 puntos o mas.
Filtra los casos (pesos, primer centro) que cumplen la hipotesis.
Verifica que la construccion sin busqueda anida y que el ideal reproduce h.
Uso: python3 exp_puntas_gen.py pruebas semilla
"""
import json
import os
import random
import sys

from bloques import orden_r1, pila_anidada
from exp_puntas import a_tuplas
from nucleo import AQUI, Geo, catalogo, hvec_recursivo, ideal_de_pila, pesos, verificar_ideal
from puntas import construir, hipotesis_B


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    base = []
    for m in (7, 8, 9, 10):
        base += [(m, [tuple(L) for L in big]) for big in catalogo(m) if any(len(L) >= 4 for L in big)]
    casos = cumplen = verificadas = 0
    for i in range(pruebas):
        m, R = rng.choice(base)
        a = pesos(m, rng, rng.choice(["geo", "pot", "ancho", "pocos", "perm"]))
        for p in range(m):
            orden = orden_r1(m, R, a, p)
            casos += 1
            if not hipotesis_B(m, R, a, orden):
                continue
            cumplen += 1
            pila = construir(m, R, a, orden)
            assert pila is not None and pila_anidada(a, pila), (m, R, a, p)
            if sum(a) <= 120 and verificadas < 300:
                g = Geo(m, R, a)
                assert verificar_ideal(ideal_de_pila(g, a_tuplas(pila, a)), hvec_recursivo(g)) == "ok"
                verificadas += 1
    print("casos", casos, "cumplen la hipotesis", cumplen, "verificadas contra h", verificadas)
    json.dump({"casos": casos, "cumplen": cumplen, "verificadas_contra_h": verificadas},
              open(os.path.join(AQUI, "registros", "puntas_gen_%d.json" % semilla), "w"))


if __name__ == "__main__":
    main()
