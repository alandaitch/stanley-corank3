"""Reconstruye las instancias 141 a 160 de STS(25) de exp_grandes.py (semilla 1).

La busqueda con la regla Pa no termino en una de ellas dentro del tiempo de la corrida.
Este programa prueba cada instancia con un limite chico de nodos y un tope de trabajo por nodo.
Para la instancia lenta prueba todos los primeros centros.
"""
import json
import os
import random
import signal
import time

from bloques import tabla_rectas
from exp_grandes import sts21, sts25
from nucleo import AQUI, MODOS, anidada, buscar_r1, pesos


class Tarde(Exception):
    pass


def alarma(*_):
    raise Tarde


signal.signal(signal.SIGALRM, alarma)


def con_tope(seg, m, R, a, p):
    signal.alarm(seg)
    try:
        e, pila = buscar_r1(m, R, a, limite=10**7, primero=p)
    except Tarde:
        return "tiempo", None
    finally:
        signal.alarm(0)
    return e, pila


rng = random.Random(1)
m, R = sts21()
for i in range(400):
    pesos(m, rng, rng.choice(MODOS))
m, R = sts25()
otros = tabla_rectas(m, R)
out = []
for i in range(1, 161):
    modo = rng.choice(MODOS)
    a = pesos(m, rng, modo)
    if i <= 140:
        continue
    r = sorted(range(m), key=lambda x: (-a[x], x))
    pa = otros[r[0]][r[1]][0]
    e, pila = con_tope(5, m, R, a, pa)
    print("instancia", i, modo, "Pa:", e, flush=True)
    if e != "si":
        res = {}
        for p in range(m):
            e2, pila = con_tope(3, m, R, a, p)
            res[p] = e2
        print("   pesos", a, "primero de Pa", pa, flush=True)
        print("   por primer centro (tope 3 s):", res, flush=True)
        out.append({"instancia": i, "modo": modo, "pesos": a, "primero_Pa": pa, "Pa_tope_5s": e, "por_primer_centro_tope_3s": res})
        json.dump(out, open(os.path.join(AQUI, "registros", "caso_sts25.json"), "w"), indent=1)
        break
json.dump(out, open(os.path.join(AQUI, "registros", "caso_sts25.json"), "w"), indent=1)
