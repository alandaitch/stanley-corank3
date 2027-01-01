"""Controles independientes de Dos pilas de saltos. Python 3."""
from collections import Counter
from itertools import combinations_with_replacement

datos = Counter()


def phi(n, saltos):
    hist = Counter(saltos)
    out = [n-1]
    for j in range(n-1, 0, -1):
        out.append(out[-1] - 1 + hist[j])
    return tuple(reversed(out))


def estabilizar(n, estado, saltos):
    fichas = Counter(estado)
    fichas.update(saltos)
    # Elija siempre el mayor sitio inestable, sin utilizar la fórmula de huecos.
    while max(fichas.values()) >= 2:
        a = max(x for x in fichas if fichas[x] >= 2)
        assert 1 <= a < n-1
        fichas[a] -= 2
        if a > 1:
            fichas[a-1] += 1
        fichas[a+1] += 1
        datos['disparos'] += 1
    return tuple(sorted(fichas.elements()))


def insertar(n, estado, grupos):
    columnas = tuple(sorted(j for k in grupos for j in range(k)))
    saltos = tuple(sum(v >= i for v in columnas) for i in range(1, grupos[0]))
    por_huecos = set(estado)
    usados = set()
    for a in saltos:
        l = max(x for x in range(a+1) if x not in estado)
        r = min(x for x in range(a, n) if x not in estado)
        intervalo = set(range(l, r+1))
        assert intervalo.isdisjoint(usados)
        usados |= intervalo
        if l < r:
            por_huecos.remove(l+r-a)
        por_huecos.add(r)
        if l:
            por_huecos.add(l)
    final = estabilizar(n, estado, saltos)
    assert tuple(sorted(por_huecos)) == final
    nuevo = sorted(b-a for a, b in zip(phi(n, estado), phi(n, final)))
    assert tuple(nuevo) == columnas and sum(estado)+sum(saltos) == sum(final)
    datos['inserciones'] += 1
    return saltos, final


def particiones(n, mayor):
    if not n:
        yield ()
    for j in range(1, min(n, mayor)+1):
        for p in particiones(n-j, j):
            yield (j,) + p


def listas(n):
    columnas = [g for g in particiones(n, n) if g[0] >= 3]

    def agregar(A, S, costo):
        yield A, S, costo
        for g in columnas:
            h = g[0]-1
            if sum(x >= h for x in g) <= len(A):
                continue
            a, s = insertar(n, S, g)
            yield from agregar(A + a, s, costo + h + 1)

    yield from agregar((), (), 0)


def unir(n, izq, der):
    a, s, v = izq
    b, t, u = der
    w = sum(a+b)
    inicio = phi(n, a+b)
    if min(inicio)*n < 2*w or max(inicio) >= n:
        assert v+u > n
        return False
    fin = phi(n, s+t)
    assert min(fin) >= min(inicio) and max(fin) <= max(inicio)
    filas = [n-1-x for x in fin]
    total = n*(n-1)//2 - w
    assert total == sum(filas) and min(filas) >= 0
    # Se acota el prefijo de toda elección posible de cargas binarias.
    for i in range(1, max(filas)+1):
        assert sum(min(i, x) for x in filas) >= min(total, i*(n//2))
    datos['con (2)' if v+u <= n else 'solo (3)'] += 1
    return True


def extremal(n):
    # Una posición por cada valor posible de x, permitiendo dejarla vacía.
    for j in range(n):
        sup = j
        minimo = n*j
        for x in range(1, (n-1)//2 + 1):
            opciones = range(1, min(x, n-2*x) + 1)
            sup += max((y > j) + (x+y > j) for y in opciones)
            perdida = max(2*(x+2*y) - n*((y > j) + (x+y > j)) for y in opciones)
            minimo -= max(perdida, 0)
        assert minimo >= 0 and sup <= n-1
        datos['extremos de (3)'] += 1

    for mayor in (False, True):
        pilas = [((), (), 0), ((), (), 0)]
        for x in range(1, (n-1)//2 + 1):
            y = min(x, n-2*x) if mayor else 1
            g = (3,)*y + (2,)*(x-y) + (1,)*(n-2*x-y)
            a, s, u = pilas[x % 2]
            b, t = insertar(n, s, g)
            pilas[x % 2] = (a+b, t, u+3)
        assert unir(n, *pilas)


if __name__ == '__main__':
    for n in range(3, 13):
        ls = list(listas(n))
        ok = sum(unir(n, *par) for par in combinations_with_replacement(ls, 2))
        print(n, 'listas', len(ls), 'pares válidos', ok)
    for n in range(3, 81):
        extremal(n)
    for k, v in sorted(datos.items()):
        print(k, v)
    print('OK')
