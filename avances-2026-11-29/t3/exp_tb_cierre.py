"""Cierre de la clase TB en un paso, con orden de borrado libre.

TB(O): todo bloque del medio de O tiene masa <= peso maximo de sus puntos + 1.
Para cada orden TB del primer piso mide:
  cierre: existe (q, O') anidado con O' en TB o terminal, q cualquiera;
  cierre_qmax: lo mismo con q de peso maximo;
  vivo_qmax: existe continuacion viva con q de peso maximo.
Uso: python3 exp_tb_cierre.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def en_TB(P, Q, o):
    am = max(P.a[x] for x in P.puntos(Q))
    return all(P.masa(b) <= am + 1 for b in o[1:-1])


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    cnt = {"TB": 0, "muertos": 0, "sin_cierre": 0, "sin_cierre_qmax": 0, "sin_vivo_qmax": 0}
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
            pts = sorted(P.puntos(Qn), key=lambda x: -a[x])
            am = a[pts[0]]
            for o in P.ordenes_anidados(Q, p, None):
                if not en_TB(P, Qn, o):
                    continue
                cnt["TB"] += 1
                c = P.cortes([P.masa(b) for b in o])
                if not P.vivo(Qn, c):
                    cnt["muertos"] += 1
                cierre = cierre_max = vivo_max = False
                for q in pts:
                    Q2 = Qn & ~(1 << q)
                    fin = P.g.collinear(Q2)
                    es_max = a[q] == am
                    for o2 in P.ordenes_anidados(Qn, q, c):
                        tb2 = fin or en_TB(P, Q2, o2)
                        if tb2:
                            cierre = True
                            if es_max:
                                cierre_max = True
                        if es_max and not vivo_max:
                            if fin or P.vivo(Q2, P.cortes([P.masa(b) for b in o2])):
                                vivo_max = True
                        if cierre and (not es_max or (cierre_max and vivo_max)):
                            break
                    if cierre and cierre_max and vivo_max:
                        break
                    if not es_max and cierre:
                        break
                cnt["sin_cierre"] += not cierre
                cnt["sin_cierre_qmax"] += not cierre_max
                cnt["sin_vivo_qmax"] += not vivo_max
                if not cierre and len(ejemplos) < 10:
                    ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in o], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "ejemplos": ejemplos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "tb_cierre_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:5]:
        print("ej", x)


if __name__ == "__main__":
    main()
