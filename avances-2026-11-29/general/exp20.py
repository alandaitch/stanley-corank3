"""Experimento 20: busqueda adversaria contra el orden prescrito.

Ascenso de colinas sobre (pesos, palabra). Objetivo: nodos del buscador en C++.
Un resultado "no" o "?" se revisa con el constructor exhaustivo en Python.
"""
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar
from construir import Constructor, h_de
from exp15 import palabra_azar

def valida(m, big, w):
    pes = [0] * m
    for p in w[:3]:
        pes[p] += 1
    return len(set(w[:3])) == 3 and h_de(m, big, pes) is not None

if __name__ == "__main__":
    m, tope, arranques, pasos = (int(x) for x in sys.argv[1:5])
    rng = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 3)
    cat = geom.catalogo(m)
    peor = 0
    t0 = time.time()
    raros = 0
    for _ in range(arranques):
        big = rng.choice(cat)
        a = [rng.randint(1, tope) for _ in range(m)]
        w = palabra_azar(m, big, a, rng)
        est, nod, T = correr(m, big, w, limite=50000, tiempo=60)
        for _ in range(pasos):
            w2 = w[:]
            i, j = rng.sample(range(len(w2)), 2)
            w2[i], w2[j] = w2[j], w2[i]
            if not valida(m, big, w2):
                continue
            e2, n2, T2 = correr(m, big, w2, limite=50000, tiempo=60)
            if e2 != "si":
                c = Constructor(m, big, limite=100000)
                ok = c.construir(w2) is not None
                raros += 1
                print("REVISION", big, a, w2, "C++:", e2, "Python:", "si" if ok else ("?" if c.nodos > c.limite else "NO"), flush=True)
                if ok:
                    n2 = 50000
            if n2 >= nod:
                w, nod = w2, n2
        peor = max(peor, nod)
    print("m", m, "tope", tope, "arranques", arranques, "pasos", pasos, "peor cantidad de nodos", peor,
          "casos revisados", raros, "seg", round(time.time() - t0, 1), flush=True)
