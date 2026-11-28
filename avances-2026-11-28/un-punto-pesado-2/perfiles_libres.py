"""I1 sobre perfiles numericos no necesariamente realizables.

Un perfil libre: rayos g_1..g_t y exteriores de tamanos 3..t, con la
identidad de pares sum C(l,2) <= sum_{i<j} g_i g_j (el resto son pares sueltos).
Mide si I1 depende de la geometria o solo de los numeros.
Uso: python3 perfiles_libres.py N semilla
"""
import json
import random
import sys
from math import comb

from i1 import i1


def perfil_azar(rng):
    t = rng.randint(3, 6)
    rayos = sorted((rng.randint(1, 5) for _ in range(t)), reverse=True)
    pares = sum(rayos[i] * rayos[j] for i in range(t) for j in range(i + 1, t))
    ext = []
    resto = pares
    # cada exterior toma a lo sumo un punto por rayo: tamano <= #rayos
    for _ in range(rng.randint(0, 12)):
        l = rng.randint(3, t)
        if comb(l, 2) <= resto:
            ext.append(l)
            resto -= comb(l, 2)
    return tuple(rayos), tuple(sorted(ext, reverse=True))


def main():
    N = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    fallas, vistos = [], set()
    for _ in range(N):
        pf = perfil_azar(rng)
        if pf in vistos or sum(pf[0]) > 14:
            continue
        vistos.add(pf)
        try:
            r = i1(*pf, limite=400000)
        except TimeoutError:
            continue
        if r is None:
            fallas.append(pf)
    fallas.sort(key=lambda f: (sum(f[0]), f))
    print("perfiles", len(vistos), "sin I1", len(fallas))
    for f in fallas[:15]:
        print(f)
    json.dump({"perfiles": len(vistos), "fallas": fallas}, open("registros/perfiles_libres.json", "w"))


if __name__ == "__main__":
    main()
