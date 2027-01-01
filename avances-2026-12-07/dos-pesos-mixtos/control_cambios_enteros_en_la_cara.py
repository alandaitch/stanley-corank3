"""Comprobaciones para CAMBIOS_ENTEROS_EN_LA_CARA. Python 3.10+, sin -O."""

from collections import Counter
from itertools import combinations, product
from random import Random


def medir(a, b, marcas):
    """Calcular edades por sucesores alrededor de la marca modificada."""
    for (x, y), (u, v) in combinations(marcas, 2):
        assert max(abs(x-u), abs(y-v), abs(x+y-u-v)) >= a
    d = {}
    caja = range(-b, b+2)
    for x, y in product(reversed(caja), reversed(caja)):
        d[x, y] = 0 if (x, y) in marcas else 1 + min(
            d.get((x+1, y), b+1), d.get((x, y+1), b+1))
    # Para estas celdas se vieron todos los sitios alcanzables en b pasos.
    h = Counter(d[x, y] for x, y in product(range(-b, 2), repeat=2))
    assert max(h) <= b
    return h


def cambio(a, b, marcas, mover=True):
    locales = {(x, y) for x, y in marcas if -b <= x <= b+1 and -b <= y <= b+1}
    antes = medir(a, b, locales)
    locales.remove((0, 0))
    if mover:
        locales.add((0, 1))
    despues = medir(a, b, locales)
    despues.subtract(antes)
    assert not sum(despues.values())
    assert despues[0] == (0 if mover else -1)
    assert all(despues[i] == (i+1)*despues[0] for i in range(a))
    return despues


def formula(a, r, v):
    d = Counter()
    d[a] -= 1
    for i in range(r-1):
        d[2*a-r+i] += 1
    for i in range(2):
        d[2*a-r-1+i] += 1
    for i in range(r):
        d[a+v-2+i] -= 1
    return d


def alternado(a, r, v, impar):
    for k, i in product(range(-8, 9), repeat=2):
        x = i*(2*a-1)-k*r
        y = k*(a+1)
        yield x, y
        yield x+a-1, y+(impar if i % 2 else v)


def operadores(a):
    b = 2*a-2
    r, s = a//2, (a+1)//2
    d = cambio(a, b, ((a*i-r*j, a*j-s*i)
                       for i, j in product(range(-10, 11), repeat=2)), mover=False)
    assert d[0] == -1
    # Construir el vector de coordenada inicial uno.
    bajas = Counter({i: -x for i, x in d.items()})
    anchos = {}
    for paso, v in [(2, v) for v in range(2, a)] + ([(3, 2)] if a >= 4 else []):
        mov = cambio(a, b, alternado(a, paso, v, 2))
        assert mov == formula(a, paso, v)
        anchos[paso, v] = mov
    for v in range(2, a-1):
        mov = anchos[2, v+1].copy()
        mov.subtract(anchos[2, v])
        assert mov == Counter({a+v-2:1, a+v:-1})
    if a % 2:
        puente = anchos[2, a-1].copy()
    else:
        puente = anchos[3, 2].copy()
        puente.subtract(anchos[2, 2])
    assert sum(puente[k] for k in range(a+1, b+1, 2)) == 1
    altos = {b+1: cambio(a, b+1, alternado(a, 2, 2, 1))}
    for j in range(b+2, 3*a+4):
        c = j+1-a
        altos[j] = cambio(a, j, ((a*u, c*v)
                                  for u, v in product(range(-8, 9), repeat=2)))
    for j, x in altos.items():
        assert x[j] == 1
    return bajas, altos, anchos, puente


def resta(v, x, c):
    for j, d in x.items():
        v[j] -= c*d


def main():
    azar = Random(70427)
    cuentas = Counter()
    for a in range(3, 23):
        bajas, altos, anchos, puente = operadores(a)
        cuentas["Borrados"] += 1
        cuentas["Traslados alternados"] += len(anchos)
        cuentas["Edades superiores"] += len(altos)
        for b in range(2*a-2, 3*a+4):
            for _ in range(12):
                x = Counter({j: azar.randrange(-10**5, 10**5) for j in range(b+1)})
                for j in range(a):
                    x[j] = (j+1)*x[0]
                x[b] -= sum(x.values())
                for j in reversed(range(2*a-1, b+1)):
                    resta(x, altos[j], x[j])
                resta(x, bajas, x[0])
                resta(x, puente, sum(x[j] for j in range(a+1, 2*a-1, 2)))
                for j in range(2, a-1):
                    c = x[a+j-2]
                    resta(x, anchos[2, j+1], c)
                    resta(x, anchos[2, j], -c)
                assert not any(x.values())
                cuentas["Vectores corregidos"] += 1
    print("Separaciones de tres a 22. Cota máxima 3a+3.")
    for k, n in cuentas.items():
        print(k, n)
    print("Sin discrepancias.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    main()
