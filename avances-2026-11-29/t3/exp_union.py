"""Cierre en un paso de uniones de clases.

U1 = E1 o Em o TB.  U2 = U1 o E2.
Para cada orden O de la union: existe (q, O') anidado con O' en la union o terminal.
Uso: python3 exp_union.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_clases import clases
from exp_todo_orden import geos_de
from pisos import Pisos


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    uniones = {"U1": ("E1", "Em", "TB"), "U2": ("E1", "Em", "TB", "E2")}
    cnt = {u: [0, 0] for u in uniones}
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
            for o in P.ordenes_anidados(Q, p, None):
                cl = clases(P, Qn, o)
                en = {u: any(cl[n] for n in ns) for u, ns in uniones.items()}
                if not any(en.values()):
                    continue
                c = P.cortes([P.masa(b) for b in o])
                alcanza = {u: False for u in uniones}
                for q in P.puntos(Qn):
                    Q2 = Qn & ~(1 << q)
                    fin = P.g.collinear(Q2)
                    for o2 in P.ordenes_anidados(Qn, q, c):
                        if fin:
                            for u in uniones:
                                alcanza[u] = True
                            break
                        cl2 = clases(P, Q2, o2)
                        for u, ns in uniones.items():
                            if any(cl2[n] for n in ns):
                                alcanza[u] = True
                        if all(alcanza.values()):
                            break
                    if all(alcanza.values()):
                        break
                for u in uniones:
                    if en[u]:
                        cnt[u][0] += 1
                        if not alcanza[u]:
                            cnt[u][1] += 1
                            if u == "U2" and len(ejemplos) < 10:
                                ejemplos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in o], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "union_total_sincierre": cnt, "ejemplos": ejemplos,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "union_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "ejemplos"})
    for x in ejemplos[:5]:
        print("ej", x)


if __name__ == "__main__":
    main()
