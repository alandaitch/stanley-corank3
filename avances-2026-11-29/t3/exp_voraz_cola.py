"""Reglas voraces sin retroceso para armar sigma desde la cola.

En cada paso antepone un punto de fuera de la cola que mantiene el anidamiento.
G1: el mas liviano que sirve.  G2: el mas pesado que sirve.
Cola inicial: I1 = la de los puntos mas livianos; I2 = cualquier cola inicial (alguna sirve).
Uso: python3 exp_voraz_cola.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from lider import Lider


def colas_iniciales(L):
    m, g = L.m, L.g
    pts = list(range(m))
    for r in (2, 3):
        for Lf in itertools.permutations(pts, r):
            QL = sum(1 << x for x in Lf)
            if not g.collinear(QL):
                continue
            for zk in pts:
                if QL >> zk & 1 or g.collinear(QL | 1 << zk):
                    continue
                yield [zk] + list(Lf)


def voraz(L, cola, regla):
    m, a = L.m, L.a
    cola = list(cola)
    Q = sum(1 << x for x in cola)
    sup = L.piso(cola[0], cola[1:])
    while len(cola) < m:
        fuera = [x for x in range(m) if not Q >> x & 1]
        fuera.sort(key=lambda x: (a[x], x), reverse=(regla == "G2"))
        for x in fuera:
            inf = L.piso(x, cola)
            if L.anidado(sup, inf, a[cola[0]]):
                cola = [x] + cola
                Q |= 1 << x
                sup = inf
                break
        else:
            return None
    return cola


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    inst = 0
    ok = {"G1_I2": 0, "G2_I2": 0, "G1_I1": 0}
    malos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        inst += 1
        ini = list(colas_iniciales(L))
        liv = sorted(range(m), key=lambda x: (a[x], x))
        # I1: colas iniciales formadas por los puntos mas livianos
        ini1 = [c for c in ini if set(c) == set(liv[:len(c)])]
        r1 = any(voraz(L, c, "G1") for c in ini1)
        r2 = any(voraz(L, c, "G1") for c in ini)
        r3 = any(voraz(L, c, "G2") for c in ini)
        ok["G1_I1"] += r1
        ok["G1_I2"] += r2
        ok["G2_I2"] += r3
        if not r2 and len(malos) < 8:
            malos.append({"m": m, "rectas": R, "a": a, "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "instancias": inst, "exitos": ok,
           "malos_G1_I2": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "voraz_cola_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos_G1_I2"})
    for x in malos[:4]:
        print("malo", x)


if __name__ == "__main__":
    main()
