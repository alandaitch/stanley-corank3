"""Experimento 8: caminos de inflado con firmas monotonas hacia pesos duros."""
import random
import sys
import time
import geom_local  # noqa: F401
import geom
from camino import Camino, certificado_unitario, num_union, num_objetivo
from pelar import clausura
from tropical import hilb

def correr(m, big, meta, semillas=3, limite=3000, T0=None):
    T0 = T0 or certificado_unitario(m, big)
    for s in range(semillas):
        c = Camino(m, big, limite=limite, rng=random.Random(s))
        c.monotonas = True
        t0 = time.time()
        r = c.buscar([1] * m, T0, meta)
        if r is not None:
            g = geom.Geo(m, big, list(meta))
            G = clausura(r[-1])
            assert hilb(G) == geom.hvec_recursivo(g), "verificacion final"
            return True, c.nodos, round(time.time() - t0, 1), r[-1]
    return False, c.nodos, round(time.time() - t0, 1), None

if __name__ == "__main__":
    fano = [(0, 1, 6), (0, 2, 5), (0, 3, 4), (1, 2, 4), (1, 3, 5), (2, 3, 6), (4, 5, 6)]
    metas = [(2,) * 7, (3,) * 7, (5, 5, 4, 4, 3, 3, 2), (16, 14, 11, 9, 10, 6, 5), (5, 10, 20, 1, 2, 3, 4), (11, 22, 44, 1, 2, 3, 4), (1, 2, 3, 4, 11, 22, 44)]
    for meta in metas:
        ok, nod, seg, T = correr(7, fano, meta)
        print("Fano", meta, "camino" if ok else "SIN CAMINO", "nodos", nod, "seg", seg, T, flush=True)
