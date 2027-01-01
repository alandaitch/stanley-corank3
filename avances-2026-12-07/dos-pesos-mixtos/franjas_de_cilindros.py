"""FRCIX1 y FRCIX2. Comparación de todos los resultados. Python 3.12."""

from collections import defaultdict
from functools import cache
from itertools import product


def particiones(n, m):
    if n == 0:
        yield ()
    for v in range(min(n, m), 0, -1):
        for r in particiones(n - v, v):
            yield (v,) + r


def capas(d):
    return [(i, j, d - i - j) for i in range(d + 1) for j in range(d - i + 1)]


def ideal(t):
    return {
        (x, y, z)
        for a, b, c in t
        for x in range(a + 1) for y in range(b + 1) for z in range(c + 1)
    }


def punto(i, q, a):
    return q[:i] + (a,) + q[i:]


def plano(i, v):
    return v[:i] + v[i + 1:]


def inventario(g):
    n = sum(g)
    return tuple(sum(l >= n - v for v in g) for l in range(n))


def franjas(n, b, beta):
    """Conservar todos los sufijos para comparar, sin reclamar el costo de decisión."""

    def cerrar(i, y, p, h):
        # Última fila de la base transversal al eje i.
        if not y:
            return True
        for z in range(p):
            r = beta[i][y - 1, z]
            if y - 1 + z + r == n - 2:
                continue
            if z + 1 < p and beta[i][y - 1, z + 1] == r:
                continue
            if z >= h or beta[i][y, z] != r:
                return False
        return True

    @cache
    def resolver(v, ult, sup, inf, saldo):
        k = sum(v)
        if k == n:
            if v != inf or beta[2][v]:
                return set()
            if not all(cerrar(i, v[1 - i], ult[i], 0) for i in range(2)):
                return set()
            return {(frozenset(),) * 3}
        resp = set()
        for i in range(2):
            def par(x, y):
                return (x, y) if i == 0 else (y, x)

            def altura(x, y):
                return beta[2][par(x, y)]

            x, y = v[::1 - 2 * i]
            X, Y = sup[::1 - 2 * i]
            L, M = inf[::1 - 2 * i]
            for j in range(L - x, X - x + 1):
                a = x + j
                if (M > y and not j) or (j and y == Y):
                    continue
                A, B = a, max(y + 1, Y)
                l, m = x, max(y + 1, M)
                for u in range(x, a):
                    r = altura(u, y)
                    if u + y + r == n - 2:
                        continue
                    if u + 1 < a and altura(u + 1, y) == r:
                        continue
                    if altura(u, y + 1) != r:
                        break
                    l = u + 1
                else:
                    if (l > x and B == y + 1) or (m > y + 1 and A == x):
                        continue
                    for h in range(min(ult) + 1):
                        fin = k + j + h
                        if fin >= n or not saldo[fin]:
                            continue
                        if h < altura(a, y) or (a and h > altura(a - 1, y)):
                            continue
                        if not cerrar(i, y, ult[i], h):
                            continue
                        resto = list(saldo)
                        resto[fin] -= 1
                        sig = resolver(par(x, y + 1), par(h, ult[1 - i]), par(A, B),
                                       par(l, m), tuple(resto))
                        for r in sig:
                            bases = list(r)
                            bases[i] |= frozenset((y, z) for z in range(h))
                            bases[2] |= frozenset(par(u, y) for u in range(x, a))
                            resp.add(tuple(bases))
        return resp

    sol = resolver((0, 0), (n, n), (n, n), (0, 0), b)
    estados = resolver.cache_info().currsize
    resolver.cache_clear()
    return sol, estados


def bases_posibles(n):
    def filas(x, c, s):
        yield s
        for h in range(1, min(c, n - 1 - x) + 1):
            yield from filas(x + 1, h, s | frozenset((x, a) for a in range(h)))

    yield from filas(0, n, frozenset())


def catalogo(n, perfiles):
    # Número de puntos por grado en la unión de los cilindros.
    lista = list(bases_posibles(n))
    objetivos = {}
    for b in perfiles:
        r = [l + 1 - sum(b[:l + 1]) for l in range(n - 1)]
        objetivos[tuple(sum(r[:l + 1]) for l in range(n - 1))] = b
    assert len(objetivos) == len(perfiles)
    areas = {a[-1] for a in objetivos}
    mascaras = {}
    for i in range(3):
        for base in lista:
            mascaras[i, base] = tuple(
                sum(1 << u for u, v in enumerate(capas(l)) if plano(i, v) in base)
                for l in range(n - 1)
            )
    res = defaultdict(list)
    for c in product(lista, repeat=3):
        area = sum(map(len, c))
        if area not in areas:
            continue
        ms = zip(*(mascaras[i, c[i]] for i in range(3)))
        datos = tuple((x | y | z).bit_count() for x, y, z in ms)
        if datos in objetivos and datos[-1] == area:
            res[objetivos[datos]].append(c)
    return res


def directo(n, t, g, c, beta):
    if not all(any(plano(i, v) in c[i] for i in range(3)) for v in t):
        return False
    nuevos = {punto(i, q, beta[i][q]) for i in range(3) for q in c[i]}
    if len(nuevos) != sum(map(len, c)):
        return False
    return g | nuevos == ideal(v for v in nuevos if sum(v) == n - 2)


def verificar(n):
    perfiles = [inventario(g) for g in particiones(n, n - 1)]
    cat = catalogo(n, perfiles)
    cima = capas(n - 3)
    casos = positivas = total = estados = 0
    for mascara in range(1, 1 << len(cima)):
        t = [v for p, v in enumerate(cima) if mascara >> p & 1]
        g = ideal(t)
        beta = [defaultdict(int) for _ in range(3)]
        for i in range(3):
            for v in g:
                beta[i][plano(i, v)] += 1
        for b in perfiles:
            sol, e = franjas(n, b, beta)
            esperado = {c for c in cat[b] if directo(n, t, g, c, beta)}
            assert sol == esperado, (n, t, b, sol ^ esperado)
            casos += 1
            positivas += bool(sol)
            total += len(sol)
            estados += e
    print(n, casos, positivas, total, estados)


if __name__ == "__main__":
    print("Masa, pedidos, pedidos con solución, ternas válidas y estados")
    for n in (3, 4, 5):
        verificar(n)
