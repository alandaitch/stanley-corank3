"""Experimento 13: corrida voraz con el invariante IT (inflable en todo punto).

Un estado es IT si cada punto presente admite un paso de inflado monotono.
La corrida voraz toma, en cada paso, una opcion al azar entre las que son IT.
Si ninguna opcion es IT, la corrida se traba.
"""
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from construir import Constructor, palabras_validas

def es_it(c, pesos, T):
    for p in range(c.m):
        if pesos[p] > 0 and not c.pasos(pesos, T, p):
            return False
    return True

def voraz_it(m, big, w, rng):
    c = Constructor(m, big)
    pesos = [0] * m
    for p in w[:3]:
        pesos[p] += 1
    T = ((0, 0, 0),)
    for i in range(3, len(w)):
        ops = c.pasos(pesos, T, w[i])
        rng.shuffle(ops)
        p2 = pesos[:]
        p2[w[i]] += 1
        elegido = None
        for T2 in ops:
            if es_it(c, p2, T2):
                elegido = T2
                break
        if elegido is None:
            return i, len(ops)
        T, pesos = elegido, p2
    return 0, 0

if __name__ == "__main__":
    m, tope, reps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 5)
    cat = geom.catalogo(m)
    corridas = trabadas = 0
    t0 = time.time()
    for _ in range(reps):
        big = rng.choice(cat)
        a = [rng.randint(1, tope) for _ in range(m)]
        for w in palabras_validas(m, big, a, rng, 2):
            corridas += 1
            i, nops = voraz_it(m, big, w, rng)
            if i:
                trabadas += 1
                print("TRABADA", big, a, w, "paso", i, "opciones", nops, flush=True)
    print("m", m, "tope", tope, "corridas voraces IT", corridas, "trabadas", trabadas,
          "seg", round(time.time() - t0, 1), flush=True)
