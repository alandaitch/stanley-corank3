"""Experimento 12: orden prescrito en instancias duras y en forma exhaustiva."""
import itertools
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb
from construir import Constructor, h_de

def probar(m, big, a, w, limite=20000, semilla=1, eje=True):
    c = Constructor(m, big, limite=limite, rng=random.Random(semilla))
    t0 = time.time()
    T = c.construir(w)
    est = "si" if T is not None else ("?" if c.nodos > c.limite else "NO")
    if T is not None:
        assert hilb(clausura(T)) == geom.hvec_recursivo(geom.Geo(m, big, a))
    est2 = "-"
    if eje:
        c2 = Constructor(m, big, limite=limite, solo_eje=True)
        T2 = c2.construir(w)
        est2 = "si" if T2 is not None else ("?" if c2.nodos > c2.limite else "NO")
    return est, est2, c.nodos, round(time.time() - t0, 1)

def palabra_por_clases(orden_puntos, a):
    """Insercion por clases: base con un elemento de cada uno de los tres primeros puntos."""
    w = list(orden_puntos[:3])
    for p in orden_puntos[:3]:
        w += [p] * (a[p] - 1)
    for p in orden_puntos[3:]:
        w += [p] * a[p]
    return w

if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "palomar":
        # puntos: z=0, x1=1, x2=2, a1=3, a2=4. Rectas {z, x_i, a_i}.
        big = [(0, 1, 3), (0, 2, 4)]
        a = [2, 1, 1, 4, 8]
        # borrado x1, x2, z (falla para PVE y para tres ejes). Insercion inversa: a1, a2, z, x2, x1.
        for orden in ([3, 4, 0, 2, 1], [3, 4, 0, 1, 2], [3, 4, 1, 2, 0], [1, 2, 3, 4, 0], [0, 1, 4, 2, 3]):
            w = palabra_por_clases(orden, a)
            print("PALOMAR m=2, insercion por clases", orden, probar(5, big, a, w), flush=True)
        # m = 3: z, x1..x3, a1..a3; pesos z=3, x=1, a=6,12,24
        big = [(0, 1, 4), (0, 2, 5), (0, 3, 6)]
        a = [3, 1, 1, 1, 6, 12, 24]
        for orden in ([4, 5, 0, 6, 3, 2, 1], [4, 5, 6, 0, 3, 2, 1]):
            w = palabra_por_clases(orden, a)
            if h_de(7, big, [1 if i in orden[:3] else 0 for i in range(7)]) is None:
                print("orden", orden, "no empieza con base")
                continue
            print("PALOMAR m=3, insercion por clases", orden, probar(7, big, a, w, limite=4000), flush=True)
    elif modo == "exh4":
        tope = int(sys.argv[2])
        cat = geom.catalogo(4)
        tot = fall = dud = fall_eje = 0
        for big in cat:
            for a in itertools.product(range(1, tope + 1), repeat=4):
                elems = [p for p in range(4) for _ in range(a[p])]
                for w in set(itertools.permutations(elems)):
                    pes = [0] * 4
                    for p in w[:3]:
                        pes[p] += 1
                    if len(set(w[:3])) < 3 or h_de(4, big, pes) is None:
                        continue
                    tot += 1
                    e1, e2, _, _ = probar(4, big, a, list(w), limite=5000)
                    if e1 == "NO":
                        fall += 1
                        print("FALLA", big, a, w, flush=True)
                    elif e1 == "?":
                        dud += 1
                    if e2 == "NO":
                        fall_eje += 1
        print("m 4 tope", tope, "palabras", tot, "sin pila tropical", fall, "indecisas", dud,
              "sin pila de ejes", fall_eje, flush=True)
    elif modo == "fano":
        fano = [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5), (2, 3, 6), (4, 5, 6)]
        for a in ([2, 2, 2, 2, 2, 2, 2], [3, 1, 2, 1, 3, 2, 1], [5, 10, 20, 1, 2, 3, 4]):
            pts = sorted(range(7), key=lambda i: a[i])
            for nombre, orden in (("livianos primero", pts), ("pesados primero", pts[::-1]), ("natural", list(range(7)))):
                o = list(orden)
                # la base debe ser no colineal: se corrige el tercer punto si hace falta
                k = 2
                while h_de(7, fano, [1 if i in o[:2] + [o[k]] else 0 for i in range(7)]) is None:
                    k += 1
                o[2], o[k] = o[k], o[2]
                w = palabra_por_clases(o, a)
                print("Fano", a, nombre, o, probar(7, fano, a, w, limite=3000, eje=False), flush=True)
