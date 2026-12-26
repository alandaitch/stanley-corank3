"""Pruebe el criterio de solapes sin suponer realizabilidad de cada perfil."""
from comprobar import vectores, unir, trasladar, sombras
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


@lru_cache(None)
def cilindro(u, i, tope):
    return tuple(sum(1 << j for j, w in enumerate(vectores(3, d))
                     if all(k == i or w[k] <= u[k] for k in range(3))) for d in range(tope+1))


def contar(cajas, ejes, tope, infinito=False):
    por_grupos = [[0]*(tope+1) for i in range(3)]
    for u, i in zip(cajas, ejes):
        capas = cilindro(u, i, tope) if infinito else sombras(u)
        for j, mascara in enumerate(capas):
            por_grupos[i][j] |= mascara
    union = [(a | b | c).bit_count() for a, b, c in zip(*por_grupos)]
    extra = [a.bit_count()+b.bit_count()+c.bit_count()-h
             for (a, b, c), h in zip(zip(*por_grupos), union)]
    return union, extra


def paso(u, i):
    return u[i]-u[i-1] if i else u[0]


def verificar(cajas, ejes, D, f):
    objetivo = D+2-f
    tope = 2*D+4
    h, inicial = contar(cajas, ejes, tope)
    C, limite = contar(cajas, ejes, tope, True)
    R = [paso(C, j) if j <= D else 0 for j in range(tope+1)]
    assert all(limite[j] > limite[j+1] or limite[j] == limite[j+1] == 0
               for j in range(D, tope))
    B = [paso(limite, j) if j<=D else 0 for j in range(tope+1)]
    criterio = limite == inicial and limite[D] == 0
    aciertos = []
    for delta in sorted({1, objetivo, objetivo+1}):
        real, actual = contar(trasladar(cajas, ejes, delta), ejes, tope)
        if f+delta >= D+1:
            assert actual == limite
        for i in range(tope+1):
            zona = slice(max(0, i-delta+1), i+1)
            exceso = real[i]-sum(R[zona])-(h[i-delta] if i>=delta else 0)
            formula = sum(B[zona])-actual[i]+(inicial[i-delta] if i>=delta else 0)
            assert exceso == formula
        coincide = all(real[i] == sum(R[max(0, i-delta+1):i+1])+
                      (h[i-delta] if i>=delta else 0) for i in range(tope+1))
        if delta >= objetivo:
            assert criterio == coincide
        aciertos.append(coincide)
    return criterio, not criterio and aciertos[0]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    for D, f in ((1, 1), (2, 1), (2, 2), (2, 3), (3, 3)):
        todos = [u for u in vectores(3, f+D-1) if max(u) >= f-1]
        resumen = Counter()
        for k in range(1, 4):
            for cajas in combinations(todos, k):
                dirs = [tuple(i for i, v in enumerate(u) if v>=f-1) for u in cajas]
                for ejes in product(*dirs):
                    cumple, temporal = verificar(cajas, ejes, D, f)
                    resumen['orientaciones'] += 1
                    resumen['cumplen'] += int(cumple)
                    resumen['solo primer paso'] += int(temporal)
        print('D', D, 'f', f, dict(resumen))
