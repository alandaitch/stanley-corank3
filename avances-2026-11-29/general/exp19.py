"""Experimento 19: orden prescrito en instancias grandes (C++), palabras al azar."""
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar
from exp15 import palabra_azar
from exp18 import pg23, ag23
from exp5 import singer

if __name__ == "__main__":
    modo = sys.argv[1]
    rng = random.Random(int(sys.argv[2]))
    cuenta = {"si": 0, "no": 0, "?": 0}
    t0 = time.time()
    if modo == "pg3":
        m, big = pg23()
        tope, reps = int(sys.argv[3]), int(sys.argv[4])
        for r in range(reps):
            a = [rng.randint(1, tope) for _ in range(m)]
            w = palabra_azar(m, big, a, rng)
            est, nod, T = correr(m, big, w, limite=200000, tiempo=500)
            if est == "si":
                assert verificar(m, big, w, T)
            cuenta[est] += 1
            print("PG(2,3) pesos <=", tope, "masa", sum(a), est, "nodos", nod, flush=True)
    elif modo == "pg4":
        v, D = singer(4)
        big = [tuple(sorted((d + i) % v for d in D)) for i in range(v)]
        for r in range(int(sys.argv[3])):
            w = palabra_azar(v, big, [1] * v, rng)
            est, nod, T = correr(v, big, w, limite=200000, tiempo=900)
            if est == "si":
                assert verificar(v, big, w, T)
            cuenta[est] += 1
            print("PG(2,4) pesos uno", est, "nodos", nod, flush=True)
    elif modo == "cat":
        m, tope, reps = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
        cat = geom.catalogo(m)
        for r in range(reps):
            big = rng.choice(cat)
            a = [rng.randint(1, tope) for _ in range(m)]
            w = palabra_azar(m, big, a, rng)
            est, nod, T = correr(m, big, w, limite=200000, tiempo=300)
            if est == "si":
                assert verificar(m, big, w, T)
            if est != "si":
                print(est, big, a, w, flush=True)
            cuenta[est] += 1
    print(modo, sys.argv[2:], cuenta, "seg", round(time.time() - t0, 1), flush=True)
