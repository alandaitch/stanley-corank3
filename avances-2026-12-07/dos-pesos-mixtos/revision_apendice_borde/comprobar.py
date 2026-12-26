"""Verifique el transporte hacia arriba por divisores y componentes."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import prod


@lru_cache(None)
def vectores(c, d):
    if c == 1:
        return ((d,),)
    return tuple((v,) + q for v in range(d+1) for q in vectores(c-1, d-v))


@lru_cache(None)
def sombras(caja):
    return tuple(sum(1 << i for i, punto in enumerate(vectores(len(caja), d))
                     if all(x <= y for x, y in zip(punto, caja))) for d in range(sum(caja)+1))


def unir(cajas):
    capas = [0]*(sum(cajas[0])+1)
    for p in cajas:
        for i, trozo in enumerate(sombras(p)):
            capas[i] |= trozo
    return tuple(t.bit_count() for t in capas)


def trasladar(cajas, ejes, delta):
    return tuple(tuple(v + delta*(i == eje) for i, v in enumerate(p))
                 for p, eje in zip(cajas, ejes))


def esperado(h, D, delta):
    # El tramo final se desplaza y el nivel D se repite.
    return h[:D+1] + (h[D],)*delta + h[D+1:]


def componentes(cajas, D):
    n = len(cajas)
    colores = list(range(n))
    for i, j in combinations(range(n), 2):
        if sombras(cajas[i])[D] & sombras(cajas[j])[D]:
            a, b = colores[i], colores[j]
            colores = [a if v == b else v for v in colores]
    return [tuple(j for j, v in enumerate(colores) if v == k) for k in set(colores)]


def medir(c, D, limite):
    candidatas = [u for u in vectores(c, 2*D) if max(u) >= D]
    resumen = Counter()
    for k in range(1, min(limite, len(candidatas))+1):
        for cajas in combinations(candidatas, k):
            h = unir(cajas)
            grupos = componentes(cajas, D)
            admisibles = [{i for i, w in enumerate(p) if w >= D} for p in cajas]
            soluciones = prod(len(set.intersection(*(admisibles[i] for i in bloque)))
                              for bloque in grupos)
            buenas = 0
            resumen['familias'] += 1
            for ejes in product(*admisibles):
                resumen['orientaciones'] += 1
                valida = all(len({ejes[j] for j in grupo}) == 1 for grupo in grupos)
                resultados = {}
                for delta in (1, 3):
                    real = unir(trasladar(cajas, ejes, delta))
                    meta = esperado(h, D, delta)
                    error = tuple(a-b for a, b in zip(real, meta))
                    assert min(error) >= 0
                    assert valida == (not any(error))
                    resultados[delta] = error
                a, b = resultados[1], resultados[3]
                assert b == tuple(sum(a[j] for j in range(i-2, i+1) if 0 <= j < len(a))
                                  for i in range(len(b)))
                buenas += int(valida)
            assert buenas == soluciones
            resumen['sin solución'] += int(not soluciones)
            resumen['válidas'] += buenas
    print('Variables', c, 'D', D, 'hasta', min(limite, len(candidatas)), dict(resumen))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    for c, D, limite in ((3, 0, 1), (3, 1, 6), (3, 2, 15), (3, 3, 3), (4, 1, 10)):
        medir(c, D, limite)
