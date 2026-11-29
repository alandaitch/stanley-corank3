"""Busca la N mas chica (por masa) sin par (marco de puntos, orden) puro.

Configuraciones chicas con todos los vectores de pesos en {1,2,3} (modulo nada).
Marcos: ternas independientes de puntos de N. Ordenes: grob.ORDENES (22).
Uso: python3 chicos.py CONF SALIDA.jsonl
"""
import itertools
import json
import sys
import time

from grob import Campo, Geo, Monos, defecto, det3, hvec_subsets, matroide, medir

F7 = Campo(7)
CONF = {
    "U34": (7, [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]),
    "U35": (7, [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 3)]),
    "casihaz3": (7, [(1, 0, 0), (1, 1, 0), (1, 2, 0), (0, 0, 1)]),
    "casihaz4": (7, [(1, 0, 0), (1, 1, 0), (1, 2, 0), (1, 3, 0), (0, 0, 1)]),
    "recta3+2": (7, [(1, 0, 0), (1, 1, 0), (1, 2, 0), (0, 0, 1), (1, 3, 1)]),
    "MK4": (7, [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]),
}


def correr(nom, maxw, salida, limite=165):
    q, vecs = CONF[nom]
    F = Campo(q)
    big = matroide(F, vecs)
    m = len(vecs)
    t0 = time.time()
    with open(salida, "a") as fo:
        for a in itertools.product(range(1, maxw + 1), repeat=m):
            if time.time() - t0 > limite:
                print("corte", nom, a)
                break
            g = Geo(m, big, list(a))
            h = hvec_subsets(g)
            d = g.n - 3
            MN = Monos(d + 1)
            buenos = 0
            tot = 0
            dmin = 99
            for T in itertools.combinations(range(m), 3):
                b = [vecs[i] for i in T]
                if det3(F, *b) == 0:
                    continue
                res, hil = medir(F, g, vecs, b, "K", MN=MN)
                assert hil[:d + 1] == h
                tot += 1
                if any(pu for pu, S in res.values()):
                    buenos += 1
                dmin = min(dmin, min(defecto(S, d) for pu, S in res.values()))
            r = {"conf": nom, "a": list(a), "n": g.n, "marcos": tot, "marcos_con_puro": buenos, "defecto_min": dmin}
            fo.write(json.dumps(r) + "\n")
            if buenos == 0:
                print("SIN PURO", r, flush=True)


if __name__ == "__main__":
    correr(sys.argv[1], int(sys.argv[2]), sys.argv[3])
