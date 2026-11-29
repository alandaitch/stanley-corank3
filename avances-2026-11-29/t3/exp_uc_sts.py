"""Cubrimiento universal de nivel 1 y 2 en geometrias mas grandes (por ejemplo STS(13)).

Nivel 1: existe q tal que todo orden del piso de q anida en algun orden del piso de p.
Nivel 2: existen q y r tales que todo orden del piso de r se extiende hacia abajo.
Uso: python3 exp_uc_sts.py geometria instancias semilla modos [centros_por_instancia] [kmax]
"""
import json
import os
import random
import sys
import time

from base import AQUI, ag23, pesos, sts13, sts15
from exp_uc_k import nivel
from pisos import Pisos


def main():
    nombre, inst, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",")
    por_inst = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    kmax = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    rng = random.Random(semilla)
    m, R = {"ag23": ag23, "sts13": sts13, "sts15": sts15}[nombre]()
    t0 = time.time()
    hist = {}
    casos = []
    for i in range(inst):
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        P = Pisos(m, R, a)
        Q = (1 << m) - 1
        for p in rng.sample(range(m), por_inst):
            k = nivel(P, Q, p, kmax)
            hist[str(k)] = hist.get(str(k), 0) + 1
            casos.append({"a": a, "p": p, "modo": modo, "nivel": k})
            json.dump({"geometria": nombre, "semilla": semilla, "kmax": kmax, "histograma": hist, "casos": casos,
                       "seg": round(time.time() - t0, 1)},
                      open(os.path.join(AQUI, "registros", "uc_sts_%s_%d.json" % (nombre, semilla)), "w"), indent=1)
            print(nombre, modo, "p", p, "nivel", k, "seg", round(time.time() - t0, 1), flush=True)
    print(hist)


if __name__ == "__main__":
    main()
