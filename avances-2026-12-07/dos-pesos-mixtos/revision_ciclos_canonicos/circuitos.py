"""Circuitos de ciclos, con y sin conexidad de los filtros."""
from itertools import combinations
from collections import Counter
from filtros import grafos, rango, directo


def candidatos(g, h):
    simples = []
    for k in range(2, h + 2):
        for s in combinations(range(len(g)), k):
            grados = Counter(p for i in s for p in g[i][:2])
            if len(grados) == k and all(d == 2 for d in grados.values()):
                # Con hasta cuatro nodos solo hay que excluir dos ciclos dobles.
                if k == 4 and len({g[i][:2] for i in s}) == 2:
                    continue
                simples.append(sum(1 << i for i in s))
    r = len(g) - h
    for a in combinations(sorted(simples), r):
        c = 0
        for x in a:
            c ^= x
        if c in simples and c > a[-1] and rango(a) == r:
            yield (*a, c)


def verificar(n, h):
    sitios = [(i, j, n-i-j) for i in range(1, n) for j in range(1, n-i)]
    cuenta = aciertos = 0
    for s in combinations(sitios, h):
        esperado = directo(s, n)
        for g in set(grafos(s)):
            longitudes = [n-sum(b) for _, _, b in g]
            for c in candidatos(g, h):
                cuenta += 1
                masas = []
                for x in c:
                    etiquetas = [b for j, (_, _, b) in enumerate(g) if (x >> j) & 1]
                    masas.append(n-sum(map(min, zip(*etiquetas))))
                assert sum(masas) >= n + sum(longitudes)
                if sum(masas) > n + sum(longitudes):
                    continue
                if sum(v*v for v in masas) != n*n + sum(d*d for d in longitudes):
                    raise AssertionError("Segundo momento")
                pol = Counter({0: h, n: -1})
                pol.update(masas)
                pol.subtract(longitudes)
                assert pol == esperado
                aciertos += 1
    print(n, h, cuenta, aciertos)


if __name__ == '__main__':
    for n in range(4, 9):
        verificar(n, 2)
    for n in range(4, 6):
        verificar(n, 3)
