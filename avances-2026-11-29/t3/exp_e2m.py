"""Clase E2m: los dos bloques de mayor masa estan en las dos puntas.

Con empates de masa: existe una eleccion de dos bloques de masa maxima y segunda en las puntas.
Mide sobre todos los ordenes del primer piso (enumeracion completa):
  ordenes en E2m, muertos, y sin continuacion en E2m en un paso (cierre), con q libre y con q de peso maximo.
Uso: python3 exp_e2m.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def en_E2m(P, o):
    """Las puntas son dos bloques de mayor masa (multiconjunto de las dos masas maximas)."""
    if len(o) <= 2:
        return True
    ms = sorted((P.masa(b) for b in o), reverse=True)
    return sorted([P.masa(o[0]), P.masa(o[-1])], reverse=True) == ms[:2]


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    cnt = {"E2m": 0, "muertos": 0, "sin_cierre": 0, "sin_cierre_qmax": 0, "primeros_centros": 0}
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
            cnt["primeros_centros"] += 1
            pts = P.puntos(Qn)
            am = max(a[x] for x in pts)
            for o in P.ordenes_anidados(Q, p, None):
                if not en_E2m(P, o):
                    continue
                cnt["E2m"] += 1
                c = P.cortes([P.masa(b) for b in o])
                if not P.vivo(Qn, c):
                    cnt["muertos"] += 1
                    if len(ejemplos) < 10:
                        ejemplos.append({"tipo": "muerto", "m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in o], "modo": modo})
                cierre = cierre_max = False
                for q in sorted(pts, key=lambda x: -a[x]):
                    Q2 = Qn & ~(1 << q)
                    fin = P.g.collinear(Q2)
                    for o2 in P.ordenes_anidados(Qn, q, c):
                        if fin or en_E2m(P, o2):
                            cierre = True
                            if a[q] == am:
                                cierre_max = True
                            break
                    if cierre and (cierre_max or a[q] < am):
                        break
                if not cierre:
                    cnt["sin_cierre"] += 1
                    if len(ejemplos) < 10:
                        ejemplos.append({"tipo": "sin_cierre", "m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in o], "modo": modo})
                if not cierre_max:
                    cnt["sin_cierre_qmax"] += 1
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "ejemplos": ejemplos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "e2m_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:6]:
        print("ej", x)


if __name__ == "__main__":
    main()
