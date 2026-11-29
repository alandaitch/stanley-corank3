"""Rasgos de los ordenes V2-vivos y V2-muertos del primer piso.

V2: el centro siguiente esta siempre en el primer bloque.
Predicados sobre el orden O = (B_1, ..., B_d), con Q el conjunto de puntos del piso:
  P1: B_1 contiene un punto de peso maximo de Q.
  P2: B_1 contiene un punto de peso maximo de Q menos B_d.
  P3: el punto mas pesado de B_1 pesa al menos lo que cualquier punto de B_2.
Uso: python3 exp_v2_rasgos.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from exp_variantes import Variante
from pisos import Pisos


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    tabla = {}
    ejemplos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        V = Variante(P, "V2")
        Q = (1 << m) - 1
        for p in range(m):
            Qn = Q & ~(1 << p)
            if P.g.collinear(Qn):
                continue
            pts = P.puntos(Qn)
            am = max(a[x] for x in pts)
            for o in P.ordenes_anidados(Q, p, None):
                v = V.vivo(Qn, o)
                b1 = P.puntos(o[0])
                p1 = any(a[x] == am for x in b1)
                resto = [x for x in pts if not o[-1] >> x & 1]
                am2 = max(a[x] for x in resto)
                p2 = any(a[x] == am2 for x in b1)
                p3 = len(o) < 2 or max(a[x] for x in b1) >= max(a[x] for x in P.puntos(o[1]))
                key = "P1=%d P2=%d P3=%d" % (p1, p2, p3)
                d = tabla.setdefault(key, [0, 0])
                d[0] += 1
                d[1] += v
                if p1 and not v and len(ejemplos) < 10:
                    ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in o], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "tabla_total_vivos": tabla,
           "ejemplos_P1_muertos": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "v2rasgos_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    for k in sorted(tabla):
        print(k, tabla[k])
    for x in ejemplos[:6]:
        print("ej", x)


if __name__ == "__main__":
    main()
