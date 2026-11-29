"""Puntas prescritas: para un primer centro p y dos bloques distintos (E1, E2) de su piso,
existe un orden vivo con E1 primero y E2 ultimo. Orden de borrado libre despues.

Mide tres clases de primer centro: 'max' (p de peso maximo), 'min' (peso minimo) y 'todos'.
Uso: python3 exp_puntas_libres.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    cnt = {"max": [0, 0], "min": [0, 0], "todos": [0, 0]}
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        Q = (1 << m) - 1
        amax, amin = max(a), min(a)
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            bl = P.bloques(Q, p)
            if len(bl) < 2:
                continue
            buenas = set()
            for o in P.ordenes_anidados(Q, p, None):
                if (o[0], o[-1]) in buenas:
                    continue
                if P.vivo(Qn, P.cortes([P.masa(b) for b in o])):
                    buenas.add((o[0], o[-1]))
            for e1, e2 in itertools.permutations(bl, 2):
                ok = (e1, e2) in buenas
                for nombre, cond in (("max", a[p] == amax), ("min", a[p] == amin), ("todos", True)):
                    if cond:
                        cnt[nombre][0] += 1
                        cnt[nombre][1] += ok
                if not ok and a[p] == amax and len(ejemplos) < 10:
                    ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "E1": P.puntos(e1), "E2": P.puntos(e2), "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "pares_de_puntas_total_y_con_orden_vivo": cnt,
           "ejemplos_max": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "puntas_libres_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos_max"})
    for x in ejemplos[:5]:
        print("ej", x)


if __name__ == "__main__":
    main()
