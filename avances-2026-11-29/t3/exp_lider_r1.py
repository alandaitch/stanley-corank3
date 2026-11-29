"""Regla fija: sigma = (p, resto por peso decreciente). Pila de lider con R1.

Mide para cada instancia cuantos primeros centros p dan pila anidada.
Con empates de peso prueba un solo desempate (por numero) y el inverso.
Uso: python3 exp_lider_r1.py familia pruebas semilla [modos]
"""
import json
import os
import random
import sys
import time

from base import AQUI, MODOS, pesos
from exp_todo_orden import geos_de
from lider import Lider


def buena(L, sigma):
    """La pila de lider de sigma esta anidada."""
    m, g = L.m, L.g
    sup = None
    tau = None
    k_fin = None
    # pisos desde la cola
    pisos = []
    for s in range(m - 1):
        cola = list(sigma[s + 1:])
        Q = sum(1 << x for x in cola)
        if g.collinear(Q | 1 << sigma[s]):
            break
        pisos.append((sigma[s], L.piso(sigma[s], cola)))
    for (c1, inf), (c2, sup) in zip(pisos, pisos[1:]):
        if not L.anidado(sup, inf, L.a[c2]):
            return False
    return True


def main():
    familia, pruebas, semilla = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    modos = sys.argv[4].split(",") if len(sys.argv) > 4 else MODOS
    rng = random.Random(semilla)
    gen = geos_de(familia, rng)
    t0 = time.time()
    inst = sin = 0
    hist = {}
    malos = []
    for i in range(pruebas):
        m, R = gen()
        modo = rng.choice(modos)
        a = pesos(m, rng, modo)
        L = Lider(m, R, a)
        inst += 1
        n_ok = 0
        for p in range(m):
            resto = [x for x in range(m) if x != p]
            ok = False
            for clave in (lambda x: (-a[x], x), lambda x: (-a[x], -x)):
                sigma = [p] + sorted(resto, key=clave)
                if buena(L, sigma):
                    ok = True
                    break
            n_ok += ok
        hist[n_ok] = hist.get(n_ok, 0) + 1
        if n_ok == 0:
            sin += 1
            if len(malos) < 10:
                malos.append({"m": m, "rectas": R, "a": a, "modo": modo})
    out = {"familia": familia, "pruebas": pruebas, "semilla": semilla, "instancias": inst, "sin_primer_centro": sin,
           "histograma_primeros_buenos": hist, "malos": malos, "seg": round(time.time() - t0, 1)}
    json.dump(out, open(os.path.join(AQUI, "registros", "lider_r1_%s_%d.json" % (familia, semilla)), "w"), indent=1)
    print({k: v for k, v in out.items() if k != "malos"})
    for x in malos[:5]:
        print("malo", x)


if __name__ == "__main__":
    main()
