"""Que centros siguientes sirven a un orden vivo del primer piso.

Para cada orden vivo O (y para los de la clase E1) mide que conjuntos de centros q
tienen una continuacion viva:
  r1: q de peso maximo;  r2: q entre los dos mas pesados;  r3: entre los tres mas pesados;
  punta: q en el primer o ultimo bloque;  gstar: q en el bloque del mas pesado.
Uso: python3 exp_centros.py familia pruebas semilla [modos]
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
    claves = ["r1", "r2", "r3", "punta", "gstar", "punta_o_r1"]
    cnt = {"todos": {k: 0 for k in claves}, "E1": {k: 0 for k in claves}}
    tot = {"todos": 0, "E1": 0}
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
            pts = sorted(P.puntos(Qn), key=lambda x: -a[x])
            for orden in P.ordenes_anidados(Q, p, None):
                c = P.cortes([P.masa(b) for b in orden])
                if not P.vivo(Qn, c):
                    continue
                buenos = set(q for q in pts if P.vivo_centro(Qn, q, c))
                gst = [b for b in orden if b >> pts[0] & 1][0]
                e1 = gst in (orden[0], orden[-1])
                puntas = orden[0] | orden[-1]
                f = {"r1": pts[0] in buenos,
                     "r2": any(q in buenos for q in pts[:2]),
                     "r3": any(q in buenos for q in pts[:3]),
                     "punta": any(puntas >> q & 1 for q in buenos),
                     "gstar": any(gst >> q & 1 for q in buenos)}
                f["punta_o_r1"] = f["punta"] or f["r1"]
                for nombre, cond in (("todos", True), ("E1", e1)):
                    if cond:
                        tot[nombre] += 1
                        for k in claves:
                            cnt[nombre][k] += f[k]
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "total": tot, "con_centro": cnt,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "centros_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
