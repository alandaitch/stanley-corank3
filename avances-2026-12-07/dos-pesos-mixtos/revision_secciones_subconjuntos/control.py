"""Control independiente de Subconjuntos y tramos. Python 3.12."""
from collections import Counter
from itertools import combinations, product
from math import comb


def partes(A):
    for k in range(len(A)+1):
        yield from combinations(A, k)


def geometria(s):
    U = frozenset(range(s))
    pares = frozenset(frozenset(L) for L in combinations(U, 2))
    largas = [frozenset(L) for L in partes(U) if len(L) >= 3 and not {0, 1, 2} <= set(L)]

    def seguir(hechas, libres, pos):
        yield hechas+tuple(libres)
        for j in range(pos, len(largas)):
            cubre = frozenset(frozenset(L) for L in combinations(largas[j], 2))
            if cubre <= libres:
                yield from seguir(hechas+(largas[j],), libres-cubre, j+1)

    yield from seguir((), pares, 0)


def grupos(rectas, v):
    S = frozenset(range(v))
    return tuple(S & L for L in rectas if v in L and S & L)


def masa(a, U):
    return sum(a[p] for p in U)


def h_dual(a, rectas):
    n = sum(a)
    clases = [p for p, m in enumerate(a) for _ in range(m)]
    f = Counter()
    for vivos in partes(range(n)):
        if len(vivos) < 3:
            continue
        puntos = {clases[i] for i in vivos}
        if not any(puntos <= L for L in rectas):
            f[n-len(vivos)] += 1
    return tuple(sum(f[j]*(-1)**(i-j)*comb(n-3-j, i-j) for j in range(i+1)) for i in range(n-2))


def ventanas(fila, antes, b):
    return all(any(a <= x and q <= fin+b for x, q in fila) for a, fin in antes)


def verificar_fila(a, G, v, fila, antes):
    M = sum(a[:v])
    aumentada = ((0, 0),)+fila+((M, M),)
    huecos = []
    for (x0, q0), (x, q) in zip(aumentada, aumentada[1:]):
        assert x > x0 and q > q0 and x <= q
        huecos.append(q-x0)
    edades = [q-x for x, q in fila if q>x]
    assert sorted(huecos) == sorted(edades+[masa(a, g) for g in G])
    assert len(fila)-len(edades) == len(G)-1 > 0
    b = a[v-1]
    assert ventanas(fila, antes, b)
    assert all(x == q or (x, q-b) in antes for x, q in fila)


def transiciones(a, v, G, antes, contador):
    b = a[v-1]
    M = sum(a[:v])
    reales = [masa(a, U) for U in G]
    for heredar in partes(antes):
        contador['subselecciones'] += 1
        extensiones = tuple((x, q+b) for x, q in heredar)
        def rellenar(fila, i, masas):
            x0, q0 = fila[-1] if fila else (0, 0)
            if len(masas) == 1:
                if i == len(extensiones) and x0+masas[0] == M and ventanas(fila, antes, b):
                    yield fila
                return
            for j, m in enumerate(masas):
                if j and m == masas[j-1]:
                    continue
                q = x0+m
                if not q0 < q < M:
                    continue
                menos = masas[:j]+masas[j+1:]
                if i == len(extensiones) or q < extensiones[i][0]:
                    yield from rellenar(fila+((q, q),), i, menos)
                if i < len(extensiones):
                    x1, q1 = extensiones[i]
                    if q == q1 and x0 < x1:
                        yield from rellenar(fila+((x1, q1),), i+1, menos)

        for fila in rellenar((), 0, sorted(reales+[q-x for x, q in extensiones])):
            contador['transiciones'] += 1
            contador['dos o más'] += int(len(extensiones) >= 2)
            contador['herencia prolongada'] += int(any(x < q for x, q in heredar))
            yield fila


def comprobar_etiquetas(suma, v, fila, antes, G, viejos):
    p = v-1
    S = frozenset(range(v))
    H = next(g for g in G if p in g)
    actual = frozenset()
    principio = actual
    piezas = []
    especiales = []
    edades = []
    for x, q in list(fila)+[(None, None)]:
        X, Q = (suma[x], suma[q]) if x is not None else (S, S)
        assert X <= Q <= S and actual < Q
        piezas.append(Q-actual)
        if x != q or x is None:
            assert principio <= Q
            assert sum(map(len, piezas)) == len(Q-principio)
            assert frozenset().union(*piezas) == Q-principio
            especial, = [f for f in piezas if p in f]
            especiales.append(especial)
            assert all(g in G for g in piezas if p not in g)
            if x != q:
                assert p not in X and p in Q
                edades.append(Q-X)
                if all(a == b for a, b in antes):
                    assert all(not g & X or g <= X for g in viejos)
                    assert all(not g & X or g-{p} <= X for g in G)
            piezas = []
            principio = X
        actual = X
    assert Counter(especiales) == Counter([H]+edades)


def bajar(fila, L):
    puntos = sorted(set((x//L, q//L) for x, q in fila))
    return tuple((x, q) for x, q in puntos if not any(y >= x and r <= q and (y, r)!=(x, q)
                                                       for y, r in puntos))


def comparar_ideal(a, certificado, objetivo):
    n = sum(a)
    ideal = set()
    for v, fila in enumerate(certificado, 2):
        M = sum(a[:v])
        for x, q in fila:
            if x == q:
                ideal.update(product(range(n-M), range(x), range(M-x)))
    h = Counter(map(sum, ideal))
    assert tuple(h[j] for j in range(n-2)) == objetivo


def prueba(a, rectas, contador):
    s = len(a)
    L = sum(a)*2**s
    grandes = tuple(L*u+2**s-2**i for i, u in enumerate(a))
    suma = {masa(grandes, B): frozenset(B) for B in partes(range(s))}
    assert len(suma) == 2**s
    objetivo = h_dual(a, rectas)

    def barrer(arriba, abajo):
        v = 2+len(arriba)
        if v == s:
            contador['completos'] += 1
            contador['impuros'] += int(any(x < q for fila in arriba for x, q in fila))
            faltan = sum(map(len, arriba))-sum(map(len, abajo))
            contador['con pérdidas'] += int(faltan > 0)
            contador['pérdidas'] += faltan
            comparar_ideal(a, abajo, objetivo)
            return
        G = grupos(rectas, v)
        antes = arriba[-1] if arriba else ()
        for f in transiciones(grandes, v, G, antes, contador):
            verificar_fila(grandes, G, v, f, antes)
            comprobar_etiquetas(suma, v, f, antes, G, grupos(rectas, v-1))
            reducida = bajar(f, L)
            verificar_fila(a, G, v, reducida, abajo[-1] if abajo else ())
            barrer(arriba+(f,), abajo+(reducida,))

    barrer((), ())


if __name__ == '__main__':
    globales = Counter()
    for s in range(3, 6):
        c = Counter()
        for r in geometria(s):
            c['geometrías'] += 1
            for a in product((1, 2), repeat=s):
                prueba(a, r, c)
        print(s, 'puntos', dict(c))
        globales.update(c)
    print('total', dict(globales))
