"""Experimento 3: que primeros centros sirven, segun su rango de peso.

Rango 0 es el punto mas pesado. Uso: python3 exp_primero.py pruebas semilla forma
"""
import json
import os
import random
import sys

from bloques import PorBloques, orden_r1, pila_anidada
from nucleo import AQUI, ag23, catalogo, fano, pesos, sts13


def main():
    pruebas, semilla, forma = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    rng = random.Random(semilla)
    bases = {"fano": [fano()], "ag23": [ag23()], "sts13": [sts13()]}
    for m in (7, 8, 9):
        bases["cat%d" % m] = [(m, [tuple(L) for L in big]) for big in catalogo(m)
                              if all(len(L) <= 3 for L in big) and len(big) >= m - 3]
    out = {}
    for nombre, base in bases.items():
        falla_rango = {}
        total = 0
        malos = []
        for i in range(pruebas):
            m, R = rng.choice(base)
            a = pesos(m, rng, rng.choice(["casi", "perm", "ancho", "pot"]))
            if len(set(a)) < m:
                continue
            total += 1
            rango = sorted(range(m), key=lambda x: -a[x])
            for r, p in enumerate(rango):
                B = PorBloques(m, R, a, orden_r1(m, R, a, p), modo=forma, limite=500000)
                try:
                    pila = B.resolver()
                except TimeoutError:
                    pila = "limite"
                if pila is None or pila == "limite":
                    falla_rango[r] = falla_rango.get(r, 0) + 1
                    if len(malos) < 6:
                        malos.append({"m": m, "rectas": R, "pesos": a, "primero": p, "rango": r, "limite": pila == "limite"})
        out[nombre] = {"total": total, "fallas_por_rango": dict(sorted(falla_rango.items())), "ejemplos": malos}
        print(nombre, forma, total, dict(sorted(falla_rango.items())), flush=True)
    json.dump(out, open(os.path.join(AQUI, "registros", "primero_%s_%d.json" % (forma, semilla)), "w"), indent=1)


if __name__ == "__main__":
    main()
