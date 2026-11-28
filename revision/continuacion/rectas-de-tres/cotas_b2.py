"""Corolario B2 con holgura c: b_(i+2) + b_(i+3) <= b_i + c. ¿Desde qué c aparece un p_1 sin pila R1?
También mide cuántas veces falla (H) para el orden R1.
Uso: python3 cotas_b2.py N semilla
"""
import json
import random
import sys
from comun import Geo, pisos, todos_r1
from cotas import r1_existe
from teo_b import geo_tres, STS, cumple_H


def pesos_c(m, rng, c):
    while True:
        b = sorted(rng.randint(1, 4) for _ in range(3))
        while len(b) < m - 1:
            lo = max(b[-1], b[-2] + b[-3] - c)
            b.append(lo + rng.choice([0, 0, 1, 2]))
        b = b[::-1]
        if all(b[i + 2] + b[i + 3] <= b[i] + c for i in range(m - 4)):
            return b


def main(N, sem):
    rng = random.Random(sem)
    out = {}
    for c in (1, 2, 3, 4, 6, 10):
        tot = sinH = sinpila = 0
        ej = []
        for _ in range(N):
            if rng.random() < .5:
                m = 7
                largas = STS(7)
            else:
                m = rng.randint(6, 9)
                largas = geo_tres(m, rng)
            geo = Geo(m, largas)
            p1 = rng.randrange(m)
            b = pesos_c(m, rng, c)
            otros = [x for x in range(m) if x != p1]
            rng.shuffle(otros)
            a = [0] * m
            a[p1] = rng.randint(1, 30)
            for x, w in zip(otros, b):
                a[x] = w
            tot += 1
            os_ = todos_r1(geo, a, p1)
            if any(not cumple_H(geo, a, o, pisos(geo, o))[0] for o in os_):
                sinH += 1
            if not any(r1_existe(geo, a, o) for o in os_):
                sinpila += 1
                ej.append({"m": m, "rectas": largas, "a": a, "p1": p1})
        out[c] = {"instancias": tot, "algun_orden_sin_H": sinH, "sin_pila_R1": sinpila, "ejemplos": ej[:3]}
        print(c, tot, sinH, sinpila, ej[:1], flush=True)
    json.dump(out, open(f"cotas_b2_{sem}.json", "w"), indent=1)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
