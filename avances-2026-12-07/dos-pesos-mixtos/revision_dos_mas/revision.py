"""DMAS1 y DMAS2. Adaptación del control por grafos de PTFX1. Python 3.10 o posterior."""
from collections import deque
from itertools import product
from math import gcd


def paso(c, t, a, b, i, ifc):
    # Fases con la tercera trasladada a cero.
    h = [a, b, 0]
    ancho = (c + 2, t)[i]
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


def reversibles(c, t, vertice):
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
            for z, i, r in reversibles(c, t, u):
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
    if (c, t) == (4, 7):
        # b=p=6 implica f=0. La otra opción b=t implica f+g=0.
        for identidad in [[1, 0], [1, 1]]:
            ampliada = base.copy()
            insertar(ampliada, identidad)
            assert len(ampliada) == 2 * h
    else:
        assert len(base) == 2 * h
    return cantidad, len(base)


def fases(c, t):
    # Distinga ahora las c^3 ternas, sin restar la tercera fase.
    p = c + 2
    grupos = {}
    entrantes = {}
    salientes = {}
    for u in product(range(c), repeat=3):
        paridad = sum(v % 2 for v in u) if not gcd(c, t) % 2 else 0
        grupos.setdefault((sum(u) % c, paridad), set()).add(u)
        entrantes[u], salientes[u] = [], []
    for u in salientes:
        a, b, z = u
        for l in (0, p):
            monto = (a - b - l) % c
            cima = p + (monto - p) % c
            h = (z - b - 1) % c + 1
            if monto and cima <= h + t:
                v = ((b + l) % c, (a - l) % c, z)
                salientes[u].append(v)
                entrantes[v].append(u)
        for l in (0, t):
            v = (a, (z + l) % c, (b - l) % c)
            if v != u:
                salientes[u].append(v)
                entrantes[v].append(u)

    for grupo in grupos.values():
        for adyacencias in (salientes, entrantes):
            cola = [min(grupo)]
            alcanzados = set(cola)
            for u in cola:
                for v in adyacencias[u]:
                    if v not in alcanzados:
                        alcanzados.add(v)
                        cola.append(v)
            assert alcanzados == grupo
    return len(grupos), sum(map(len, salientes.values()))


def trenza(k, medio):
    c, t = 3 * k, 4 * k
    inicial = (2 * k - 1, k, 0)
    a, b, z = inicial
    montos = []
    for _ in range(3):
        r = (a - b) % c
        cima = r
        while cima < medio:
            cima += c
        fila = z
        while fila <= b:
            fila += c
        assert b + cima <= fila + t
        montos += [r, (a - z) % c]
        a, b, z = b, z, a
    assert inicial == (a, b, z)
    assert montos == [k-1, 2*k-1, k, 2*k+1, k+1, 2*k]


if __name__ == '__main__':
    sistemas = arcos = rango = 0
    for c in range(2, 25):
        for k in range(3, c + 3):
            m, r = grafo(c, c + k)
            sistemas += 1
            arcos += m
            rango += r
    print('DMAS1 sistemas', sistemas, 'arcos', arcos, 'rango previo', rango)
    pruebas = 0
    for k in range(4, 101, 2):
        for medio in range(3 * k + 2, 4 * k):
            trenza(k, medio)
            pruebas += 1
    print('DMAS1 trenzas adicionales', pruebas)
    sistemas = arcos = clases = estados = 0
    for c in range(2, 17):
        for k in range(2, c + 2):
            s, m = fases(c, c + k)
            sistemas += 1
            arcos += m
            clases += s
            estados += c ** 3
    print('DMAS2 sistemas', sistemas, 'estados', estados,
          'arcos', arcos, 'clases', clases)
