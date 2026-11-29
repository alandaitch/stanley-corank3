"""Experimento 23: pilas tropicales tipadas (modo 2 del buscador en C++).

En una pila tipada, cada cara guarda el sector que uso con cada punto.
Al repetir un punto, cada cara vuelve a subir por ese sector.
Las caras nacidas despues de la primera copia del punto eligen libremente.
"""
import itertools
import os
import random
import subprocess
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import verificar
from construir import h_de
from exp15 import palabra_azar

AQUI = os.path.dirname(os.path.abspath(__file__))

def correr_t(m, big, palabra, limite=20000, semilla=1, modo=2, tiempo=20):
    s = "%d %d\n" % (m, len(big))
    for L in big:
        s += "%d %s\n" % (len(L), " ".join(map(str, L)))
    s += "%d\n%s\n" % (len(palabra), " ".join(map(str, palabra)))
    try:
        r = subprocess.run([os.path.join(AQUI, "tropical_cpp_t"), str(limite), str(semilla), str(modo)],
                           input=s, capture_output=True, text=True, timeout=tiempo)
    except subprocess.TimeoutExpired:
        return "?", -1, None
    lin = r.stdout.strip().split("\n")
    est, nod = lin[0].split()
    T = [tuple(int(x) for x in l.split()) for l in lin[1:]] if est == "si" else None
    return est, int(nod), T

def con_reinicios(m, big, w, semillas=6, **kw):
    ultimo = "?"
    for s in range(1, semillas + 1):
        est, nod, T = correr_t(m, big, w, semilla=s, **kw)
        if est == "si":
            assert verificar(m, big, w, T)
            return "si"
        ultimo = est if est == "no" else ultimo
    return ultimo

if __name__ == "__main__":
    modo = sys.argv[1]
    cuenta = {"si": 0, "no": 0, "?": 0}
    t0 = time.time()
    if modo == "exh4":
        tope = int(sys.argv[2])
        for big in geom.catalogo(4):
            for a in itertools.product(range(1, tope + 1), repeat=4):
                elems = [p for p in range(4) for _ in range(a[p])]
                for w in sorted(set(itertools.permutations(elems))):
                    pes = [0] * 4
                    for p in w[:3]:
                        pes[p] += 1
                    if len(set(w[:3])) < 3 or h_de(4, big, pes) is None:
                        continue
                    est = con_reinicios(4, big, list(w))
                    cuenta[est] += 1
                    if est != "si":
                        print(est, big, a, w, flush=True)
    elif modo == "cat":
        m, tope, reps, sem = (int(x) for x in sys.argv[2:6])
        rng = random.Random(sem)
        cat = geom.catalogo(m)
        for _ in range(reps):
            big = rng.choice(cat)
            a = [rng.randint(1, tope) for _ in range(m)]
            w = palabra_azar(m, big, a, rng)
            est = con_reinicios(m, big, w)
            cuenta[est] += 1
            if est != "si":
                print(est, big, a, w, flush=True)
    print("tipadas", sys.argv[1:], cuenta, "seg", round(time.time() - t0, 1), flush=True)
