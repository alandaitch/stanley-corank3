"""Experimento 10: forma fuerte. Todo certificado admite inflado monotono en todo punto?

Modo "todos m tope": todas las geometrias de m puntos, pesos hasta tope,
  todos los certificados (enumeracion completa), todos los puntos.
Modo "dprima m": certificado D' de pesos uno, todos los puntos.
"""
import itertools
import sys
import time
import geom_local  # noqa: F401
import geom
from pelar import todos_T
from camino import Camino

def inflable(cam, a, T, p):
    return len(cam.pasos(list(a), tuple(T), p)) > 0

if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "todos":
        m, tope = int(sys.argv[2]), int(sys.argv[3])
        cat = geom.catalogo(m)
        tot = fall = 0
        ej = []
        t0 = time.time()
        for gi, big in enumerate(cat):
            cam = Camino(m, big)
            cam.monotonas = True
            for a in itertools.product(range(1, tope + 1), repeat=m):
                g = geom.Geo(m, big, a)
                h = geom.hvec_recursivo(g)
                for T in todos_T(h):
                    for p in range(m):
                        tot += 1
                        if not inflable(cam, a, sorted(T), p):
                            fall += 1
                            if len(ej) < 5:
                                ej.append((gi, a, p, T))
        print("m", m, "tope", tope, "ternas (certificado, punto)", tot, "no inflables", fall, ej[:3],
              "seg", round(time.time() - t0, 1), flush=True)
    elif modo == "dprima":
        from exp7 import ideal_dprima
        m = int(sys.argv[2])
        cat = geom.catalogo(m)
        tot = fall = 0
        ej = []
        for gi, big in enumerate(cat):
            cam = Camino(m, big)
            cam.monotonas = True
            G = ideal_dprima(m, big)
            T = sorted(x for x in G if sum(x) == m - 3)
            for p in range(m):
                tot += 1
                if not inflable(cam, [1] * m, T, p):
                    fall += 1
                    ej.append((gi, p))
        print("D' m", m, "pares", tot, "no inflables con firma monotona", fall, ej[:10], flush=True)
