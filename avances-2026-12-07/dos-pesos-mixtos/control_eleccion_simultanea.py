"""Decida sectores y relleno simultáneamente. Contraste con enumeración directa."""
from collections import Counter
from functools import cache
from itertools import combinations, product, permutations


@cache
def capa(j):
    return tuple((x, y, j - x - y) for x in range(j + 1)
                 for y in range(j + 1 - x))


@cache
def puntos(L):
    return sum((capa(j) for j in range(L + 1)), ())


def paso(t, i, k=1):
    return tuple(x + k * (i == j) for j, x in enumerate(t))


def debajo(v, b):
    return all(x <= y for x, y in zip(v, b))


@cache
def caja(t):
    return frozenset(product(*(range(x + 1) for x in t)))


def cerrar(T):
    return frozenset().union(*(caja(t) for t in T))


@cache
def cara(b, i, L):
    return tuple(t for t in puntos(L) if t[i] == b[i] and debajo(t, b))


def resolver(G, masas, fuerte=False, palabra=None):
    L = sum(masas) - 2
    M = L + 2 - max(masas)
    metas = tuple(sum(max(0, l - 1 - L + a) for a in masas)
                  for l in range(M, L + 1))
    ejes = range(3)

    def transicion(b, ultimas, etiquetas, unos, cuentas, i):
        j, k = (r for r in ejes if r != i)
        b1 = paso(b, i)
        anterior = ultimas[i]
        nuevos = cara(b1, i, L)
        s = dict(etiquetas)

        def presente(v):
            eje = s[v]
            t = paso(v, eje, -1)
            if v[eje] and s[t] == eje:
                return t in G
            return sum(v) < M or v in unos

        def opciones(v):
            t = paso(v, i, -1)
            imagen = v[i] and debajo(t, anterior)
            if imagen:
                return {t in G}, False
            if sum(v) < M:
                return {True}, True
            permite = {True} if v in G else {False, True}
            if v[i]:
                assert s[t] != i
                if not presente(t):
                    permite.discard(True)
                elif not fuerte and t not in G:
                    r = 3 - s[t] - i
                    if t[r] < b[r] and not presente(paso(t, r)):
                        permite.discard(False)
            return permite, True

        tramos = [[] for _ in range(max(0, b[j] + 1))]
        fijos = set()
        libres = set()
        interseccion = set()
        verificar = set()
        complemento = set()
        for v in nuevos:
            modos, en_y = opciones(v)
            if en_y:
                complemento.add(v)
                if sum(v) >= M and (v[j] == b[j] or v[k] == b[k]):
                    interseccion.add(v)
            pendiente = v[j] == b[j] or v[k] == b[k]
            if pendiente and sum(v) + 1 < M:
                modos.discard(False)
            if v not in G and sum(v) < L and (fuerte or not pendiente):
                verificar.add(v)
            if not modos:
                return
            if modos == {True}:
                fijos.add(v)
            if len(modos) == 2:
                libres.add(v)
            tramos[v[j]].append(v)
        assert len(interseccion) <= 2 * len(metas)

        vacio = frozenset()
        estados = {(cuentas, vacio, vacio, vacio): vacio}
        for tramo in tramos:
            siguientes = {}
            elige = [v for v in tramo if v in libres]
            assert len(elige) <= len(metas)
            for bits in product((0, 1), repeat=len(elige)):
                col = frozenset([v for v in tramo if v in fijos]
                                + [v for v, x in zip(elige, bits) if x])
                if any(v[k] and paso(v, k, -1) not in col for v in col):
                    continue
                requiere = frozenset(paso(v, j) for v in col
                                     if v in verificar and paso(v, k) not in col)
                faltas = [0] * len(metas)
                for v in tramo:
                    if v in complemento and v not in col:
                        faltas[sum(v) - M] += 1
                for (tot, borde, prev, pide), guardado in estados.items():
                    if not pide <= col:
                        continue
                    if any(v[j] and paso(v, j, -1) not in prev for v in col):
                        continue
                    sig = tuple(map(int.__add__, tot, faltas))
                    if not debajo(sig, metas):
                        continue
                    z = borde | (col & interseccion)
                    siguientes[sig, z, col, requiere] = guardado | col
            estados = siguientes
            if not estados:
                return
        for (tot, borde, prev, pide), guardado in estados.items():
            if not pide:
                yield tot, borde, guardado

    @cache
    def recorrer(b, ultimas, etiquetas, unos, cuentas):
        if min(b) == L:
            if cuentas == metas:
                return (), frozenset()
            return None
        s = dict(etiquetas)
        for i in ejes:
            if palabra is not None and i != palabra[sum(b) + 3]:
                continue
            if b[i] == L:
                continue
            b1 = paso(b, i)
            p = ultimas[:i] + (b1,) + ultimas[i + 1:]
            sig = {v: r for v, r in etiquetas if any(v[h] == b1[h] for h in ejes)}
            sig.update({v: i for v in cara(b1, i, L) if sum(v) >= M - 2})
            viejos = frozenset(v for v in unos if any(
                h != s[v] and v[h] == b1[h] for h in ejes))
            datos = tuple(sorted(sig.items()))
            for tot, borde, marcadas in transicion(b, ultimas, etiquetas, unos, cuentas, i):
                sol = recorrer(b1, p, datos, viejos | borde, tot)
                if sol is not None:
                    return (i,) + sol[0], marcadas | sol[1]
        return None

    sol = recorrer((-1,) * 3, (None,) * 3, (), frozenset(), (0,) * len(metas))
    recorrer.cache_clear()
    return sol


