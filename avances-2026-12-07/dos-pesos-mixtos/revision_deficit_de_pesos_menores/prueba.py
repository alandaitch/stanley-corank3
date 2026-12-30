"""Control independiente de DEFICIT_DE_PESOS_MENORES. Ejecutar sin -O."""

from collections import Counter
from itertools import accumulate, product
from random import Random


def r(a, j, u):
    return max(0, j+1-u)


def deficit(a, h):
    return tuple((j+1)*h[0]-h[j] for j in range(a))


def verifica(a, alturas, marcas):
    for x, y in marcas:
        assert min(x, y) >= a-1 and y < alturas[x]
    v = {}
    for x in reversed(range(len(alturas))):
        for y in reversed(range(alturas[x])):
            v[x, y] = 0 if (x, y) in marcas else 1+min(v.get((x+1, y), 999),
                                                        v.get((x, y+1), 999))
    assert max(v.values()) <= 2*a-2
    return Counter(v.values())


def pieza(a, i, j):
    x, y = a+i-1, a+j-1
    marcas = set(product((a-1, x), (a-1, y)))
    d = deficit(a, verifica(a, [a+j]*(a+i), marcas))
    assert d == tuple(2*r(a, k, i)+2*r(a, k, j)-r(a, k, i+j) for k in range(a))
    return d


def composiciones(w):
    if w == 0:
        yield ()
    for i in range(1, w+1):
        for resto in composiciones(w-i):
            yield (i,) + resto


def restar(pesos, n, usados, positivos):
    if len(pesos) == 1:
        positivos[pesos[0]] += n
    else:
        l = len(pesos)//2
        x, y = pesos[:l], pesos[l:]
        usados[sum(x), sum(y)] += n
        restar(x, 2*n, usados, positivos)
        restar(y, 2*n, usados, positivos)


def recursivo():
    pares = casos = 0
    for a in range(2, 15):
        piezas = {(i, j):pieza(a, i, j) for i in range(1, a) for j in range(1, a-i)}
        pares += len(piezas)
        for w in range(1, a):
            for pesos in composiciones(w):
                usados, positivos = Counter(), Counter()
                restar(pesos, 1, usados, positivos)
                assert positivos.keys() == set(pesos)
                for j in range(a):
                    z = sum(piezas[p][j]*n for p, n in usados.items())
                    esperado = sum(r(a, j, u)*n for u, n in positivos.items())
                    assert z == esperado-r(a, j, w)
                casos += 1
    print("Piezas para restas", pares, "composiciones", casos)


def escalera(a, rayos, k):
    c = k*a
    longitudes = [(a,)*k] + [(u,) for u in rayos] + [(a,)*k]
    marcas = set()
    d = [0]*a
    inicio = 0
    alturas = []
    for i, xs in enumerate(longitudes[:-1]):
        y = 0
        for ys in reversed(longitudes[i+1:]):
            for u in ys:
                y += u
                x = inicio
                for t in xs:
                    x += t
                    marcas.add((x-1, y-1))
                    for j in range(a):
                        d[j] += r(a, j, u)+r(a, j, t)-r(a, j, u+t)
        alturas.extend([y]*sum(xs))
        inicio += sum(xs)
    assert alturas == [c+sum(rayos)]*c+[
        c+sum(rayos[i+1:]) for i, u in enumerate(rayos) for _ in range(u)]
    assert tuple(d) == deficit(a, verifica(a, alturas, marcas))


def parametros():
    n = 0
    for a in range(2, 9):
        for l in range(1, 4):
            for rayos in product(range(1, a), repeat=l):
                for k in (1, 3):
                    escalera(a, rayos, k)
                    n += 1
    print("Escaleras cortas", n)


def descomposicion():
    azar = Random(9073)
    for _ in range(2000):
        a = azar.randrange(2, 30)
        cortos = [azar.randrange(1, a) for _ in range(azar.randrange(1, 8))]
        c = azar.randrange(1, 10)*a
        g = [azar.randrange(a, 10*a) for _ in range(azar.randrange(12))]
        b = azar.randrange(2*c, 10*c)
        h = b+sum(g)
        anchos = [c]+cortos+g
        # Restar las filas de la parte inferior y los puntos de las franjas ordinarias.
        bruta = [c+sum(cortos)+h-val for val in accumulate(anchos)]
        assert bruta[0] == h+sum(cortos)
        recorte = [u-h+c for u in bruta[:1+len(cortos)]]
        esperada = [c+sum(cortos)]+[c+sum(cortos[i+1:]) for i in range(len(cortos))]
        assert recorte == esperada
        assert bruta[1+len(cortos):] == [b+sum(g[i+1:]) for i in range(len(g))]
    print("Recortes con inserciones ordinarias", 2000)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    recursivo()
    parametros()
    descomposicion()
