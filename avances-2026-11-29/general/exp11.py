"""Experimento 11: pilas tropicales con orden prescrito y sin retroceso.

Para cada instancia y cada palabra al azar:
  (a) busqueda con retroceso: existe pila tropical con ese orden?
  (b) corrida voraz: en cada paso se toma una opcion al azar, sin retroceso.
Cuenta las corridas voraces que se traban (callejones sin salida).
"""
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb
from construir import Constructor, palabras_validas, h_de

def voraz(m, big, w, rng):
    c = Constructor(m, big)
    pesos = [0] * m
    for p in w[:3]:
        pesos[p] += 1
    T = ((0, 0, 0),)
    for i in range(3, len(w)):
        ops = c.pasos(pesos, T, w[i])
        if not ops:
            return i
        T = rng.choice(ops)
        pesos[w[i]] += 1
    return 0

if __name__ == "__main__":
    m, tope, reps = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    semilla = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    rng = random.Random(semilla)
    cat = geom.catalogo(m)
    tot = fall = dud = trabadas = corridas = 0
    t0 = time.time()
    for _ in range(reps):
        big = rng.choice(cat)
        a = [rng.randint(1, tope) for _ in range(m)]
        for w in palabras_validas(m, big, a, rng, 2):
            tot += 1
            c = Constructor(m, big, limite=4000, rng=random.Random(1))
            T = c.construir(w)
            if T is None:
                if c.nodos > c.limite:
                    dud += 1
                else:
                    fall += 1
                    print("FALLA orden prescrito", big, a, w, flush=True)
            else:
                assert hilb(clausura(T)) == geom.hvec_recursivo(geom.Geo(m, big, a))
            for _ in range(3):
                corridas += 1
                if voraz(m, big, w, rng):
                    trabadas += 1
    print("m", m, "tope", tope, "palabras", tot, "sin pila tropical", fall, "indecisas", dud,
          "| voraces", corridas, "trabadas", trabadas, "seg", round(time.time() - t0, 1), flush=True)