def signos(L, orden):
    indices = [[n for n, q in enumerate(orden) if q == i] for i in range(3)]
    return {t: max(range(3), key=lambda i: indices[i][t[i]]) for t in puntos(L)}


def todas(L):
    def palabras(b, orden):
        if min(b) < 0:
            resto = tuple(i for i in range(3) for _ in range(b[i] + 1))
            yield resto + orden
            return
        for i in range(3):
            yield from palabras(paso(b, i, -1), (i,) + orden)
    vistos = set()
    for orden in palabras((L,) * 3, ()):
        s = signos(L, orden)
        clave = tuple(s.values())
        if clave not in vistos:
            vistos.add(clave)
            yield orden, s


def subconjuntos(S):
    for n in range(1, len(S) + 1):
        for U in combinations(sorted(S), n):
            yield frozenset(U)


def particiones(n, a=1):
    if n == 0:
        yield ()
    for m in range(a, n + 1):
        for P in particiones(n - m, m):
            yield (m,) + P


def perfil(masas):
    E = set()
    for j in range(1, len(masas)):
        b = sum(masas[:j])
        E.update(product(range(b), range(sum(masas) - b)))
    return tuple(Counter(map(sum, E))[i] for i in range(sum(masas) - 1))


def directo(T, G, L, firmas):
    posibles = {}
    for s in firmas:
        mover = lambda t: paso(t, s[t])
        U = set(map(mover, T))
        Y = set(s) - set(map(mover, s))
        imagen = set(map(mover, G))
        for V in subconjuntos(Y.intersection(capa(L))):
            J = cerrar(U | V)
            if J - Y != imagen:
                continue
            hist = Counter(map(sum, J & Y))
            R = tuple(hist[l] for l in range(L + 1))
            if posibles.get(R, 0) == 2:
                continue
            J2 = cerrar(set(map(mover, U | V)))
            posibles[R] = 1 + int(set(map(mover, J)) <= J2)
    return posibles


def confirmar(sol, G, L, R, fuerte):
    orden, J = sol
    s = signos(L, orden)
    Y = set(s) - {paso(t, i) for t, i in s.items()}
    U = set(J).intersection(capa(L))
    assert cerrar(U) == J
    assert J - Y == {paso(t, s[t]) for t in G}
    assert tuple(len(J & Y & set(capa(l))) for l in range(L + 1)) == R
    if fuerte:
        for k in (1, 2):
            H = Counter(sum(v) + k + 1 for v in G)
            for j, a in enumerate(R):
                for u in range(k + 1):
                    H[j + u] += a
            Jk = cerrar({paso(t, s[t], k) for t in U})
            assert H == Counter(map(sum, Jk))


def control(d):
    L = d + 1
    elecciones = list(todas(L))
    firmas = [s for orden, s in elecciones]
    opciones = [(m, perfil(m)) for m in particiones(d + 3) if len(m) > 1]
    casos = list(subconjuntos(capa(d)))
    if d == 2:
        def canonico(T):
            return min(tuple(sorted(tuple(v[j] for j in p) for v in T))
                       for p in permutations(range(3)))
        casos = [T for T in casos if tuple(sorted(T)) == canonico(T)]
    cuentas = [0, 0, 0]
    fijas = [0, 0, 0]
    for T in casos:
        G = cerrar(T)
        exactos = directo(T, G, L, firmas)
        for m, R in opciones:
            esperado = exactos.get(R, 0)
            for fuerte in (False, True):
                sol = resolver(G, m, fuerte)
                assert (sol is not None) == (esperado >= 1 + fuerte), (d, T, m, fuerte)
                if sol is not None:
                    confirmar(sol, G, L, R, fuerte)
            cuentas[esperado] += 1
        paso_fijo = 1 if d < 2 else 50
        for orden, s in elecciones[::paso_fijo]:
            unicos = directo(T, G, L, [s])
            for m, R in opciones:
                esperado = unicos.get(R, 0)
                for fuerte in (False, True):
                    sol = resolver(G, m, fuerte, orden)
                    assert (sol is not None) == (esperado >= 1 + fuerte)
                    if sol is not None:
                        confirmar(sol, G, L, R, fuerte)
                fijas[esperado] += 1
    print('Grado', d, 'firmas', len(firmas), 'ideales', len(casos),
          'perfiles', len(opciones), 'ninguno, primero, ambos', *cuentas, 'fijas', *fijas)


if __name__ == '__main__':
    control(0)
    control(1)
    control(2)
