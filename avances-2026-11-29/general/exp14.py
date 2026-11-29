"""Experimento 14: orden prescrito, pesos uno, todos los ordenes de una geometria."""
import itertools
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb
from construir import Constructor, h_de

def todos(m, big, nombre, muestra=None, semilla=0, limite=5000, eje=True):
    rng = random.Random(semilla)
    g = geom.Geo(m, big, [1] * m)
    hfin = geom.hvec_recursivo(g)
    tot = fall = dud = fall_eje = 0
    t0 = time.time()
    perms = itertools.permutations(range(m))
    if muestra:
        perms = [rng.sample(range(m), m) for _ in range(muestra)]
    for w in perms:
        pes = [0] * m
        for p in w[:3]:
            pes[p] = 1
        if h_de(m, big, pes) is None:
            continue
        tot += 1
        c = Constructor(m, big, limite=limite, rng=random.Random(1))
        T = c.construir(list(w))
        if T is None:
            if c.nodos > c.limite:
                dud += 1
            else:
                fall += 1
                print("FALLA", nombre, w, flush=True)
        else:
            assert hilb(clausura(T)) == hfin
        if eje:
            c2 = Constructor(m, big, limite=limite, solo_eje=True)
            if c2.construir(list(w)) is None and c2.nodos <= c2.limite:
                fall_eje += 1
    print(nombre, "ordenes", tot, "sin pila tropical", fall, "indecisos", dud,
          "sin pila de ejes", fall_eje if eje else "-", "seg", round(time.time() - t0, 1), flush=True)

if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "fano":
        fano = [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5), (2, 3, 6), (4, 5, 6)]
        todos(7, fano, "Fano")
    elif modo == "cat":
        m = int(sys.argv[2])
        muestra = int(sys.argv[3]) if len(sys.argv) > 3 else None
        for gi, big in enumerate(geom.catalogo(m)):
            todos(m, big, "m%d_g%d" % (m, gi), muestra=muestra)
