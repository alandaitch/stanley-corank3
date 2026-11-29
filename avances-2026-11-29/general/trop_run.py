"""Lanzador del buscador en C++ de pilas tropicales, con verificacion en Python."""
import os
import subprocess
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb

AQUI = os.path.dirname(os.path.abspath(__file__))


def correr(m, big, palabra, limite=200000, semilla=1, modo=0, tiempo=600):
    s = "%d %d\n" % (m, len(big))
    for L in big:
        s += "%d %s\n" % (len(L), " ".join(map(str, L)))
    s += "%d\n%s\n" % (len(palabra), " ".join(map(str, palabra)))
    try:
        r = subprocess.run([os.path.join(AQUI, "tropical_cpp"), str(limite), str(semilla), str(modo)],
                           input=s, capture_output=True, text=True, timeout=tiempo)
    except subprocess.TimeoutExpired:
        return "?", -1, None
    lin = r.stdout.strip().split("\n")
    est, nod = lin[0].split()
    T = [tuple(int(x) for x in l.split()) for l in lin[1:]] if est == "si" else None
    return est, int(nod), T


def verificar(m, big, palabra, T):
    a = [0] * m
    for p in palabra:
        a[p] += 1
    g = geom.Geo(m, big, a)
    return hilb(clausura(T)) == geom.hvec_recursivo(g)


if __name__ == "__main__":
    import itertools
    import random
    import time
    from construir import Constructor, h_de
    # control cruzado con el constructor en Python: 4 puntos, pesos <= 2, todas las palabras
    cat = geom.catalogo(4)
    tot = dif = 0
    t0 = time.time()
    for big in cat:
        for a in itertools.product(range(1, 3), repeat=4):
            elems = [p for p in range(4) for _ in range(a[p])]
            for w in sorted(set(itertools.permutations(elems)))[::7]:
                pes = [0] * 4
                for p in w[:3]:
                    pes[p] += 1
                if len(set(w[:3])) < 3 or h_de(4, big, pes) is None:
                    continue
                tot += 1
                for modo in (0, 1):
                    est, nod, T = correr(4, big, list(w), modo=modo)
                    c = Constructor(4, big, limite=5000, solo_eje=(modo == 1))
                    Tp = c.construir(list(w))
                    if (est == "si") != (Tp is not None):
                        dif += 1
                        print("DIFERENCIA", big, a, w, modo, est, Tp)
                    if est == "si":
                        assert verificar(4, big, list(w), T)
    print("control cruzado: palabras", tot, "diferencias", dif, "seg", round(time.time() - t0, 1))
