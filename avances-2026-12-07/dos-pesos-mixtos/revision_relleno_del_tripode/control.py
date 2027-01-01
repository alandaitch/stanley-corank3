"""Compare divisibilidad, componentes y perfiles sin usar el algoritmo del autor."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from random import Random


def signos(L):
    """Enumere palabras. Conserve etiquetas y centro."""
    actual = {}
    resultado = {}
    def avanzar(b, cola):
        if min(b) < 0:
            resto = sorted(i for i in range(3) for _ in range(b[i] + 1))
            ultimo = (cola + resto)[-L:]
            centro = tuple(ultimo.count(i) for i in range(3))
            llave = (tuple(actual[v] for v in puntos(L)), centro)
            resultado[llave] = dict(actual), centro
            return
        for i in range(3):
            cara = [v for v in puntos(L) if v[i] == b[i] and divide(v, b)]
            actual.update(dict.fromkeys(cara, i))
            avanzar(suma(b, i, -1), cola + [i])
            for v in cara:
                del actual[v]
    avanzar((L,) * 3, [])
    return list(resultado.values())


def muestreo(L, rng):
    for _ in range(40):
        orden = [i for i in range(3) for _ in range(L + 1)]
        rng.shuffle(orden)
        centro = tuple(orden[:L].count(i) for i in range(3))
        barras = [[j for j, x in enumerate(orden) if x == i] for i in range(3)]
        s = {v: max(range(3), key=lambda i: barras[i][v[i]]) for v in puntos(L)}
        yield s, centro


@cache
def capa(j):
    return tuple((x, y, j - x - y) for x in range(j + 1)
                 for y in range(j + 1 - x))


@cache
def puntos(L):
    return sum((capa(l) for l in range(L + 1)), ())


def suma(v, i, a=1):
    return tuple(x + a * (i == j) for j, x in enumerate(v))


def divide(v, u):
    return all(x <= y for x, y in zip(v, u))


@cache
def caja(v):
    return frozenset(product(*(range(x + 1) for x in v)))


def divisores(T):
    return set().union(*(caja(v) for v in T))


def subconjuntos(A):
    for j in range(1, len(A) + 1):
        for B in combinations(sorted(A), j):
            yield frozenset(B)


def particiones(D, minimo=1):
    if not D:
        yield ()
    for a in range(minimo, D + 1):
        for resto in particiones(D - a, a):
            yield (a,) + resto


def perfiles(D):
    res = {}
    for masas in particiones(D):
        if len(masas) < 2:
            continue
        esc = set()
        for j in range(1, len(masas)):
            b = sum(masas[:j])
            esc.update(product(range(b), range(D - b)))
        hist = Counter(map(sum, esc))
        dif = tuple(i + 1 - hist[i] for i in range(D - 1))
        assert dif not in res
        res[dif] = masas
    return res


def separado(V, aristas, vertices):
    libres = set(vertices - V)
    trozos = []
    while libres:
        cola = {libres.pop()}
        zona = set()
        while cola:
            v = cola.pop()
            zona.add(v)
            for u in aristas[v] & libres:
                libres.remove(u)
                cola.add(u)
        trozos.append(zona)
    return trozos


def datos_orden(L, s, b):
    psi = {t: suma(t, i) for t, i in s.items()}
    Y = set(s) - set(psi.values())
    U = Y.intersection(capa(L))
    assert b in U and len(U) == L + 1
    I = {t: {v for v in U if divide(t, v)} for t in Y}
    aristas = {v: set() for v in U}
    for t in Y.intersection(capa(L - 1)):
        u, v = I[t]
        aristas[u].add(v)
        aristas[v].add(u)
    assert len(separado(set(), aristas, U)) == 1
    for t in Y:
        assert len(I[t]) == L - sum(t) + 1
        assert len(separado(U - I[t], aristas, U)) == 1
    sub = [(V, separado(V, aristas, U)) for V in subconjuntos(U)]
    return psi, Y, U, I, aristas, sub


def reglas(s, b, datos, G, F, fuerte):
    psi, Y, U, I, aristas, _ = datos
    obstaculos = {u for u in U if any(divide(psi[t], u) for t in F)}
    heredados = {psi[t] for t in G}
    pedidos, limites, separados = [], [], []
    for v in F:
        if v not in Y and v not in heredados:
            continue
        pos = {suma(v, i) for i in range(3) if i != s[v]}
        if fuerte:
            pos = {u for u in pos if s[u] == s[v]}
        if v in Y:
            if len(pos) == 2:
                continue
            if not pos:
                obstaculos |= I[v]
                continue
            u = next(iter(pos))
            z, = I[v] - I[u]
            limites.append((I[u], z))
        elif not pos.intersection(heredados):
            union = set().union(*(I[u] for u in pos.intersection(Y)))
            if not union:
                return None
            if len(separado(U - union, aristas, U)) == 1:
                pedidos.append(union)
            else:
                assert len(union) == 2 and union <= aristas[b]
                separados.append(union)
    return obstaculos, pedidos, limites, separados


def valido(S, V, condicion):
    if condicion is None:
        return False
    no, toca, vecinos, especial = condicion
    if no & V or not all(B & V for B in especial):
        return False
    for zona in S:
        if any(B <= zona for B in toca):
            return False
        if any(B <= zona and v not in zona for B, v in vecinos):
            return False
    return True


def directo(L, s, datos, G, T, V, tabla):
    psi, Y, U, I, aristas, _ = datos
    caras = {psi[t] for t in T} | V
    J = divisores(caras)
    if J - Y != {psi[t] for t in G}:
        return 0
    dif = tuple(len(Y.intersection(capa(j)) - J) for j in range(L + 1))
    if dif not in tabla:
        return 0
    validos = []
    for k in (1, 2):
        movido = divisores({suma(t, s[t], k) for t in caras})
        hist = Counter(sum(t) + k + 1 for t in G)
        for j, f in enumerate(dif):
            for a in range(k + 1):
                hist[j + a] += j + 1 - f
        validos.append(hist == Counter(map(sum, movido)))
    assert validos[0] == validos[1]
    return 1 + int(validos[0])


def prueba(d, rng):
    L = d + 1
    tabla = perfiles(d + 3)
    cuenta = Counter()
    impuros = dos_brazos = 0
    palabras = signos(L) if d <= 2 else list(muestreo(L, rng))
    for s, b in palabras:
        datos = datos_orden(L, s, b)
        psi, Y, U, I, aristas, sub = datos
        if d <= 2:
            todas = subconjuntos(capa(d))
        else:
            todas = [rng.sample(capa(d), rng.randint(1, len(capa(d)))) for _ in range(6)]
        for T in todas:
            G = divisores(T)
            F = set(puntos(d)) - G
            cond = [reglas(s, b, datos, G, F, f) for f in (False, True)]
            dos_brazos += int(any(a and a[-1] for a in cond))
            for V, S in sub:
                costos = [0] * (L + 1)
                for zona in S:
                    for v in Y - G:
                        if I[v] <= zona:
                            costos[sum(v)] += 1
                posibilidad = tuple(costos) in tabla
                respuestas = tuple(posibilidad and valido(S, V, a) for a in cond)
                exacto = directo(L, s, datos, G, T, V, tabla)
                assert respuestas == (exacto >= 1, exacto == 2)
                cuenta[exacto] += 1
                if exacto and any(not I[v] & V for v in Y & G):
                    impuros += 1
    print('grado', d, 'etiquetas', len(palabras), 'pruebas', cuenta.total(),
          'ninguno', cuenta[0], 'solo uno', cuenta[1], 'ambos', cuenta[2],
          'impuros', impuros, 'datos con par separado', dos_brazos)


if __name__ == '__main__':
    rng = Random(82)
    for d in range(6):
        prueba(d, rng)
