"""Comprobaciones ilustrativas de Huecos binarios y una recta larga."""

from collections import Counter
from itertools import accumulate, combinations, product
from math import comb


def estado(x):
    return x[0] == 0 and all(b-a in (0, 1) for a, b in zip(x, x[1:]))


def verificar(tabla, n):
    x = [0]*n
    for _, v in tabla:
        assert len(v) == n and min(v) >= 0
        x = [a+b for a, b in zip(x, v)]
        assert estado(x)
    assert x == list(range(n))


def rellenar(n, especiales, baja=False):
    """En baja la última fila se incorpora al final."""
    N = n-int(baja)
    x = list(range(N))
    tabla = []

    def entre(u, v):
        z = max(b-a for a, b in zip(u, v))
        for j in range(z, 0, -1):
            col = [int(b-a >= j) for a, b in zip(u, v)]
            if baja:
                col.append(col[-1])
            tabla.append((None, col))

    for base, Y in especiales[::-1]:
        assert estado(Y[:N])
        p = list(accumulate((x[r]-Y[r] for r in range(N-1, -1, -1)), min))[::-1]
        assert estado(p)
        q = [a+b for a, b in zip(p, Y)]
        assert estado(q)
        assert all(a <= b for a, b in zip(q, x))
        entre(q, x)
        tabla.append((base, Y))
        x = p
    entre([0]*N, x)
    tabla.reverse()
    assert len(tabla)-len(especiales) <= N-1-especiales[-1][1][N-1]
    verificar(tabla, n)
    return tabla


def seccion_dos():
    for n in range(2, 8):
        todos = [list(accumulate(a, initial=0)) for a in product(range(2), repeat=n-1)]
        casos = estrechos = 0
        for Y in product(todos, repeat=3):
            if all(sum(v) <= r for r, v in enumerate(zip(*Y))):
                tabla = rellenar(n, list(enumerate(Y)))
                casos += 1
                estrechos += len(tabla)-3 == n-1-Y[-1][-1]
        print('estados', n, 'admisibles', casos, 'ancho exacto', estrechos)


def columna(n, alturas, final=False):
    x = sorted(v for h in alturas for v in range(1, h+1))
    x = [0]*(n-len(x))+x
    assert len(x) == n and estado(x)
    if final:
        x.remove(x[-1]-1)
        x.append(max(x)-1)
    return x


def seccion_tres():
    cuentas = Counter()
    for n in range(5, 27):
        for h in product(range(1, n), repeat=3):
            if sum(h) not in (n-1, n) or sum(i == 1 for i in h) >= 2:
                continue
            # Triángulo sobre h[0]+h[1]+h[2] puntos, con un posible punto libre.
            v = iter(range(3, n))
            L = [{i, (i+1) % 3} | {next(v) for _ in range(hi-1)}
                 for i, hi in enumerate(h)]
            pares = set(combinations(range(n), 2))
            for x in L:
                pares.difference_update(combinations(sorted(x), 2))
            listas = [[i] for i in h]
            for a, b in sorted(pares):
                for i in range(3):
                    if a not in L[i] and b not in L[i]:
                        L[i].update((a, b))
                        listas[i].append(1)
                        break
            if sum(h) < n:
                tipo = 'suma n-1'
                especiales = [(i, columna(n, l)) for i, l in enumerate(listas)]
            elif min(h) == 1:
                tipo = 'una bajada'
                iz, de = (i for i in range(3) if h[i] >= 2)
                especiales = [(i, columna(n, listas[i], h[i] == 1))
                              for i in (iz, h.index(1), de)]
            else:
                tipo = 'dos bases iguales'
                z = len(listas[0])+len(listas[1])-2
                especiales = [(0, columna(n, h[:2])), (0, columna(n, [1]*z)),
                               (1, columna(n, listas[2]))]
            rellenar(n, especiales, tipo == 'una bajada')
            cuentas[tipo] += 1
    print('tres listas', dict(cuentas))


