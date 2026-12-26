"""Serie directa de la cadena de dos rectas con coordenadas positivas."""
import os
for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
    os.environ[variable] = '1'

from itertools import accumulate, product
import numpy as np
assert __debug__


def base(q):
    d = q-1
    m = q*d
    T = set()
    for b in range(d):
        for u in range(1, (d-b)*d+1):
            alturas = [d]
            if b:
                alturas.append(d-1 - ((u-1) % (d-1)))
            elif u % q != 1:
                j, k = divmod(u-1, q)
                r = d-k
                alturas.append(r if r >= j+1 else r+1)
            for a in alturas:
                v = b*d+a
                if u+v < m:
                    T.add((u, m-u-v, v))
    return T


def perfil(q, a, b, c, T):
    d = q-1
    n = d*q + sum(a) + sum(b) + c
    assert all(min(t) > 0 and sum(t) == n for t in T)
    # Altura de la columna (x,y). Las dos diferencias cuentan los tres factores.
    Z = np.zeros((n, n), dtype=np.int32)
    for x, y, z in T:
        Z[:x, :y] = np.maximum(Z[:x, :y], z)
    i = np.arange(n, dtype=np.int32)
    grados = i[:, None] + i
    usos = Z > 0
    borde = np.bincount(grados[usos], minlength=n)
    borde -= np.bincount((grados+Z)[usos], minlength=n)
    num = np.convolve(borde, [1, -2, 1])
    # El término de cada punto suma su incidencia menos uno.
    esperado = np.zeros_like(num)
    esperado[0] = 1

    def recta(p):
        p = [a for a in p if a]
        if len(p) >= 2:
            esperado[n-sum(p)] -= 1
            for u in p:
                esperado[n-u] += 1

    recta(a+[c])
    recta(b+[c])
    for _ in range(d):
        recta([c]+[1]*q)
    for v, w in product(a, b):
        recta([v, w]+[1]*d)
    for u in a+b+[c]+[1]*(d*q):
        if u:
            esperado[n-u] -= 1
    esperado[n] = -sum(esperado)
    assert np.array_equal(esperado, num)
    return int(Z.sum())


def paso(T, k, partes, t):
    assert t > 0
    partes = [u for u in partes if u]
    n = sum(partes)
    cortes = list(accumulate(partes))[:-1]
    # Proyección de cada maximal al reponer el centro.
    for v in T:
        r, s = (z for i, z in enumerate(v) if i != k)
        assert any(r <= n-b and s <= b for b in cortes)
    R = {v[:k]+(v[k]+t,)+v[k+1:] for v in T}
    for b in cortes:
        u = (n-b, b)
        R.add(u[:k]+(t,)+u[k:])
    return R


def cadena(q, a, b, c, cruzado):
    d = q-1
    T = base(q)
    if cruzado:
        T = {(z, y, x) for x, y, z in T}
        if c:
            T = paso(T, 0, [q]*d, c)
    elif c:
        T = paso(T, 2, [q]*d, c)
    else:
        T = {(x, z, y) for x, y, z in T}
    for j in reversed(range(q)):
        if a[j]:
            T = paso(T, 2, [d]*q+[c+sum(a[j+1:])], a[j])
    for j in reversed(range(q)):
        if b[j]:
            T = paso(T, 2, [d+v for v in a]+[c+sum(b[j+1:])], b[j])
    return len(T), perfil(q, a, b, c, T)


def programa(q):
    d = q-1
    h = q+1
    cero = [0]*q
    casos = [
        ([h*h, 2*h]+[h]*(q-2), [h*i for i in range(1, q+1)], h),
        ([4*q, 4]+[0]*(q-2), [4*i for i in range(q)], 0)
    ]
    for c in (0, 1, d-2, d-1):
        casos.extend([
            ([d+2, 2]+[1]*(q-2), [2, 1]+[0]*(q-2), c),
            ([d*d]+[d*d+1]*(q-1), [1]*q, c),
            ([2*d, 2*d]+[d]*(q-2), [0]*(q-1)+[2], c),
            ([1]*q, cero, c),
        ])
    pruebas = 0
    for j, (a, b, c) in enumerate(casos):
        P = list(accumulate(d+v for v in a))
        assert not any(b) or all(any(k*d <= p <= k*d+a[0] for p in P)
                                 for k in range(1, q+1))
        v = cadena(q, a, b, c, True)
        pruebas += 1
        if c == 0 or c >= d-1:
            assert v == cadena(q, a, b, c, False)
            pruebas += 1
        if j < 2:
            print('Orden', q, 'masa', q*d+sum(a)+sum(b)+c,
                  'maximales', v[0], 'monomios', v[1])
    print('Orden', q, 'casos', len(casos), 'construcciones', pruebas)


if __name__ == '__main__':
    for q in (5, 7):
        programa(q)
