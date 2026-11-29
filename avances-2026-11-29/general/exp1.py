"""Experimento 1: existencia de palabra de actividad en catalogos chicos."""
import itertools
import sys
import time
import geom_local  # noqa: F401
from actividad import buscar, verificar
import geom

def correr(m, tope, limite=2 * 10 ** 5, muestra=None):
    cat = geom.catalogo(m)
    tot = fallas = dudas = 0
    t0 = time.time()
    peor = 0
    for gi, big in enumerate(cat):
        for a in itertools.product(range(1, tope + 1), repeat=m):
            if muestra and (hash((gi, a)) % muestra):
                continue
            g = geom.Geo(m, big, a)
            tot += 1
            w, nod = buscar(g, limite=limite)
            peor = max(peor, nod)
            if w is None:
                if nod > limite:
                    dudas += 1
                    print("DUDA", m, gi, big, a, flush=True)
                else:
                    fallas += 1
                    print("FALLA", m, gi, big, a, flush=True)
            else:
                ok, msg = verificar(g, w)
                if not ok:
                    print("ERROR", m, big, a, w, msg, flush=True)
    print("m", m, "tope", tope, "instancias", tot, "fallas", fallas, "dudas", dudas,
          "peor", peor, "seg", round(time.time() - t0, 1), flush=True)

if __name__ == "__main__":
    m, tope = int(sys.argv[1]), int(sys.argv[2])
    muestra = int(sys.argv[3]) if len(sys.argv) > 3 else None
    correr(m, tope, muestra=muestra)
