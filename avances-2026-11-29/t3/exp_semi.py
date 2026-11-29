"""Ordenes semiordenados con R1 despues de un primer centro libre.

Un orden de un piso es semiordenado si existe un representante r(B) en cada bloque B
tal que los bloques van por peso decreciente de r(B).
Mide: instancias con pila, pares (instancia, primer centro) con pila.
Uso: python3 exp_semi.py familia pruebas semilla [modos]
"""
import itertools
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from pisos import Pisos


def semiordenes(P, Q, j, clave):
    """Ordenes semiordenados del piso de centro j en Q. clave: peso con desempate."""
    bl = P.bloques(Q, j)
    reps = [sorted(P.puntos(b), key=clave) for b in bl]
    vistos = set()
    for eleccion in itertools.product(*[range(len(r)) for r in reps]):
        orden = tuple(b for _, b in sorted(zip([clave(reps[i][e]) for i, e in enumerate(eleccion)], bl)))
        if orden not in vistos:
            vistos.add(orden)
            yield orden


def existe(P, sigma, clave):
    """Pila anidada con orden de borrado sigma y pisos semiordenados."""
    m = P.m
    Q = (1 << m) - 1
    centros = []
    for x in sigma:
        if P.g.collinear(Q):
            break
        centros.append((x, Q))
        Q &= ~(1 << x)
    # programacion dinamica: conjunto de cortes alcanzables por piso
    prev = None
    for idx, (x, Qx) in enumerate(centros):
        nuevos = set()
        for o in semiordenes(P, Qx, x, clave):
            c = P.cortes([P.masa(b) for b in o])
            if prev is None:
                nuevos.add(c)
            else:
                tau = P.a[x]
                for cp in prev:
                    if all(P.cabe(lp, cp, tau) for lp in c):
                        nuevos.add(c)
                        break
        if not nuevos:
            return False
        prev = nuevos
    return True


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    inst = con = pares = pares_ok = 0
    malos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        clave = lambda x: (-a[x], x)
        dec = sorted(range(m), key=clave)
        inst += 1
        alguna = False
        for p in range(m):
            if P.g.collinear(((1 << m) - 1) & ~(1 << p)):
                continue
            pares += 1
            if existe(P, [p] + [x for x in dec if x != p], clave):
                pares_ok += 1
                alguna = True
        con += alguna
        if not alguna and len(malos) < 8:
            malos.append({"m": m, "rectas": R, "a": a, "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "instancias": inst, "con_pila": con,
           "pares": pares, "pares_con_pila": pares_ok, "malos": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "semi_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:4]:
        print("malo", x)


if __name__ == "__main__":
    main()
