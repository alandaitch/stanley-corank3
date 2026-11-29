"""Reglas fijas para sigma en pilas de lider.

dec1: (p, resto decreciente).  cre1: (p, resto creciente).
dec2: (p, q, resto decreciente).  cre2: (p, q, resto creciente).
dec3: (p, q, r, resto decreciente).
Mide las instancias sin ninguna sigma buena de cada regla.
Uso: python3 exp_lider_reglas.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_lider_r1 import buena
from exp_todo_orden import geos_de
from lider import Lider


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    reglas = ["dec1", "cre1", "dec2", "cre2", "dec3"]
    sin = {r: 0 for r in reglas}
    malos = {r: [] for r in reglas}
    inst = 0
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        inst += 1
        dec = sorted(range(m), key=lambda x: (-a[x], x))
        cre = dec[::-1]
        for r in reglas:
            base = dec if r.startswith("dec") else cre
            k = int(r[-1])
            ok = False
            for cab in itertools.permutations(range(m), k):
                sigma = list(cab) + [x for x in base if x not in cab]
                if buena(L, sigma):
                    ok = True
                    break
            if not ok:
                sin[r] += 1
                if len(malos[r]) < 5:
                    malos[r].append({"m": m, "rectas": R, "a": a, "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "instancias": inst, "sin_sigma": sin,
           "malos": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "lider_reglas_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for r in ("dec2", "dec3"):
        for x in malos[r][:3]:
            print(r, x)


if __name__ == "__main__":
    main()
