"""Genera todos los espacios lineales de rango 3 con n <= 10 puntos, salvo isomorfismo.

Método propio: todo espacio de n+1 puntos borra un punto y queda un espacio de n puntos
(de rango 2 o 3). Recíprocamente, agregar p equivale a elegir rectas disjuntas que p prolonga.
Isomorfismo: forma canónica por refinamiento de colores y búsqueda exhaustiva con poda.
Uso: python3 geometrias.py  (escribe geometrias_N.txt con las rectas largas)
"""
import sys
from itertools import combinations
from pathlib import Path

AQUI = Path(__file__).parent


def canonica(n, largas):
    """Forma canónica: mínimo lexicográfico de las rectas largas renombradas.

    Recorre las permutaciones respetando una partición invariante por grados (refinada).
    """
    largas = [tuple(sorted(l)) for l in largas]
    # invariantes por punto: multiconjunto de tamaños de rectas por el punto
    def refinar(color):
        while True:
            firmas = []
            for p in range(n):
                f = sorted((len(l), tuple(sorted(color[q] for q in l if q != p))) for l in largas if p in l)
                firmas.append((color[p], tuple(f)))
            orden = sorted(set(firmas))
            nuevo = [orden.index(firmas[p]) for p in range(n)]
            if len(set(nuevo)) == len(set(color)):
                return nuevo
            color = nuevo
    color = refinar([0] * n)
    mejor = [None]

    def clave(perm):
        return tuple(sorted(tuple(sorted(perm[q] for q in l)) for l in largas))

    # individualización-refinamiento simple
    def buscar(color):
        clases = {}
        for p, c in enumerate(color):
            clases.setdefault(c, []).append(p)
        if len(clases) == n:
            perm = [0] * n
            for p, c in enumerate(color):
                perm[p] = c
            k = clave(perm)
            if mejor[0] is None or k < mejor[0]:
                mejor[0] = k
            return
        # primera clase no trivial de menor color
        c0 = min(c for c, ps in clases.items() if len(ps) > 1)
        for p in clases[c0]:
            nuevo = [2 * c + (0 if q == p else 1) for q, c in enumerate(color)]
            # p queda con color 2*c0, el resto de su clase 2*c0+1
            buscar(refinar(nuevo))
    buscar(color)
    return mejor[0]


def extensiones(n, largas):
    """Todas las formas de agregar el punto n."""
    rectas = []
    cub = set()
    for l in largas:
        rectas.append(frozenset(l))
        cub |= set(combinations(sorted(l), 2))
    for p in combinations(range(n), 2):
        if p not in cub:
            rectas.append(frozenset(p))
    # elegir conjuntos de rectas disjuntas dos a dos
    rectas.sort(key=lambda l: sorted(l))

    def rec(i, elegidas, ocupados):
        if i == len(rectas):
            yield list(elegidas)
            return
        yield from rec(i + 1, elegidas, ocupados)
        l = rectas[i]
        if not (l & ocupados):
            elegidas.append(l)
            yield from rec(i + 1, elegidas, ocupados | l)
            elegidas.pop()
    for el in rec(0, [], frozenset()):
        nuevas = [tuple(sorted(l)) for l in largas if frozenset(l) not in el]
        nuevas += [tuple(sorted(l | {n})) for l in el]
        yield nuevas


def generar(nmax):
    # n = 2: una recta de dos puntos (rango 2); las rectas largas vacías
    nivel = {(): 2}
    capas = {}
    actual = {canonica(2, []): []}
    for n in range(2, nmax):
        siguiente = {}
        for k, largas in actual.items():
            for nuevas in extensiones(n, [list(l) for l in largas]):
                c = canonica(n + 1, nuevas)
                if c not in siguiente:
                    siguiente[c] = c
        actual = siguiente
        r3 = [k for k in actual if not any(len(l) == n + 1 for l in k)]
        capas[n + 1] = r3
        print(n + 1, "espacios de rango 3:", len(r3), "total con rango 2:", len(actual), flush=True)
    return capas


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    capas = generar(nmax)
    for n, ks in capas.items():
        with open(AQUI / f"geometrias_{n}.txt", "w") as f:
            for k in sorted(ks):
                f.write(" ".join("".join(map(str, l)) if n <= 10 else ",".join(map(str, l)) for l in k) + "\n")
