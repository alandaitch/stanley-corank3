"""Rasgos de los ordenes muertos del primer piso (orden de borrado libre).

Uso: python3 exp_muertos.py familia pruebas semilla [modos]
Rasgos de un orden muerto:
  g1: el bloque del punto mas pesado esta en una punta;
  gm: el bloque de mayor masa esta en una punta.
"""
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
    tot = muertos = 0
    cuenta = {"g1_punta": 0, "gm_punta": 0, "g1_primero_o_ultimo_y_gm": 0}
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        Q = (1 << m) - 1
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            pts = P.puntos(Qn)
            amax = max(a[x] for x in pts)
            pesados = [x for x in pts if a[x] == amax]
            for orden in P.ordenes_anidados(Q, p, None):
                c = P.cortes([P.masa(b) for b in orden])
                tot += 1
                if P.vivo(Qn, c):
                    continue
                muertos += 1
                puntas = (orden[0], orden[-1])
                g1 = any(b >> x & 1 for b in puntas for x in pesados)
                mm = max(P.masa(b) for b in orden)
                gm = any(P.masa(b) == mm for b in puntas)
                cuenta["g1_punta"] += g1
                cuenta["gm_punta"] += gm
                cuenta["g1_primero_o_ultimo_y_gm"] += (g1 and gm)
                if g1 and len(ejemplos) < 12:
                    ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "ordenes": tot, "muertos": muertos,
           "cuenta": cuenta, "ejemplos": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "muertos_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:8]:
        print("ej", x)


if __name__ == "__main__":
    main()