def repartir(tabla, marcadas):
    """Partición por un intervalo inicial en recorrido topológico."""
    libres = sorted((i for i, (b, _) in enumerate(tabla) if b is None),
                    key=lambda i: -sum(tabla[i][1]))
    x = [0]*len(tabla[0][1])
    cuota = {}
    for i in libres:
        z = min(marcadas, sum(tabla[i][1]))
        cuota[i] = z
        marcadas -= z
    assert marcadas == 0
    for i, (b, v) in enumerate(tabla):
        if b is not None or cuota[i] in (0, sum(v)):
            yield (b if b is not None else int(cuota[i] > 0)), v
        else:
            p = v[:]
            q = [0]*len(x)
            # Los sucesores en índices mayores se añaden primero si x no sube.
            orden = []
            r = 0
            while r < len(x):
                j = r
                while j+1 < len(x) and x[j+1] == x[j]:
                    j += 1
                orden.extend(i for i in range(j, r-1, -1) if v[i])
                r = j+1
            for r in orden[:cuota[i]]:
                q[r] = 1
                p[r] = 0
            yield 1, q
            yield 0, p
        x = [a+c for a, c in zip(x, v)]


def comprobar(t, n, m, color, datos, cuenta):
    """datos es la lista (altura, color) de las restantes no parejas y parejas marcadas."""
    K = n-t
    assert sum(h*(h-1) for h, _ in datos) <= t*(t-1)
    assert sum(h for h, c in datos if c) <= m*t
    X, Y = [[h for h, c in datos if c == e and (h > 1 or m <= 4)]
            for e in (color, 1-color)]
    X.sort(reverse=True)
    Y.sort(reverse=True)
    d = X.pop(0) if X else 0
    a, b = max(X, default=0), max(Y, default=0)
    u = t-a-b
    assert u >= -1 and (a == 0 or d <= u+3)
    R = sum(h*(h-1) for h in X[1:]+Y[1:])
    assert R <= 2*t*(2*u+3)
    especiales = []
    if u == -1:
        assert d == a <= 2 and b >= 2 and Y.count(b) == 1
        especiales = [(1-color, columna(n, Y)), (color, columna(n, [d]+X, True)),
                      (color, columna(n, [K-1]))]
        cuenta['bajada '+str(a)] += 1
    else:
        extra = 0
        for e, lista in ((color, X), (1-color, Y)):
            lote = []
            usados = 0
            for h in lista:
                if usados+h > n-2*t:
                    especiales.append((e, columna(n, lote)))
                    usados = 0
                    lote = []
                    extra += h
                lote.append(h)
                usados += h
            if lote:
                especiales.append((e, columna(n, lote)))
        assert extra <= u
        if extra:
            cuenta['varios lotes'] += 1
        especiales.append((color, columna(n, [K-1, d])))
    tabla = rellenar(n, especiales, u == -1)
    F = sum(sum(v) for b, v in tabla if b is None)
    assert len(tabla)-len(especiales) <= t
    marcadas = 0 if m <= 4 else sum(c for h, c in datos if h == 1)
    if m >= 5:
        assert F >= t*(K-t) and marcadas <= m*t
        assert 10*sum(e for e, _ in especiales) <= 20+m
    nueva = list(repartir(tabla, marcadas))
    if len(nueva) > len(tabla):
        cuenta['partida'] += 1
    verificar(nueva, n)
    J = Counter((e, v) for e, col in nueva for v in col if v)
    I = Counter((e, v) for h, e in datos+[(K-1, color)] for v in range(1, h+1))
    I[0, 1] += comb(n, 2)-sum(h*(h+1)//2 for h, _ in datos+[(K-1, color)])
    assert I == J and sum(e for e, _ in nueva) <= m
    cuenta['total'] += 1


def seccion_seis():
    c = Counter()
    for t in (*range(1, 14), 19, 24, 39, 58):
        for m, color in product((2, 4, 5, 11, 2*t+1), (0, 1)):
            n = 13*t
            # Una recta secundaria que usa los t puntos más una de Z.
            if t >= 2:
                for e in (0, 1):
                    comprobar(t, n, m, color, [(t, e)], c)
            # Ternas con todas las parejas de T y un punto de Z según la suma módulo t.
            # Las que tienen suma fija son una clase de coloreo de aristas, no un centro.
            for k in (0, min(t, m-color)):
                datos = [(2, int((i+j) % t < k)) for i, j in combinations(range(t), 2)]
                for i in range(m-color-k):
                    datos += [(1, 1)]*t
                comprobar(t, n, m, color, datos, c)
            if t >= 3:
                # Un conjunto de t-1 puntos y dos parejas por el punto restante.
                comprobar(t, n, m, color, [(t-1, 1-color), (2, color), (2, color)], c)
            if t >= 2 and m <= 4:
                comprobar(t, n, m, 1, [(t, 0), (1, 1), (1, 1)], c)
    print('recta larga', dict(c))


if __name__ == '__main__':
    seccion_dos()
    seccion_tres()
    seccion_seis()
