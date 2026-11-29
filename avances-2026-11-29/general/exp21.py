"""Experimento 21: PALOMAR con m = 4 (masa 128). Orden que la prueba a mano excluye para tres ejes."""
import sys
import time
import geom_local  # noqa: F401
import geom
from trop_run import correr, verificar
from exp15 import por_clases, arreglar_base

if __name__ == "__main__":
    mm = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    big = [(0, i, mm + i) for i in range(1, mm + 1)]
    m = 2 * mm + 1
    a = [mm] + [1] * mm + [2 * mm * 2 ** (i - 1) for i in range(1, mm + 1)]
    anc = list(range(mm + 1, 2 * mm + 1))
    xs = list(range(1, mm + 1))
    # borrado x_1, ..., x_mm primero. Insercion inversa: anclas y z, luego x_mm, ..., x_1.
    ordenes = [anc[:2] + [0] + anc[2:] + xs[::-1], [0] + anc[:1] + xs[:1] + anc[1:] + xs[1:]]
    for o in ordenes:
        o = arreglar_base(m, big, o)
        w = por_clases(o, a)
        for modo, nombre in ((0, "tropical"), (1, "ejes")):
            t0 = time.time()
            est, nod, T = correr(m, big, w, limite=2000000, modo=modo, tiempo=1500)
            if est == "si":
                assert verificar(m, big, w, T), "verificacion"
            print("PALOMAR m=%d masa %d insercion por clases %s | %s: %s nodos %d seg %.1f"
                  % (mm, sum(a), o, nombre, est, nod, time.time() - t0), flush=True)
