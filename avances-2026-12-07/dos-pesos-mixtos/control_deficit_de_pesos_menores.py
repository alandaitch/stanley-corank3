"""Control auxiliar de DPM1. Python 3.12 con aserciones activas."""
from itertools import product
from collections import Counter
from functools import cache


def comprobar(a, celdas, marcas, deficit):
    for x, y in marcas:
        assert all((x-i, y-j) in celdas for i in range(a) for j in range(a-i))
    edad = {}
    for x, y in sorted(celdas, reverse=True):
        edad[x, y] = 0 if (x, y) in marcas else 1 + min(
            edad.get((x+1, y), 2*a), edad.get((x, y+1), 2*a))
    hist = Counter(edad.values())
    assert hist[0] == len(marcas) and max(hist) <= 2*a-2
    for j in range(a):
        assert (j+1)*hist[0]-hist[j] == sum(
            v*max(j+1-k, 0) for k, v in deficit.items())


def escalera(a, cortos):
    tramos = [(a, a), *((u,) for u in cortos), (a, a)]
    celdas, marcas = set(), set()
    deficit = Counter()
    x = 0
    for i, fila in enumerate(tramos):
        for u in fila:
            y = 0
            for col in reversed(tramos[i+1:]):
                for v in col:
                    celdas.update(product(range(x, x+u), range(y, y+v)))
                    marcas.add((x+u-1, y+v-1))
                    deficit.update([u, v])
                    deficit[u+v] -= 1
                    y += v
            x += u
    comprobar(a, celdas, marcas, deficit)


@cache
def resta(lista):
    if len(lista) == 1:
        return Counter(), Counter(lista)
    d = len(lista)//2
    x, y = lista[:d], lista[d:]
    total = Counter({sum(lista): -1})
    pagos = Counter()
    for parte in (x, y):
        total[sum(parte)] += 2
        pieza, coste = resta(parte)
        for _ in range(2):
            total.update(pieza)
            pagos.update(coste)
    return total, pagos


def composiciones(n, piso=1):
    yield (n,)
    for u in range(piso, n//2+1):
        for l in composiciones(n-u, u):
            yield (u, *l)


def control():
    n = m = l = 0
    for a in range(2, 19):
        for i in range(1, a):
            for j in range(1, a-i):
                celdas = set(product(range(a+i), range(a+j)))
                marcas = set(product([a-1, a+i-1], [a-1, a+j-1]))
                d = Counter([i, i, j, j])
                d[i+j] -= 1
                comprobar(a, celdas, marcas, d)
                n += 1
        if a <= 9:
            for h in range(1, 4):
                for cortos in product(range(1, a), repeat=h):
                    escalera(a, cortos)
                    m += 1
    for w in range(1, 31):
        for lista in composiciones(w):
            total, pagos = resta(lista)
            assert set(pagos) == set(lista) and min(pagos.values()) > 0
            cuenta = total.copy()
            cuenta[w] += 1
            assert cuenta == pagos
            l += 1
    print("Cuatro marcas", n)
    print("Escaleras cortas", m)
    print("Particiones y pagos", l)


if __name__ == "__main__":
    control()
