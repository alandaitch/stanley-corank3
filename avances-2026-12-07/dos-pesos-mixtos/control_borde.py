"""Verifique los ejemplos con Python 3.10 o posterior."""
from itertools import product
from math import comb


def serie_generadores(pesos, rectas_largas):
    n = sum(pesos)
    grupos = [i for i, w in enumerate(pesos) for _ in range(w)]
    h = [0]*(n-2)
    for mascara in range(1 << n):
        soporte = {q for j, q in enumerate(grupos) if mascara & (1 << j)}
        if len(soporte) <= 2 or any(soporte <= recta for recta in rectas_largas):
            continue
        k = mascara.bit_count()
        for d in range(k-2):
            h[n-k+d] += (-1)**d * comb(k-3, d)
    return h


def serie_divisores(maximales):
    r, = {sum(p) for p in maximales}
    ideal = set()
    for p in maximales:
        ideal.update(product(*(range(v+1) for v in p)))
    h = [0]*(r+1)
    for m in ideal:
        h[sum(m)] += 1
    return h


def comparar(nombre, pesos, lineas, maximales, valido=True):
    h = serie_generadores(pesos, lineas)
    g = serie_divisores(maximales)
    print(nombre, pesos, 'objetivo', h, 'divisores', g)
    assert (h == g) == valido
    if not valido:
        assert h[3] == 5 and g[3] == 6


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    comparar('Empates', (2, 1, 1, 1), [{1, 2, 3}], [(1, 1, 0), (0, 1, 1)])
    original = [(2, 1, 1), (0, 1, 3), (0, 0, 4)]
    comparar('Sin empates', (3, 2, 1, 1), [], original)
    nuevos = []
    for c in original:
        assert c.count(max(c)) == 1
        nuevos.append(tuple(v+int(v == max(c)) for v in c))
    comparar('Transporte fallido', (4, 2, 1, 1), [], nuevos, False)
    for f in range(1, 9):
        comparar('Cambio de certificado', (f, 2, 1, 1), [],
                 [(f-1, 2, 0), (f-1, 0, 2), (f+1, 0, 0)])
    comparar('Lados cortos', (5, 3, 2, 1, 1), [{0, 2, 4}, {1, 3, 4}],
             [(3, 3, 3), (0, 0, 9), (1, 2, 6), (1, 3, 5)])
