"""Ascenso de colinas contra FC: minimiza los ordenes vivos del primer piso de un primer centro fijo.

Holgura = cantidad de ordenes vivos del piso del primer centro p (orden de borrado libre despues).
Holgura 0 seria un contraejemplo a FC: p no serviria de primer centro.
Movimientos: cambiar un peso, intercambiar dos pesos, acercar un peso a otro.
Uso: python3 colinas_fc.py geometria arranques pasos semilla
Geometrias: fano, ag23, cat7, cat8, cat9.
"""
import json
import os
import random
import sys
import time

from base import AQUI, ag23, catalogo3, fano, pesos
from pisos import Pisos


def holgura(m, R, a, p):
    P = Pisos(m, R, a)
    full = (1 << m) - 1
    Qn = full & ~(1 << p)
    vistos = {}
    n = 0
    for o in P.ordenes_anidados(full, p, None):
        c = P.cortes([P.masa(b) for b in o])
        if c not in vistos:
            vistos[c] = P.vivo(Qn, c)
        n += vistos[c]
    return n


def main():
    nombre, arranques, pasos, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = random.Random(semilla)
    if nombre == "fano":
        geos = [fano()]
    elif nombre == "ag23":
        geos = [ag23()]
    else:
        k = int(nombre[3:])
        geos = catalogo3(k, k)
    t0 = time.time()
    minimo = None
    mejor = None
    evals = 0
    hist = {}
    for s in range(arranques):
        m, R = rng.choice(geos)
        modo = rng.choice(["casi", "ancho", "perm", "u12", "geo"])
        a = pesos(m, rng, modo)
        p = rng.randrange(m)
        if Pisos(m, R, a).g.collinear(((1 << m) - 1) & ~(1 << p)):
            continue
        h = holgura(m, R, a, p)
        evals += 1
        for _ in range(pasos):
            b = list(a)
            mov = rng.random()
            i, j = rng.sample(range(m), 2)
            if mov < 0.4:
                b[i] = max(1, b[i] + rng.choice([-1, 1]) * rng.randint(1, max(1, max(a) // 10)))
            elif mov < 0.7:
                b[i], b[j] = b[j], b[i]
            else:
                b[i] = max(1, b[j] + rng.randint(-2, 2))
            h2 = holgura(m, R, b, p)
            evals += 1
            if h2 <= h:
                a, h = b, h2
            if h == 0:
                break
        hist[h] = hist.get(h, 0) + 1
        if minimo is None or h < minimo:
            minimo, mejor = h, {"m": m, "rectas": R, "a": a, "p": p}
        if h == 0:
            break
    out = {"geometria": nombre, "arranques": arranques, "pasos": pasos, "semilla": semilla, "evaluaciones": evals,
           "holgura_minima": minimo, "histograma_final": hist, "mejor": mejor, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "colinas_fc_%s_%d.json" % (nombre, semilla)), "w"), indent=1)
    print(out)


if __name__ == "__main__":
    main()
