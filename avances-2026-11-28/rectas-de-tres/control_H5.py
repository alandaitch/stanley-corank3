"""Control del hecho H5: transicion aislada con pesos casi iguales.

Afirmacion: con el bloque de q primero, sirve piso inferior creciente y piso superior decreciente.
Prueba cuatro lecturas de "creciente" y "decreciente" en transiciones aisladas.
Uso: python3 control_H5.py pruebas semilla
"""
import json
import os
import random
import sys

from bloques import cortes, orden_r1, pisos_de_orden
from nucleo import AQUI, ag23, fano, sts13, sts15, sts19


def anida(a, o_inf, o_sup, q):
    ci, cs = cortes(a, o_inf), cortes(a, o_sup)
    return all(any(lp <= l <= lp + a[q] for l in ci) for lp in cs)


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    base = [fano(), ag23(), sts13(), sts15(), sts19()]
    lecturas = {
        "masa": lambda a, b: sum(a[x] for x in b),
        "punto mas pesado": lambda a, b: (max(a[x] for x in b), sum(a[x] for x in b)),
        "punto mas liviano": lambda a, b: (min(a[x] for x in b), sum(a[x] for x in b)),
        "masa media": lambda a, b: sum(a[x] for x in b) / len(b),
    }
    falla = {k: 0 for k in lecturas}
    total = 0
    for i in range(pruebas):
        m, R = rng.choice(base)
        a = [1000 + e for e in rng.sample(range(0, 80), m)]
        p = rng.randrange(m)
        pisos = pisos_de_orden(m, R, orden_r1(m, R, a, p))
        for s in range(len(pisos) - 1):
            q = pisos[s + 1][0]
            inf, sup = pisos[s][1], pisos[s + 1][1]
            G = [b for b in inf if q in b][0]
            total += 1
            for nombre, f in lecturas.items():
                o_inf = [G] + sorted((b for b in inf if b != G), key=lambda b: f(a, b))
                o_sup = sorted(sup, key=lambda b: f(a, b), reverse=True)
                if not anida(a, o_inf, o_sup, q):
                    falla[nombre] += 1
    print("transiciones", total, "fallas por lectura:", falla)
    json.dump({"transiciones": total, "fallas": falla}, open(os.path.join(AQUI, "registros", "control_H5_%d.json" % semilla), "w"))


if __name__ == "__main__":
    main()
