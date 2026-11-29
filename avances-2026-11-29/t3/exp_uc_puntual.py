"""Cubrimiento universal de nivel 1 contra cubrimiento puntual.

Puntual: toda union propia no vacia S de bloques superiores tiene una union propia T de bloques inferiores
con a(S) <= a(T) <= a(S) + tau.
Universal: todo orden superior anida en algun orden inferior.
Universal implica puntual. Mide si vale la vuelta.
Uso: python3 exp_uc_puntual.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    cnt = {"uni_y_puntual": 0, "solo_puntual": 0, "ninguno": 0, "solo_universal": 0}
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
            bl = P.bloques(Q, p)
            masas_inf = [P.masa(b) for b in bl]
            total_inf = sum(masas_inf)
            sumas_inf = set()
            for r in range(1, len(bl)):
                for sub in itertools.combinations(masas_inf, r):
                    sumas_inf.add(sum(sub))
            sumas_inf = sorted(sumas_inf)
            dc = set(P.cortes([P.masa(b) for b in o]) for o in P.ordenes_anidados(Q, p, None))
            for q in P.puntos(Qn):
                tau = a[q]
                bs = P.bloques(Qn, q)
                if len(bs) < 2:
                    continue
                ms = [P.masa(b) for b in bs]
                puntual = True
                for r in range(1, len(bs)):
                    for sub in itertools.combinations(ms, r):
                        s = sum(sub)
                        if not P.cabe(s, sumas_inf, tau):
                            puntual = False
                            break
                    if not puntual:
                        break
                uni = True
                vistos = set()
                for o2 in P.ordenes_anidados(Qn, q, None):
                    c2 = P.cortes([P.masa(b) for b in o2])
                    if c2 in vistos:
                        continue
                    vistos.add(c2)
                    if not any(all(P.cabe(lp, ci, tau) for lp in c2) for ci in dc):
                        uni = False
                        break
                key = "uni_y_puntual" if uni and puntual else "solo_puntual" if puntual else "solo_universal" if uni else "ninguno"
                cnt[key] += 1
                if key == "solo_puntual" and len(ejemplos) < 5:
                    ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "q": q})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "cuenta": cnt, "ejemplos_solo_puntual": ejemplos}
    json.dump(out, open(os.path.join(AQUI, "registros", "uc_puntual_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print(out["cuenta"])
    for x in ejemplos[:2]:
        print("ej", x)


if __name__ == "__main__":
    main()
