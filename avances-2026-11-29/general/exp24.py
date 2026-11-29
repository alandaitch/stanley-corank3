"""Experimento 24: pilas tipadas en Fano con pesos dispares y en PALOMAR, por clases."""
import sys
import time
import geom_local  # noqa: F401
import geom
from exp23 import correr_t
from trop_run import verificar
from exp15 import por_clases, arreglar_base, palabra_azar
import random

def probar(nombre, m, big, w, semillas=8, tiempo=60, limite=200000):
    t0 = time.time()
    for s in range(1, semillas + 1):
        est, nod, T = correr_t(m, big, w, limite=limite, semilla=s, tiempo=tiempo)
        if est == "si":
            assert verificar(m, big, w, T)
            print(nombre, "tipada: si, semilla", s, "nodos", nod, "seg", round(time.time() - t0, 1), flush=True)
            return
    print(nombre, "tipada:", est, "seg", round(time.time() - t0, 1), flush=True)

if __name__ == "__main__":
    rng = random.Random(5)
    fano = [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5), (2, 3, 6), (4, 5, 6)]
    for a in ([5, 10, 20, 1, 2, 3, 4], [16, 14, 11, 9, 10, 6, 5], [3, 3, 3, 3, 3, 3, 3]):
        pts = sorted(range(7), key=lambda i: a[i])
        for nombre, o in (("livianos primero", pts), ("pesados primero", pts[::-1])):
            o = arreglar_base(7, fano, o)
            probar("Fano %s %s" % (a, nombre), 7, fano, por_clases(o, a))
        if sum(a) <= 45:
            probar("Fano %s palabra al azar" % a, 7, fano, palabra_azar(7, fano, a, rng))
    for mm in (2, 3):
        big = [(0, i, mm + i) for i in range(1, mm + 1)]
        m = 2 * mm + 1
        a = [mm] + [1] * mm + [2 * mm * 2 ** (i - 1) for i in range(1, mm + 1)]
        anc = list(range(mm + 1, 2 * mm + 1))
        xs = list(range(1, mm + 1))
        o = arreglar_base(m, big, anc[:2] + [0] + anc[2:] + xs[::-1])
        probar("PALOMAR m=%d orden %s" % (mm, o), m, big, por_clases(o, a))
        probar("PALOMAR m=%d palabra al azar" % mm, m, big, palabra_azar(m, big, a, rng))
