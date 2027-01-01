"""Control entero por circuitos reversibles. Python 3.10 o posterior."""
from collections import deque
from itertools import product
from math import gcd


def paso(c, t, a, b, i, ifc):
    # Fases con la tercera trasladada a cero.
    h = [a, b, 0]
    ancho = (c + 1, t)[i]
    monto = (h[i] - h[i + 1] - ifc * ancho) % c
    if monto == 0:
        return None
    if i == 0:
        # Cima de la derecha, relativa a su base, con IAL o IFC.
        cima = monto
        while cima < ancho:
            cima += c
        # Primera fila de la tercera columna por encima de la base.
        techo = 0
        while techo <= b:
            techo += c
        if b + cima > techo + t:
            return None
    h[i] -= monto
    h[i + 1] += monto
    return ((h[0] - h[2]) % c, (h[1] - h[2]) % c), monto


def arcos(c, t, vertice):
    for i, ifc in product(range(2), repeat=2):
        ida = paso(c, t, *vertice, i, ifc)
        if ida is None:
            continue
        destino, monto = ida
        vuelta = paso(c, t, *destino, i, ifc)
        if vuelta is not None:
            assert vuelta == (vertice, c - monto)
            yield destino, i, monto


def insertar(base, vector):
    # Eliminación sin divisiones no exactas.
    for i in sorted(base):
        a = vector[i]
        if a:
            fila = base[i]
            vector = [fila[i] * x - a * y for x, y in zip(vector, fila)]
    d = gcd(*vector)
    if d:
        pivote = next(i for i, x in enumerate(vector) if x)
        base[pivote] = [x // d for x in vector]


def grafo(c, t):
    h = (c - 1) // 2
    referencia = {}
    componentes = cantidad = 0
    base = {}
    for v in product(range(c), repeat=2):
        if v in referencia:
            continue
        componentes += 1
        referencia[v] = [0] * (2 * h)
        cola = deque([v])
        while cola:
            u = cola.popleft()
            for z, i, r in arcos(c, t, u):
                cantidad += 1
                camino = referencia[u].copy()
                if 2 * r != c:
                    j = i * h + min(r, c - r) - 1
                    camino[j] += 1 if 2 * r < c else -1
                if z not in referencia:
                    referencia[z] = camino
                    cola.append(z)
                else:
                    insertar(base, [x - y for x, y in zip(camino, referencia[z])])
    assert len(referencia) == c * c
    assert len(base) == 2 * h, (c, t, len(base), 2 * h)
    return componentes, cantidad, 2 * h


if __name__ == '__main__':
    casos = aristas = pivotes = 0
    for c in range(2, 21):
        cantidades = []
        for t in range(c + 2, 2 * c + 2):
            k, m, r = grafo(c, t)
            cantidades.append(k)
            casos += 1
            aristas += m
            pivotes += r
        print(c, 'rango', r, 'componentes', min(cantidades), max(cantidades))
    print('Casos', casos, 'arcos', aristas, 'pivotes', pivotes)
