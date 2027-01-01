"""Ventanas para dos rectas pesadas. Python 3.12 y NumPy."""
import os
for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[variable] = '1'

from itertools import permutations, combinations
import numpy as np

assert __debug__


def datos(q):
    # Plano afín y direcciones. Los identificadores 0,...,q están al infinito.
    def p(x, y):
        return q+1 + q*x + y % q

    r = frozenset(range(q+1))
    verticales = [frozenset([q] + [p(x, y) for y in range(q)]) for x in range(q)]
    oblicuas = [frozenset([m] + [p(x, m*x+b) for x in range(q)])
                for m in range(q) for b in range(q)]
    lineas = [r] + verticales + oblicuas
    H = tuple(sorted(r | verticales[0]))
    F = tuple(i for i in range(q*q+q+1) if i not in H)
    assert all(len(L) == q+1 for L in lineas)
    assert all(len(L & M) == 1 for L, M in combinations(lineas, 2))
    grupos = {i: [L - {i} for L in lineas if i in L] for i in H + F}
    assert all(len(g) == q+1 for g in grupos.values())
    assert all(len(set.union(*(set(a) for a in g))) == q*q+q for g in grupos.values())
    a = {i: q+1 for i in H}
    a[0], a[1] = 2*(q+1), (q+1)**2
    for y in range(q):
        a[p(0, y)] = (q+1)*(y+1)
    a.update({i: 1 for i in F})
    return grupos, a, H, F


def primeros(q, grupos, a, F):
    # Si hay un emparejamiento con diferencia a lo sumo uno,
    # también sirve el orden creciente en ambos lados.
    completas = {p: sorted(sum(a[i] for i in g) for g in grupos[p]) for p in F}
    pruebas = 0
    for p, u in permutations(F, 2):
        ultimas = sorted(sum(a[i] for i in g - {p}) for g in grupos[u])
        assert ultimas[0] >= 2
        assert any(abs(c-d) > 1 for c, d in zip(completas[p], ultimas))
        pruebas += 1
    print('Dos livianos iniciales', pruebas)


def transiciones(q, grupos, a, H, F):
    # Con q=5 se consideran los subconjuntos de pesados aún no borrados.
    # Se permiten todas las configuraciones, incluso las inalcanzables.
    total = 0
    completos = 0
    for h in H:
        otros = [p for p in H if p != h]
        num = 1 << len(otros)
        conservados = ((np.arange(num)[:, None] >> np.arange(len(otros))) & 1).astype(np.int16)

        def masas(centro):
            m = np.zeros((num, q+1), dtype=np.int16)
            for j, g in enumerate(grupos[centro]):
                m[:, j] = len(g.intersection(F))
                for k, p in enumerate(otros):
                    if p in g:
                        m[:, j] += conservados[:, k]*a[p]
            return m

        # Las filas se indexan por el liviano inicial borrado o su ausencia.
        antes = masas(h)[None, :, :] - np.array(
            [[int(i in g) for g in grupos[h]] for i in (None,)+F],
            dtype=np.int16)[:, None, :]
        antes.sort(axis=2)
        for u in F:
            candidatos = [i for i in (None,)+F if i != u]
            despues = masas(u)[None, :, :] - np.array(
                [[int(i in g) for g in grupos[u]] for i in candidatos],
                dtype=np.int16)[:, None, :]
            despues.sort(axis=2)
            assert np.all(despues[:, :, 0] >= 2)
            previos = antes[[j for j, i in enumerate((None,)+F) if i != u]]
            assert np.all(previos.sum(axis=2) == despues.sum(axis=2)+1)
            # O faltan cortes, o no hay emparejamiento entre tamaños.
            llenos = previos[:, :, 0] > 0
            posible = np.all(np.abs(previos-despues) <= 1, axis=2)
            assert not np.any(llenos & posible)
            completos += int(llenos.sum())
            total += llenos.size
    assert total == len(H)*(1 << (len(H)-1))*len(F)**2
    print('Pesado a liviano', total, 'con todas las clases previas', completos)


if __name__ == '__main__':
    for q in (5, 7, 11):
        grupos, a, H, F = datos(q)
        print('Orden', q, 'puntos', len(a), 'masa', sum(a.values()))
        primeros(q, grupos, a, F)
        if q == 5:
            transiciones(q, grupos, a, H, F)
        elegidos = (0, 1) + tuple(range(q+2, 2*q+1))
        b = {i: 1 for i in F}
        b[0], b[1] = 4, 4*q
        for j in range(1, q):
            b[q+1+j] = 4*j
        reducidos = {p: [g & set(b) for g in grupos[p]] for p in b}
        print('Restricción', q, 'puntos', len(b), 'masa', sum(b.values()))
        primeros(q, reducidos, b, F)
        if q <= 7:
            transiciones(q, reducidos, b, elegidos, F)
