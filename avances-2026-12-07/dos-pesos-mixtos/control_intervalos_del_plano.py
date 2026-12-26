"""Control con caminos de cliques para el plano de trece puntos."""
from functools import cache
from itertools import combinations
from collections import Counter


def partes(x):
    y = x
    while True:
        yield y
        if y == 0:
            return
        y = (y - 1) & x


def plano():
    lineas = [sum(1 << ((i + d) % 13) for d in (0, 1, 3, 9))
              for i in range(13)]
    for i, j in combinations(range(13), 2):
        assert sum((L >> i) & (L >> j) & 1 for L in lineas) == 1
    return lineas


def prefijos(baja):
    # Un bit por punto. Se fija la primera recta.
    lineas = [L & ~baja for L in plano()]
    todo = ((1 << 13) - 1) ^ baja
    inf = lineas[0]
    afin = todo ^ inf
    g = 2 - baja.bit_count()
    cuenta = Counter()

    @cache
    def separar(C, izq, der):
        # C es el conjunto presente en un paso de vertical a horizontal.
        entra, sale = C & ~izq, C & ~der
        opciones = []
        for L in lineas:
            B = L & C
            if B.bit_count() < 2 or B & izq & der:
                continue
            for P in partes(sale & B):
                Q = B ^ P
                if not P or not Q or Q & ~entra:
                    continue
                nuevos = ()
                if (C ^ Q) & ~izq:
                    nuevos += (C ^ Q,)
                if (C ^ P) & ~der:
                    nuevos += (C ^ P,)
                opciones.append((P, Q, C ^ B, nuevos))
        return opciones

    def sirve(T, U):
        aumento = U.bit_count() - T.bit_count()
        return aumento >= g and 2 * aumento >= g * (T & ~U).bit_count()

    @cache
    def sigue(X):
        # U posibles del primer paso entre afines, sin que las pérdidas
        # de filas desde X hasta aquel paso hayan verificado (2).
        libres = set()
        for i, C in enumerate(X):
            izq = X[i - 1] if i else 0
            der = X[i + 1] if i + 1 < len(X) else 0
            for P, Q, T, nuevos in separar(C, izq, der):
                if X == (todo,) and P | Q != inf:
                    continue
                if P & afin and Q & afin:
                    assert (C & afin) == afin
                    cuenta['final'] += 1
                    libres.add(T)
                    continue
                cuenta['previo'] += 1
                Y = X[:i] + nuevos + X[i + 1:]
                es_fila = bool((P | Q) & afin)
                for U in sigue(Y):
                    if not es_fila or not sirve(T, U):
                        libres.add(U)
        return libres

    assert not sigue((todo,))
    return sigue.cache_info().currsize, cuenta['previo'], cuenta['final']


def columnas(a):
    # Cada fila de la lista tiene base x, techo x, base y, techo y.
    rect = []
    x = 0
    for i in range(12):
        y = 0
        for L in plano():
            if L & (1 << i):
                h = sum(a[j] for j in range(i+1, 12) if (L >> j) & 1)
                if h:
                    rect.append((x, x + a[i], y, y + h))
                    y += h
        assert y == sum(a[i+1:])
        x += a[i]
    # Rehacer con un único orden de direcciones.
    grupos = [L for L in plano() if L & 1]
    rect2 = []
    x = 0
    for i in range(12):
        y = 0
        for L in grupos:
            h = sum(a[j] for j in range(i+1, 12) if (L >> (j-i)) & 1)
            if h:
                rect2.append((x, x + a[i], y, y + h))
                y += h
        assert y == sum(a[i+1:])
        x += a[i]
    def medidas(lista):
        return Counter((x, b - x, d - y) for x, b, y, d in lista)
    assert medidas(rect) == medidas(rect2)
    contactos = 0
    for x, b, y, d in rect2:
        for u, e, v, f in rect2:
            if (b == u and max(y, v) < min(d, f)) or (
                    d == v and max(x, u) < min(b, e)):
                assert b + d <= e + f
                contactos += 1
    return len(rect2), contactos


if __name__ == '__main__':
    print('Primera recta {0,1,3,9}. Estados, pasos previos, pasos finales')
    for i in (None, 0, 2):
        print('Baja', i, prefijos(0 if i is None else 1 << i))
    pesos = [(1 << 16) - (1 << i) for i in range(12)]
    assert 2 * (max(pesos) - min(pesos)) < min(pesos)
    print('Masa, rectángulos y contactos', sum(pesos), columnas(pesos))
