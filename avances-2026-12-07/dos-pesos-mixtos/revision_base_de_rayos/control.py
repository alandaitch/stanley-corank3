"""Verificación independiente mediante extremos y columnas del ideal."""
import os
for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[variable] = '1'

from collections import Counter
from itertools import accumulate
import numpy as np
assert __debug__


def periodo(b, u):
    # La construcción por parejas no genera las fórmulas de los extremos.
    if u == b:
        return [a for t in range(1, b) for a in (b-t, t)]
    D = [b-u]
    for t in range(1, b-1):
        a = u-t if t < u else u
        D.extend((a, b-a))
    return D + [u]


def columna(q, b, x, tres):
    i, u0 = divmod(x-1, b)
    k, u = q-1-i, u0+1
    if not k:
        p = []
    elif tres and not i:
        p = [k] + periodo(b, u)*(k//b)
    else:
        dos = [h for h in (b-u, u-1) if h]
        p = dos*k
        p.insert(0 if k >= b-1 else len(dos), k)
    if u < b:
        p.append(b-u)
    assert all(h > 0 for h in p)
    return p


def numerador(q, b, T):
    m = q*b
    X = np.zeros((m, m), dtype=np.int32)
    for x, y, z in T:
        X[:y, :z] = np.maximum(X[:y, :z], x)
    u = np.arange(m)
    inicio = u[:, None]+u
    mask = X > 0
    g = np.bincount(inicio[mask], minlength=m)
    g -= np.bincount((inicio+X)[mask], minlength=m)
    calculado = np.convolve(g, [1, -2, 1])
    esperado = np.zeros_like(calculado)
    esperado[0] = 1
    esperado[m-q] -= b
    esperado[m-b] -= q*q
    esperado[m-1] += m*q
    esperado[m] = -esperado.sum()
    assert np.array_equal(calculado, esperado)
    return int(X.sum())


def verificar(q, b, tres):
    m = b*q
    T = set()
    reparto = Counter()
    previa = []
    for x in range(1, m):
        alturas = columna(q, b, x, tres)
        reparto.update(alturas)
        etiquetas = []
        for h, z in zip(alturas, accumulate(alturas)):
            etiquetas.extend([x+z]*h)
            if x+z < m:
                T.add((x, m-x-z, z))
        assert len(etiquetas) == m-x
        assert all(u <= v for u, v in zip(previa, etiquetas))
        previa = etiquetas
    objetivo = Counter({h: b for h in range(1, q)})
    objetivo.update({h: q*q for h in range(1, b)})
    assert objetivo == reparto
    assert len(T) == 1 + q*m - b - q*q
    for x, y, z in T:
        assert (x-1)//b+max((y-1)//b, (z-1)//b) <= q-2
        if tres:
            assert (y-1)//b+(z-1)//b <= q-2
    if q <= 14 or (q, b) == (19, 6):
        s = numerador(q, b, T)
        if tres and (q, b) == (19, 6):
            print('Orden 19, seis rayos, tres proyecciones', len(T), s)
        return 1
    return 0


if __name__ == '__main__':
    casos = tres = completos = 0
    for q in range(3, 31):
        for b in range(2, q+1):
            completos += verificar(q, b, False)
            casos += 1
            if (q-1) % b == 0:
                completos += verificar(q, b, True)
                casos += 1
                tres += 1
    print('Total', casos, 'con tres proyecciones', tres, 'series calculadas', completos)
