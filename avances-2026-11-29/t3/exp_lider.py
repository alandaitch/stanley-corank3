"""Experimento: existencia de pilas de lider.

Para cada instancia y cada primer centro busca una permutacion sigma con pila de lider anidada.
Uso: python3 exp_lider.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from lider import Lider


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    inst = con = pares = pares_ok = 0
    malos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        inst += 1
        alguna = False
        for p in range(m):
            if L.g.collinear(((1 << m) - 1) & ~(1 << p)):
                continue
            pares += 1
            s = L.buscar(primero=p)
            assert s is None or s[0] == p
            if s is not None:
                pares_ok += 1
                alguna = True
            elif len(malos) < 10:
                malos.append({"m": m, "rectas": R, "a": a, "p": p, "modo": modo})
        con += alguna
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "instancias": inst, "con_pila_lider": con,
           "pares": pares, "pares_con_pila_lider": pares_ok, "malos": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "lider_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:5]:
        print("malo", x)


if __name__ == "__main__":
    main()
