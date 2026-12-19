# Ningún humano revisó este texto.
"""Solo diferencias de perfiles y comparaciones de dos filas. No hay geometrías."""
from itertools import product
from functools import lru_cache

# Orden X, L, S, P, Q, O, U, V.
CERO = (0,) * 8


def diferencias():
    corto = range(-1, 2)
    largo = range(-2, 3)
    for x, l, s, p, q in product(largo, corto, corto, largo, largo):
        d = x, l, s, p, q, -p-q, -x-2*l-p, -x-2*s-q
        if d != CERO and max(map(abs, d)) <= 2:
            yield d


def descenso_conforme(d, v):
    if any(x*y < 0 or abs(y) > abs(x) for x, y in zip(d, v)):
        return False
    return any(0 < abs(y) < abs(x) for x, y in zip(d, v))


def costo(d):
    return (sum(x*x for x in d), *(d[i]**2 for i in (3, 4, 0, 5, 6, 7)))


def paridad(d):
    return tuple(x % 2 for x in d)


@lru_cache(maxsize=None)
def resta(d, v):
    return tuple(x-y for x, y in zip(d, v))


def inventarios(filas):
    x, l, s, p, q, o, u, v = (-min(col) for col in zip(*filas))
    return (x+2*l+p+u, x+2*s+q+v, p+q+o)


def control():
    universo = list(diferencias())
    posibles = {d for d in universo if not any(
        descenso_conforme(d, v) for v in universo)}
    menores = {d: [v for v in universo + [CERO]
                   if paridad(v) == paridad(d) and costo(v) < costo(d)]
               for d in posibles}

    def pasa(filas):
        minimos = tuple(map(min, zip(*filas)))
        originales = [resta(d, minimos) for d in filas]
        for i, x in enumerate(originales):
            for y in originales[:i]:
                for v in menores[resta(x, y)]:
                    if all(abs(z) <= a+b for z, a, b in zip(v, x, y)):
                        return False
        return True

    def ampliar(filas, candidatos):
        yield filas
        while candidatos:
            d = candidatos.pop()
            actual = filas + (d,)
            if pasa(actual):
                nuevos = {v for v in candidatos if resta(v, d) in posibles}
                yield from ampliar(actual, nuevos)

    resumen = {}
    cuenta = 0
    for filas in ampliar((CERO,), posibles.copy()):
        b, c, a = inventarios(filas)
        cuenta += 1
        datos = (max(b, c), b+c, len(filas))
        resumen[a] = tuple(map(max, zip(resumen.get(a, (0, 0, 0)), datos)))
    print("Diferencias iniciales y tras descenso conforme", len(universo), len(posibles))
    print("Familias con origen, incluida la constante", cuenta)
    print("Residuo A | max(B,C) | B+C | perfiles distintos")
    for a, linea in sorted(resumen.items()):
        print(a, *linea, sep=" | ")


if __name__ == "__main__":
    control()
