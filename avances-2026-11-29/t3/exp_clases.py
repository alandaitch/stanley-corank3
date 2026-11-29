"""Clases de ordenes: inclusion en 'vivo' y cierre en un paso.

Clases sobre un orden O = (B_1, ..., B_d) de los puntos Q:
  E1: el bloque de un punto de peso maximo esta en una punta.
  Em: un bloque de masa maxima esta en una punta.
  E1oEm: E1 o Em.   E1yEm: E1 y Em.
  E2: las dos puntas contienen los dos puntos mas pesados (uno en cada punta o los dos en una).
  TB: todo bloque del medio tiene masa <= peso maximo + 1 (invariante del Teorema B).
Para cada clase: ordenes en la clase, muertos, y sin continuacion dentro de la clase (q libre).
Uso: python3 exp_clases.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def clases(P, Q, o):
    pts = sorted(P.puntos(Q), key=lambda x: -P.a[x])
    am = P.a[pts[0]]
    puntas = (o[0], o[-1])
    ends = o[0] | o[-1]
    e1 = any(P.a[x] == am and ends >> x & 1 for x in pts)
    mm = max(P.masa(b) for b in o)
    em = any(P.masa(b) == mm for b in puntas)
    e2 = len(pts) < 2 or (ends >> pts[0] & 1 and ends >> pts[1] & 1)
    tb = all(P.masa(b) <= am + 1 for b in o[1:-1])
    return {"E1": e1, "Em": em, "E1oEm": e1 or em, "E1yEm": e1 and em, "E2": e2, "TB": tb}


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    nombres = ["E1", "Em", "E1oEm", "E1yEm", "E2", "TB"]
    cnt = {n: [0, 0, 0] for n in nombres}  # en clase, muertos, sin cierre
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
                if not any(cl.values()):
                    continue
                c = P.cortes([P.masa(b) for b in o])
                v = P.vivo(Qn, c)
                # continuaciones: clases alcanzables en un paso
                alcanza = {n: False for n in nombres}
                for q in P.puntos(Qn):
                    Q2 = Qn & ~(1 << q)
                    fin = P.g.collinear(Q2)
                    for o2 in P.ordenes_anidados(Qn, q, c):
                        if fin:
                            for n in nombres:
                                alcanza[n] = True
                            break
                        cl2 = clases(P, Q2, o2)
                        for n in nombres:
                            if cl2[n]:
                                alcanza[n] = True
                    if all(alcanza.values()):
                        break
                for n in nombres:
                    if cl[n]:
                        cnt[n][0] += 1
                        cnt[n][1] += (not v)
                        cnt[n][2] += (not alcanza[n])
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "clase_total_muertos_sincierre": cnt,
           "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "clases_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
