"""Experimento 2: reglas de borrado, pila real contra PNP, catalogo exhaustivo."""
import itertools
import sys
import time
import geom_local  # noqa: F401
import geom
from nps import Buscador, verificar

def correr(m, tope, reglas, limite=2 * 10 ** 5):
    cat = geom.catalogo(m)
    t0 = time.time()
    cuenta = {(r, sr): [0, 0] for r in reglas for sr in (True, False)}
    tot = 0
    for gi, big in enumerate(cat):
        for a in itertools.product(range(1, tope + 1), repeat=m):
            g = geom.Geo(m, big, a)
            tot += 1
            for r in reglas:
                res = {}
                for sr in (True, False):
                    b = Buscador(g, regla=r, solo_real=sr, limite=limite)
                    s = b.buscar()
                    if s is None:
                        if b.nodos > limite:
                            cuenta[(r, sr)][1] += 1
                        else:
                            cuenta[(r, sr)][0] += 1
                    res[sr] = s
                if res[True] is None and res[False] is not None:
                    ok, msg = verificar(g, res[False])
                    print("RESCATE", r, m, gi, big, a, res[False], ok, flush=True)
                if res[False] is None and r == "libre":
                    print("SIN PNP", m, gi, big, a, flush=True)
    for k, v in cuenta.items():
        print("m", m, "tope", tope, "regla", k[0], "real" if k[1] else "pnp", "fallas", v[0], "dudas", v[1])
    print("instancias", tot, "seg", round(time.time() - t0, 1), flush=True)

if __name__ == "__main__":
    m, tope = int(sys.argv[1]), int(sys.argv[2])
    correr(m, tope, sys.argv[3].split(","))
