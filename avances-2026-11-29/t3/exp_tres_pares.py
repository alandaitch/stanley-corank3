"""Cubrimiento universal fuerte con tres pares inferiores, por patron de rangos.

Transicion abstracta: pares inferiores P1 = {q, y1}, P2 = {x2, y2}, P3 = {x3, y3} y k sueltos.
q es el punto mas pesado. Particion superior arbitraria (con {y1} suelto y sin pares inferiores).
Universal fuerte: todo orden superior anida en algun orden inferior.
Agrupa por el patron de rangos de (y1, x2, y2, x3, y3), normalizado con x2 > y2, x3 > y3 y x2 > x3.
Uso: python3 exp_tres_pares.py pruebas semilla
"""
import itertools
import json
import os
import random
import sys

from verif_lemas import cubre_todo, particion_superior

AQUI = os.path.dirname(os.path.abspath(__file__))


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    tabla = {}
    for _ in range(pruebas):
        k = rng.randint(0, 1)
        modo = rng.choice(["casi", "ancho", "chico"])
        if modo == "casi":
            vals = [1000 + e for e in rng.sample(range(100), 6 + k)]
        elif modo == "ancho":
            vals = rng.sample(range(1, 400), 6 + k)
        else:
            vals = rng.sample(range(1, 30), 6 + k)
        cinco = vals[1:6]
        aq = max(vals[:6]) + rng.randint(0, 20)  # q mas pesado que los otros cinco
        # normalizar: x2 > y2, x3 > y3, x2 > x3
        y1, a2, b2, a3, b3 = cinco
        x2, y2 = max(a2, b2), min(a2, b2)
        x3, y3 = max(a3, b3), min(a3, b3)
        if x3 > x2:
            x2, y2, x3, y3 = x3, y3, x2, y2
        a = [aq, y1, x2, y2, x3, y3] + [min(v, aq) for v in vals[6:]]
        nombres = ["y1", "x2", "y2", "x3", "y3"]
        orden = sorted(range(5), key=lambda i: -a[i + 1])
        patron = ">".join(nombres[i] for i in orden)
        n = len(a)
        inf = [(0, 1), (2, 3), (4, 5)] + [(z,) for z in range(6, n)]
        sup = [(1,)] + particion_superior(rng, range(2, n), [{2, 3}, {4, 5}])
        ok = cubre_todo(a, inf, sup, a[0])
        d = tabla.setdefault(patron, {"casi": [0, 0], "ancho": [0, 0], "chico": [0, 0]})
        d[modo][0] += 1
        d[modo][1] += ok
    json.dump(tabla, open(os.path.join(AQUI, "registros", "tres_pares_%d.json" % semilla), "w"), indent=1)
    for p in sorted(tabla):
        d = tabla[p]
        tot = sum(v[0] for v in d.values())
        okk = sum(v[1] for v in d.values())
        print("%-22s %5d %5d  casi %s ancho %s chico %s %s" % (p, tot, okk, d["casi"], d["ancho"], d["chico"], "SIEMPRE" if tot == okk else ""))


if __name__ == "__main__":
    main()
