"""Lista las cadenas universales de nivel 2 de los primeros centros sin nivel 1.

Para cada caso muestra los pares (q, r) universales, el rango de peso de q y de r en lo que queda,
y si {p, q, r} es una recta.
Uso: python3 ver_cadenas.py geometria instancias semilla modos
"""
import random
import sys

from base import ag23, fano, pesos
from pisos import Pisos

nombre, inst, semilla, modos = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(",")
rng = random.Random(semilla)
m, R = {"fano": fano, "ag23": ag23}[nombre]()
lineas = [set(l) for l in R]
resumen = {"casos": 0, "con_recta": 0, "q_max": 0, "r_max": 0, "q_max_y_recta": 0}
mostrados = 0


def cubiertos(P, Qc, q, dc):
    Q2 = Qc & ~(1 << q)
    tau = P.a[q]
    todos, cub = set(), set()
    for o2 in P.ordenes_anidados(Qc, q, None):
        c2 = P.cortes([P.masa(b) for b in o2])
        if c2 in todos:
            continue
        todos.add(c2)
        if any(all(P.cabe(lp, ci, tau) for lp in c2) for ci in dc):
            cub.add(c2)
    return Q2, todos, cub


for _ in range(inst):
    a = pesos(m, rng, rng.choice(modos))
    P = Pisos(m, R, a)
    Q = (1 << m) - 1
    for p in range(m):
        Qn = Q & ~(1 << p)
        dc0 = set(P.cortes([P.masa(b) for b in o]) for o in P.ordenes_anidados(Q, p, None))
        nivel1 = False
        datos = {}
        for q in P.puntos(Qn):
            Q2, todos, cub = cubiertos(P, Qn, q, dc0)
            if cub == todos:
                nivel1 = True
                break
            datos[q] = (Q2, cub)
        if nivel1:
            continue
        cadenas = []
        for q, (Q2, cub) in datos.items():
            if not cub:
                continue
            for r in P.puntos(Q2):
                _, todos3, cub3 = cubiertos(P, Q2, r, cub)
                if cub3 == todos3:
                    cadenas.append((q, r))
        if not cadenas:
            continue
        resumen["casos"] += 1
        rq = sorted(P.puntos(Qn), key=lambda x: -a[x])
        es_recta = lambda q, r: {p, q, r} in lineas
        resumen["con_recta"] += any(es_recta(q, r) for q, r in cadenas)
        resumen["q_max"] += any(q == rq[0] for q, r in cadenas)
        resumen["r_max"] += any(r == [x for x in rq if x != q][0] for q, r in cadenas)
        resumen["q_max_y_recta"] += any(q == rq[0] and es_recta(q, r) for q, r in cadenas)
        if mostrados < 6:
            mostrados += 1
            print("pesos", a, "p", p, "cadenas (q, r, recta):", [(q, r, es_recta(q, r)) for q, r in cadenas], "rangos", {x: i for i, x in enumerate(rq)})
print(resumen)
