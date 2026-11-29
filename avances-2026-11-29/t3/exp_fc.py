"""Experimento FC: todo punto sirve de primer centro con orden de borrado libre.

Uso: python3 exp_fc.py familia pruebas semilla
Familias: cat (catalogo de 5 a 9 puntos), fano, ag23, sub (restricciones de STS).
Cuenta los pares (instancia, primer centro) sin pila.
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, Busca, ag23, catalogo3, fano, pesos, rango3, restringir, sts13, sts15


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    if familia == "cat":
        geos = catalogo3(5, 9)
    elif familia == "fano":
        geos = [fano()]
    elif familia == "ag23":
        geos = [ag23()]
    else:
        geos = None
    t0 = time.time()
    total = fallas = limites = 0
    malos = []
    for i in range(pruebas):
        if geos is not None:
            m, R = rng.choice(geos)
        else:
            while True:
                m0, R0 = rng.choice([ag23(), sts13(), sts15()])
                k = rng.randint(6, min(m0 - 1, 11))
                m, R = restringir(m0, R0, rng.sample(range(m0), k))
                if rango3(m, R):
                    break
        modo = rng.choice(MODOS)
        a = pesos(m, rng, modo)
        B = Busca(m, R, a, modo="A", limite=300000)
        for j in range(m):
            e, _ = B.buscar(primero=j)
            total += 1
            if e == "no":
                fallas += 1
                malos.append({"m": m, "rectas": R, "a": a, "primero": j, "modo": modo})
            elif e == "limite":
                limites += 1
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "pares": total,
           "fallas": fallas, "limites": limites, "malos": malos[:30], "seg": round(time.time() - t0, 1)}
    nombre = os.path.join(AQUI, "registros", "fc_%s_%d.json" % (familia, semilla))
    json.dump(out, open(nombre, "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:5]:
        print(x)


if __name__ == "__main__":
    main()
