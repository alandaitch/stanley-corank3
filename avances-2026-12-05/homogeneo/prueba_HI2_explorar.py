# Exploracion: en patrones de grado fusionado <= G, prueba reglas fijas de orden de los fusionados en la forma reducida.
# Uso: python3 prueba_HI2_explorar.py K G CANT NSIGMA SEMILLA
import sys, random, time
from prueba_HI2_lib import *

def corre_orden(k, Ss, orden):
    h = [0] * (k + 2)
    for i in orden:
        hh = minima(h, Ss[i], k)
        if hh is None: return False
        for s in Ss[i]: hh[s] += 1
        h = hh
    return True

REGLAS = {
    "max_desc": lambda S: (-max(S), -min(S)),
    "max_asc": lambda S: (max(S), min(S)),
    "min_desc": lambda S: (-min(S), -max(S)),
    "min_asc": lambda S: (min(S), max(S)),
    "lexrev_desc": lambda S: tuple(-x for x in sorted(S, reverse=True)),
    "lex_desc": lambda S: tuple(-x for x in sorted(S)),
}

if __name__ == "__main__":
    k, G, cant, ns, sem = map(int, sys.argv[1:6]); rng = random.Random(sem); t0 = time.time()
    tot = sinsol = 0; fallas = {r: 0 for r in REGLAS}; ej = 0
    for _ in range(cant):
        bl = patron_grado(k, G, rng)
        for _ in range(ns):
            sigma = rng.sample(range(k), k); Ss = fusionados(k, bl, sigma); tot += 1
            r = reducido(k, Ss)
            if r is None:
                sinsol += 1
                if ej < 5: ej += 1; print("SIN SOLUCION k=%d S=%s" % (k, sorted(map(sorted, Ss))), flush=True)
                continue
            for nombre, f in REGLAS.items():
                orden = sorted(range(len(Ss)), key=lambda i: f(Ss[i]))
                if not corre_orden(k, Ss, orden): fallas[nombre] += 1
    print("k=%d G=%d casos %d sin solucion %d fallas de reglas (entre los resolubles) %s (%.0f s)" % (k, G, tot, sinsol, fallas, time.time() - t0))
