"""Generador de certificados para las dos rectas pesadas. Python 3.10+."""

from itertools import accumulate
import sys
from control_base_de_dos_rectas import base


def cortes(lista):
    return tuple(accumulate(i for i in lista if i))[:-1]


def certificado(a, b, c, un_eje=False):
    """Máximos como ternas de exponentes ordinarios x,y,z, en el orden de la nota."""
    q = len(a)
    d, m = q-1, q*(q-1)
    assert q >= 5 and len(b) == q and min(*a, *b, c) >= 0 and a[0] > 0
    assert not un_eje or c == 0 or c >= d-1
    if any(b):
        prefijos = list(accumulate(d+x for x in a))
        assert all(any(k*d <= p <= k*d+a[0] for p in prefijos) for k in range(1, q+1))
    # (2) y (3), en orden de borrado.
    pisos = []
    for j, w in enumerate(b):
        if w:
            pisos.append((w, [d+x for x in a]+[c+sum(b[j+1:])]))
    for j, w in enumerate(a):
        if w:
            pisos.append((w, [d]*q+[c+sum(a[j+1:])]))
    if un_eje and c:
        pisos.append((c, [q]*d))
    salida = []
    altura = 0
    anterior = None
    for w, lista in pisos:
        W = sum(lista)
        nuevos = cortes(lista)
        if anterior is not None:
            assert all(any(k <= p <= k+w for p in anterior) for k in nuevos)
        altura += w
        salida.extend((W-k-1, k-1, altura-1) for k in nuevos)
        anterior = nuevos
    if un_eje:
        fondo = base(q) if c else [(x, z, y) for x, y, z in base(q)]
    else:
        fondo = [(z+c, y, x) for x, y, z in base(q)]
        if c:
            fondo.extend((c-1, m-k-1, k-1) for k in cortes([q]*d))
    for x, y, z in fondo:
        assert any(x < W-k and y < k for k in anterior)
        salida.append((x, y, z+altura))
    return tuple(salida)


def datos(q, caso):
    if caso == 'plano':
        T = q+1
        return [T*T, 2*T]+[T]*(q-2), [j*T for j in range(1, q+1)], T
    if caso == 'restriccion':
        return [4*q, 4]+[0]*(q-2), [j*4 for j in range(q)], 0
    raise ValueError('Use plano o restriccion.')


def comprobar(a, b, c, modo):
    q = len(a)
    d, m = q-1, q*(q-1)
    n = m+sum(a)+sum(b)+c
    sitios = certificado(a, b, c, modo)
    eventos = [[] for _ in range(n)]
    for x, y, z in sitios:
        assert min(x, y, z) >= 0 and x+y+z == n-3
        eventos[x].append((y, z+1))
    assert len(set(sitios)) == len(sitios)
    # Barrido de las cajas por x decreciente, con el frente en yz.
    alto = [0]*(n+1)
    dif = [0]*(n+1)
    for x in reversed(range(n)):
        for y, h in eventos[x]:
            alto[y] = max(alto[y], h)
        for y in reversed(range(n-x)):
            h = alto[y] = max(alto[y], alto[y+1])
            if h:
                dif[x+y] += 1
                dif[x+y+h] -= 1
    serie = list(accumulate(dif))
    assert serie[n-3] == len(sitios)
    # Numerador de la serie de los monomios.
    num = serie[:]
    for _ in range(3):
        for k in range(n, 0, -1):
            num[k] -= num[k-1]
    # Numerador por incidencia de las rectas.
    obj = [0]*(n+1)
    obj[0] = 1
    obj[n-1] += m*q
    for x in a:
        for y in b:
            obj[n-d-x-y] -= 1
    obj[n-q-c] -= d
    extra = 0
    for lista in (a, b):
        larga = int(sum(bool(x) for x in lista)+bool(c) >= 2)
        if larga:
            obj[n-sum(lista)-c] -= 1
            extra += 1
        for x in lista:
            if x:
                obj[n-x] += q+larga-1
    if c:
        obj[n-c] += d+extra-1
    obj[n] = -sum(obj)
    assert num == obj
    return n, len(sitios), sum(serie)


def programa():
    for q in (5, 7, 8):
        for caso in ('plano', 'restriccion'):
            a, b, c = datos(q, caso)
            t = comprobar(a, b, c, False)
            assert comprobar(a, b, c, True) == t
            print('q', q, caso, 'masa', t[0], 'máximos', t[1], 'monomios', t[2])
    ensayos = 0
    for q in (5, 6, 7):
        d = q-1
        for a in ([d]*q, [d*d]+[d*d+1]*(q-1), [d]+[0]*(q-1)):
            for b in ([0]*q, list(range(q)), [1]*q):
                for c in (0, 1, 2, 2*q):
                    comprobar(a, b, c, False)
                    ensayos += 1
    print('Otros parámetros', ensayos)


if __name__ == '__main__':
    assert __debug__
    if len(sys.argv) == 1:
        programa()
    else:
        print(certificado(*datos(int(sys.argv[1]), sys.argv[2])))
