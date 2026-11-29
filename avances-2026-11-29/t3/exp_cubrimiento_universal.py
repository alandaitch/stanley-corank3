"""Cubrimiento universal: para un primer centro p, existe un segundo centro q tal que
todo orden del piso de q queda anidado en algun orden del piso de p.

UC: todo orden del piso de q. UCv: todo orden vivo del piso de q (vivo en N - p).
Si UCv vale para algun q con algun orden vivo, p sirve de primer centro.
Mide tambien que rango de peso tiene el q universal.
Uso: python3 exp_cubrimiento_universal.py familia pruebas semilla [modos]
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
    cnt = {"centros": 0, "con_UC": 0, "con_UCv": 0, "UC_con_q_maximo": 0}
    por_pares = {}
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
            cnt["centros"] += 1
            inferiores = set(P.cortes([P.masa(b) for b in o]) for o in P.ordenes_anidados(Q, p, None))
            npar = sum(1 for b in P.bloques(Q, p) if bin(b).count("1") == 2)
            pts = sorted(P.puntos(Qn), key=lambda x: -a[x])
            uc = ucv = ucmax = False
            for q in pts:
                Q2 = Qn & ~(1 << q)
                fin = P.g.collinear(Q2)
                tau = a[q]
                todo = True
                todo_vivo = True
                hay_vivo = False
                for o2 in P.ordenes_anidados(Qn, q, None):
                    c2 = P.cortes([P.masa(b) for b in o2])
                    cubierto = any(all(P.cabe(lp, ci, tau) for lp in c2) for ci in inferiores)
                    vivo = fin or P.vivo(Q2, c2)
                    hay_vivo = hay_vivo or vivo
                    if not cubierto:
                        todo = False
                        if vivo:
                            todo_vivo = False
                            break
                if todo:
                    uc = True
                    if a[q] == a[pts[0]]:
                        ucmax = True
                if todo_vivo and hay_vivo:
                    ucv = True
                if uc and ucv:
                    break
            cnt["con_UC"] += uc
            cnt["con_UCv"] += ucv
            cnt["UC_con_q_maximo"] += ucmax
            d = por_pares.setdefault(npar, [0, 0, 0])
            d[0] += 1
            d[1] += uc
            d[2] += ucv
            if not ucv and len(ejemplos) < 8:
                ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt,
           "por_pares_del_piso_de_p": por_pares, "ejemplos_sin_UCv": ejemplos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "uc_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos_sin_UCv"})
    for x in ejemplos[:4]:
        print("ej", x)


if __name__ == "__main__":
    main()
