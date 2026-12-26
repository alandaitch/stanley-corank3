"""Control del borde en corrango tres. Use Python 3.10 o posterior."""
from functools import lru_cache
from itertools import combinations, product
from math import comb


def matroide(pesos, largas=()):
    """Calcule h por las incidencias entre puntos y rectas."""
    n = sum(pesos)
    lineas = list(map(set, largas))
    for i, j in combinations(range(len(pesos)), 2):
        veces = sum({i, j} <= l for l in lineas)
        assert veces <= 1
        if not veces:
            lineas.append({i, j})
    p = [0]*(n+1)
    p[0] = 1
    for l in lineas:
        p[n-sum(pesos[i] for i in l)] -= 1
    for i, peso in enumerate(pesos):
        p[n-peso] += sum(i in l for l in lineas)-1
    return tuple(sum(p[j]*comb(2+d-j, 2) for j in range(d+1)) for d in range(n-2))


def terminos(d):
    for i in range(d+1):
        for j in range(d-i+1):
            yield i, j, d-i-j


@lru_cache(None)
def capas(exp):
    """Codifique cada grado por una máscara de los dos primeros exponentes."""
    n = sum(exp)
    grupos = [0]*(n+1)
    for i, j, k in product(*(range(v+1) for v in exp)):
        grupos[i+j+k] |= 1 << (i*(n+1)+j)
    return tuple(grupos)


def serie(maximales):
    hitos = [capas(a) for a in maximales]
    salida = []
    for columna in zip(*hitos):
        valor = 0
        for c in columna:
            valor |= c
        salida.append(valor.bit_count())
    return tuple(salida)


def primeras_diferencias():
    total = admisibles = 0
    for d in range(3, 10):
        for n in (1, 2, 3):
            for grupo in combinations(terminos(d), n):
                h = serie(grupo)
                for k in range(1, (d+1)//2):
                    u, v = h[k]-h[k-1], h[k+1]-h[k]
                    total += 1
                    assert min(u, v) >= 0
                    if u <= 1:
                        admisibles += 1
                        assert v <= u
    print('Pares de diferencias', total, 'con primera hasta uno', admisibles)


def caja_corta():
    total = filtro = 0
    for t in range(5, 10):
        m = 2*t-4
        puntos = list(terminos(m))
        for a in puntos:
            if max(a) >= t-2 or a != tuple(sorted(a)):
                continue
            otros = [v for v in puntos if v != a]
            for n in range(3):
                for resto in combinations(otros, n):
                    total += 1
                    h = serie((a,)+resto)
                    assert h[:3] == (1, 3, 6)
                    delta = h[t-1]-h[t-2]
                    if delta in (-1, 0):
                        filtro += 1
                        assert h[t]-h[t-1] < delta-1
    print('Uniones con caja corta señalada', total, 'pasan primera cota', filtro)


def ejemplos():
    empates = matroide((2, 1, 1, 1), ((1, 2, 3),))
    assert empates == serie(((1, 1, 0), (0, 1, 1)))
    print('Empate', empates)
    inicial = ((2, 1, 1), (0, 1, 3), (0, 0, 4))
    assert serie(inicial) == matroide((3, 2, 1, 1))
    subidos = []
    for a in inicial:
        assert a.count(max(a)) == 1
        subidos.append(tuple(u+int(u == max(a)) for u in a))
    real = serie(subidos)
    meta = matroide((4, 2, 1, 1))
    assert real[3] == 6 and meta[3] == 5
    print('Transporte', real, 'objetivo', meta)
    for f in range(1, 61):
        nuevo = ((f-1, 2, 0), (f-1, 0, 2), (f+1, 0, 0))
        assert serie(nuevo) == matroide((f, 2, 1, 1))
    print('Reparaciones', 60)
    objetivo = matroide((5, 3, 2, 1, 1), ((0, 2, 4), (1, 3, 4)))
    a = (3, 3, 3)
    candidatos = [p for p in terminos(9) if p != a]
    buenos = [r for r in combinations(candidatos, 3) if serie((a,)+r) == objetivo]
    assert ((0, 0, 9), (1, 2, 6), (1, 3, 5)) in buenos
    print('Tres lados cortos', objetivo, 'certificados con la caja', len(buenos))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    primeras_diferencias()
    caja_corta()
    ejemplos()
