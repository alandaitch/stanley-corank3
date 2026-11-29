"""Experimento: ordenes del primer piso que estan vivos, con orden de borrado libre.

Uso: python3 exp_todo_orden.py familia pruebas semilla
Mide para cada (instancia, primer centro, orden del primer piso):
  vivo: el orden admite una pila completa;
  admite: el orden admite un piso siguiente (algun centro, algun orden).
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, ag23, catalogo3, fano, pesos, rango3, restringir, sts13, sts15
from pisos import Pisos


def geos_de(familia, rng):
    if familia == "cat":
        L = catalogo3(5, 8)
        return lambda: rng.choice(L)
    if familia == "cat9":
        L = catalogo3(9, 9)
        return lambda: rng.choice(L)
    if familia == "fano":
        return lambda: fano()
    if familia == "ag23":
        return lambda: ag23()

    if familia == "sts13":
        return lambda: sts13()
    if familia == "sts15":
        return lambda: sts15()
    if familia in ("sub12", "azar11"):
        from base import azar_triples

        def grande():
            while True:
                if familia == "sub12":
                    m0, R0 = rng.choice([sts13(), sts15()])
                    k = rng.randint(10, 12)
                    m, R = restringir(m0, R0, rng.sample(range(m0), k))
                else:
                    m, R = azar_triples(rng.randint(9, 11), rng, densidad=rng.choice([0.6, 1.0]))
                if rango3(m, R):
                    return m, R
        return grande

    def sub():
        while True:
            m0, R0 = rng.choice([ag23(), sts13(), sts15()])
            k = rng.randint(6, 9)
            m, R = restringir(m0, R0, rng.sample(range(m0), k))
            if rango3(m, R):
                return m, R
    return sub


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    tot = vivos = admiten = 0
    muertos = []
    no_admiten = []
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
            for orden in P.ordenes_anidados(Q, p, None):
                c = P.cortes([P.masa(b) for b in orden])
                tot += 1
                v = P.vivo(Qn, c)
                ad = P.admite(Qn, c)
                vivos += v
                admiten += ad
                if not v and len(muertos) < 20:
                    muertos.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "admite": ad, "modo": modo})
                if not ad and len(no_admiten) < 20:
                    no_admiten.append({"m": m, "rectas": R, "a": a, "p": p, "orden": [P.puntos(b) for b in orden], "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "ordenes": tot, "vivos": vivos,
           "admiten": admiten, "muertos": muertos, "no_admiten": no_admiten, "seg": round(time.time() - t0, 1)}
    sufijo = "" if len(sys.argv) <= 4 else "_" + sys.argv[4].replace(",", "-")
    json.dump(out, open(os.path.join(AQUI, "registros", "todo_orden_%s_%d%s.json" % (familia, semilla, sufijo)), "w"), indent=1)
    print({k: v for k, v in out.items() if k not in ("muertos", "no_admiten")})
    for x in muertos[:6]:
        print("muerto", x)


if __name__ == "__main__":
    main()
