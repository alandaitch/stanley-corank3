"""Propiedad de insercion para pilas de lider.

Para N, un punto x y cada sigma' buena de N - x: existe una posicion donde insertar x
y obtener una sigma buena de N.
Variantes de x: liviano (peso minimo), pesado (peso maximo), cualquiera.
Uso: python3 exp_insercion.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos, restringir, rango3
from exp_lider_r1 import buena
from exp_todo_orden import geos_de
from lider import Lider


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    cnt = {"liviano": [0, 0], "pesado": [0, 0], "cualquiera": [0, 0]}
    posiciones = {"liviano": {}, "pesado": {}}
    malos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        liv = min(range(m), key=lambda x: (a[x], x))
        pes = max(range(m), key=lambda x: (a[x], -x))
        for x in range(m):
            resto = [y for y in range(m) if y != x]
            m2, R2 = restringir(m, R, resto)
            if not rango3(m2, R2) or m2 < 4:
                continue
            a2 = [a[y] for y in resto]
            L2 = Lider(m2, R2, a2)
            sols = L2.buscar(todas=True, tope=400)
            for s2 in sols:
                s = [resto[y] for y in s2]
                pos = [k for k in range(m) if buena(L, s[:k] + [x] + s[k:])]
                ok = bool(pos)
                for nombre, cond in (("liviano", x == liv), ("pesado", x == pes), ("cualquiera", True)):
                    if cond:
                        cnt[nombre][0] += 1
                        cnt[nombre][1] += ok
                        if nombre in posiciones:
                            for k in pos:
                                posiciones[nombre][k - m] = posiciones[nombre].get(k - m, 0) + 1
                if not ok and x == liv and len(malos) < 6:
                    malos.append({"m": m, "rectas": R, "a": a, "x": x, "sigma": s})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "total_y_exitos": cnt,
           "posiciones_desde_el_final": posiciones, "malos_liviano": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "insercion_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos_liviano"})
    for x in malos[:3]:
        print("malo", x)


if __name__ == "__main__":
    main()
