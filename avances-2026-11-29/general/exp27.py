"""Experimento 27: PALOMAR con m = 4 (masa 128), variante tipada, dos semillas en paralelo."""
import sys
import time
import geom_local  # noqa: F401
import geom
from exp23 import correr_t
from trop_run import verificar
from exp15 import por_clases, arreglar_base

if __name__ == "__main__":
    semilla = int(sys.argv[1])
    mm = 4
    big = [(0, i, mm + i) for i in range(1, mm + 1)]
    m = 2 * mm + 1
    a = [mm] + [1] * mm + [2 * mm * 2 ** (i - 1) for i in range(1, mm + 1)]
    anc = list(range(mm + 1, 2 * mm + 1))
    xs = list(range(1, mm + 1))
    o = arreglar_base(m, big, anc[:2] + [0] + anc[2:] + xs[::-1])
    w = por_clases(o, a)
    t0 = time.time()
    est, nod, T = correr_t(m, big, w, limite=5000000, semilla=semilla, modo=2, tiempo=1100)
    if est == "si":
        assert verificar(m, big, w, T), "verificacion"
    print("PALOMAR m=4 masa", sum(a), "insercion por clases", o, "| tipada, semilla", semilla, ":", est,
          "nodos", nod, "seg", round(time.time() - t0, 1), flush=True)
