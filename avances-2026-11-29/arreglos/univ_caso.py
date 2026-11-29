"""Corre universal.py (carpeta general, solo lectura) sobre geometrias elegidas, con limite de tiempo.
Uso: python3 univ_caso.py m segundos gi [gi ...]
"""
import os
import random
import signal
import sys
import time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "general")))
import geom_local  # noqa: F401,E402
import geom  # noqa: E402
from pelar import todos_T  # noqa: E402
import universal as U  # noqa: E402

m = int(sys.argv[1])
seg = int(sys.argv[2])
rng = random.Random(7)
cat = geom.catalogo(m)


def fin(*_):
    print("CORTE por tiempo", flush=True)
    os._exit(0)


signal.signal(signal.SIGALRM, fin)
for gi in map(int, sys.argv[3:]):
    signal.alarm(seg)
    big = cat[gi]
    t0 = time.time()
    h = U.hvec(m, big, [1] * m)
    sols = todos_T(h)
    print(m, gi, big, "h", h, "certificados unitarios", len(sols), flush=True)
    hallado = None
    probados = 0
    for T in sols:
        probados += 1
        cols, nod = U.buscar_universal(m, big, list(T))
        if cols is not None and U.prueba_fuerte(m, big, list(T), cols, rng) is None:
            hallado = (T, cols)
            break
    print(m, gi, "probados", probados, "de", len(sols), "universal:", "SI" if hallado else "NO (busqueda completa con firmas tropicales)",
          "seg %.1f" % (time.time() - t0), flush=True)
    if hallado:
        T, cols = hallado
        print("   caras:", " ".join("".join("xyz"[cols[p][idx]] for p in range(m)) for idx in range(len(T))), flush=True)
