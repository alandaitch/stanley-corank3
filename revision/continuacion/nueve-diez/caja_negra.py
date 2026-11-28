"""Control de caja negra: busca pilas propias y verifica el ideal por definición.

Modos:
  chicos   todas las geometrías n=3..7 con todos los pesos en {1,2,3}
  azar9    n=8 y n=9, pesos al azar hasta 12 y pesos muy desiguales
  azar10   n=10: recta de cinco o más (afirmación 2) y pesos al azar
Uso: python3 caja_negra.py modo [cantidad] [semilla]
"""
import random
import sys
import time
from collections import Counter
from itertools import product
from pathlib import Path

from nucleo import completar
from busqueda import resolver

AQUI = Path(__file__).parent


def leer(n):
    return [[tuple(int(c) for c in t) for t in s.split()] for s in open(AQUI / f"geometrias_{n}.txt")]


def reportar(nombre, c, malos, t0):
    print(nombre, dict(c), "tiempo", round(time.time() - t0, 1), flush=True)
    for m in malos[:40]:
        print("   ", m, flush=True)


def chicos():
    for n in range(3, 8):
        t0 = time.time()
        c = Counter()
        malos = []
        for g in leer(n):
            rs = completar(n, g)
            for w in product((1, 2, 3), repeat=n):
                r = resolver(n, rs, list(w), tiempo=10)
                c[r] += 1
                if r != "ok":
                    malos.append((g, w, r))
        reportar(f"n={n} pesos en {{1,2,3}}", c, malos, t0)


def pesos(rng, n, modo):
    if modo == 0:
        return [rng.randint(1, 12) for _ in range(n)]
    if modo == 1:
        return [rng.choice([1, 1, 1, 2, 3, 60]) for _ in range(n)]
    if modo == 2:
        return [rng.choice([1, 40, 41, 80]) for _ in range(n)]
    return [rng.choice([1, 2, 3, 5, 8, 13, 21]) for _ in range(n)]


def azar(ns, cantidad, semilla, filtro=None, etiqueta=""):
    rng = random.Random(semilla)
    for n in ns:
        geos = leer(n)
        if filtro:
            geos = [g for g in geos if filtro(n, g)]
        t0 = time.time()
        c = Counter()
        malos = []
        for it in range(cantidad):
            g = rng.choice(geos)
            w = pesos(rng, n, it % 4)
            r = resolver(n, completar(n, g), w, tiempo=20)
            c[r] += 1
            if r != "ok":
                malos.append((g, w, r))
        reportar(f"n={n} {etiqueta} geometrías {len(geos)} muestras {cantidad}", c, malos, t0)


if __name__ == "__main__":
    modo = sys.argv[1]
    cant = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    sem = int(sys.argv[3]) if len(sys.argv) > 3 else 7
    if modo == "chicos":
        chicos()
    elif modo == "azar9":
        azar([8, 9], cant, sem)
    elif modo == "azar10":
        azar([10], cant, sem, lambda n, g: max((len(l) for l in g), default=2) >= 5, "recta>=5")
        azar([10], cant, sem + 1, None, "todas")
