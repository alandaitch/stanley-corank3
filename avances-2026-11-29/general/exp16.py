"""Experimento 16: orden prescrito, catalogo, con el buscador en C++.

Modo "unos m [muestra]": pesos uno, todos los ordenes de puntos (o una muestra por geometria).
Modo "pesos m tope reps": pesos al azar y palabras al azar de elementos.
Un "no" del buscador se revisa con el constructor exhaustivo en Python.
"""
import itertools
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar
from construir import Constructor, h_de

def revisar(m, big, w):
    c = Constructor(m, big, limite=50000)
    return c.construir(list(w)) is not None, c.nodos > c.limite

if __name__ == "__main__":
    modo = sys.argv[1]
    rng = random.Random(4)
    if modo == "unos":
        m = int(sys.argv[2])
        muestra = int(sys.argv[3]) if len(sys.argv) > 3 else None
        tot = si = no = dud = no_eje = 0
        t0 = time.time()
        for gi, big in enumerate(geom.catalogo(m)):
            if muestra:
                perms = [tuple(rng.sample(range(m), m)) for _ in range(muestra)]
            else:
                perms = itertools.permutations(range(m))
            for w in perms:
                pes = [0] * m
                for p in w[:3]:
                    pes[p] = 1
                if h_de(m, big, pes) is None:
                    continue
                tot += 1
                est, nod, T = correr(m, big, list(w), limite=100000, tiempo=60)
                if est == "si":
                    assert verificar(m, big, list(w), T)
                    si += 1
                else:
                    ok, duda = revisar(m, big, w)
                    if ok:
                        si += 1
                    elif duda:
                        dud += 1
                    else:
                        no += 1
                        print("FALLA", gi, big, w, flush=True)
                e2, _, _ = correr(m, big, list(w), limite=100000, modo=1, tiempo=60)
                if e2 == "no":
                    no_eje += 1
        print("m", m, "pesos uno, ordenes", tot, "con pila tropical", si, "sin", no, "indecisos", dud,
              "| sin pila de ejes", no_eje, "seg", round(time.time() - t0, 1), flush=True)
    elif modo == "pesos":
        m, tope, reps = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 9)
        cat = geom.catalogo(m)
        tot = si = no = dud = no_eje = 0
        t0 = time.time()
        for _ in range(reps):
            big = rng.choice(cat)
            a = [rng.randint(1, tope) for _ in range(m)]
            elems = [p for p in range(m) for _ in range(a[p])]
            while True:
                rng.shuffle(elems)
                pes = [0] * m
                for p in elems[:3]:
                    pes[p] += 1
                if len(set(elems[:3])) == 3 and h_de(m, big, pes) is not None:
                    break
            w = elems[:]
            tot += 1
            est, nod, T = correr(m, big, w, limite=200000, tiempo=120)
            if est == "si":
                assert verificar(m, big, w, T)
                si += 1
            elif est == "no":
                ok, duda = revisar(m, big, w)
                if ok:
                    si += 1
                elif duda:
                    dud += 1
                else:
                    no += 1
                    print("FALLA", big, a, w, flush=True)
            else:
                dud += 1
                print("INDECISO", big, a, w, flush=True)
            e2, _, _ = correr(m, big, w, limite=50000, modo=1, tiempo=30)
            if e2 == "no":
                no_eje += 1
        print("m", m, "tope", tope, "palabras al azar", tot, "con pila tropical", si, "sin", no,
              "indecisas", dud, "| sin pila de ejes", no_eje, "seg", round(time.time() - t0, 1), flush=True)
