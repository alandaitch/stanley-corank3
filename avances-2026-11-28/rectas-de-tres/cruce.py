"""Cruce de dos buscadores de R1 en instancias chicas con rectas de hasta 4 puntos.

Programa 1: pilas.py. Programa 2: heavyfirst.py de la carpeta base.
Cuenta acuerdos y desacuerdos, con atencion a las respuestas negativas.
Uso: python3 cruce.py pruebas semilla
"""
import json
import os
import random
import sys

from nucleo import AQUI, Geo, buscar_r1, catalogo, pesos

sys.path.insert(0, os.path.join(AQUI, "..", ".."))
from heavyfirst import feasible_seq, heavy_sequence  # noqa: E402


def main():
    pruebas, semilla = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(semilla)
    base = []
    for m in (6, 7, 8):
        base += [(m, [tuple(L) for L in big]) for big in catalogo(m) if all(len(L) <= 5 for L in big)]
    cuenta = {"si-si": 0, "no-no": 0, "desacuerdo": 0, "limite": 0}
    for i in range(pruebas):
        m, R = rng.choice(base)
        a = pesos(m, rng, rng.choice(["casi", "casi2", "perm", "geo", "u5", "pocos"]))
        if len(set(a)) < m:
            continue  # heavy_sequence fija un desempate; con pesos distintos no hay desempates
        todas = [tuple(sorted(L)) for L in Geo(m, R, a).lines]
        for p in range(m):
            e1 = buscar_r1(m, R, a, limite=10**6, primero=p)[0]
            r = feasible_seq(m, todas, a, heavy_sequence(m, a, p), limit=3 * 10**6)
            e2 = "limite" if r is None else ("si" if r else "no")
            if "limite" in (e1, e2):
                cuenta["limite"] += 1
            elif e1 == e2:
                cuenta[e1 + "-" + e2] += 1
            else:
                cuenta["desacuerdo"] += 1
                print("DESACUERDO", m, R, a, p, e1, e2, flush=True)
    print(cuenta)
    json.dump(cuenta, open(os.path.join(AQUI, "registros", "cruce_%d.json" % semilla), "w"))


if __name__ == "__main__":
    main()
