"""Contraste la unicidad por cambio de monedas y la rigidez por balances completos."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product


def levantar(a):
    q = 2**len(a)
    L = sum(a)*q
    return tuple(L*w+q-2**p for p, w in enumerate(a))


def representaciones(a):
    """Cuente las soluciones no negativas, saturando cada cuenta en dos."""
    objetivo = sum(a)
    cuentas = [1] + [0]*objetivo
    for w in a:
        for v in range(w, objetivo+1):
            cuentas[v] = min(2, cuentas[v]+cuentas[v-w])
    return cuentas[objetivo]


def partes(S, minimo, maximo):
    for k in range(minimo, maximo+1):
        for p in combinations(sorted(S), k):
            yield frozenset(p)


@lru_cache(None)
def particiones(S):
    if not S:
        return ((),)
    p = min(S)
    return tuple((A,)+resto
                 for A in partes(S, 1, len(S)) if p in A
                 for resto in particiones(S-A))


def espacios(S):
    pares = frozenset(partes(S, 2, 2))
    largas = list(partes(S, 3, len(S)-1))

    def ampliar(inicio, libres, elegidas):
        yield tuple(libres)+elegidas
        for i in range(inicio, len(largas)):
            A = largas[i]
            usados = frozenset(partes(A, 2, 2))
            if usados <= libres:
                yield from ampliar(i+1, libres-usados, elegidas+(A,))
    yield from ampliar(0, pares, ())


def masa(a, I):
    return sum(a[p] for p in I)


def clave(datos):
    return tuple(sorted((m, k) for m, k in datos.items() if k))


def rectas(a, lineas):
    perfil = Counter(masa(a, L) for L in lineas)
    for p, x in enumerate(a):
        perfil[x] -= sum(p in L for L in lineas)-1
    return clave(perfil)


def filas(S, A):
    if S == A:
        yield ()
        return
    for P in partes(S-A, 1, len(S-A)):
        for resto in filas(S, A | P):
            for U in particiones(A):
                if len(U) >= 2:
                    yield ((P, U),)+resto


def perfil(a, A, lista):
    c = Counter({masa(a, A): 1})
    for P, U in lista:
        b = masa(a, P)
        c[b] -= len(U)-1
        for grupo in U:
            x = masa(a, grupo)
            c[x] -= 1
            c[x+b] += 1
    return clave(c)


def real(A, lista, lineas):
    assert any(A <= L for L in lineas)
    for P, U in lista:
        assert len(P) == 1
        rayos = {L & A for L in lineas if P <= L and L & A}
        assert rayos == set(U)
        A |= P


def comprobar_ventanas(a, lista):
    anterior = []
    for fila in lista:
        longitudes = [masa(a, grupo) for grupo in fila]
        cortes = [sum(longitudes[:j]) for j in range(1, len(fila))]
        total = sum(longitudes)
        esquinas = [(x-1, total-x-1) for x in cortes]
        for x, y in anterior:
            if not any(u>=x and v>=y for u, v in esquinas):
                return False
        anterior = esquinas
    return True


def ensayo(a):
    S = frozenset(range(len(a)))
    b = levantar(a)
    assert representaciones(b) == 1
    metas = {rectas(b, L): L for L in espacios(S)}
    datos = Counter()
    datos['espacios'] = len(metas)
    for A in partes(S, 2, len(S)-1):
        for lista in filas(S, A):
            datos['listas'] += 1
            valor = perfil(b, A, lista)
            if valor not in metas:
                continue
            datos['balances'] += 1
            real(A, lista, metas[valor])
            assert perfil(a, A, lista) == rectas(a, metas[valor])
            for orden in product(*(permutations(U) for P, U in lista)):
                datos['órdenes'] += 1
                if comprobar_ventanas(b, orden):
                    datos['ventanas levantadas'] += 1
                    assert comprobar_ventanas(a, orden)
    print('Pesos', a, dict(datos))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    casos = 0
    for s in range(3, 7):
        for a in combinations_with_replacement(range(1, 5), s):
            assert representaciones(levantar(a)) == 1
            casos += 1
    print('Levantamientos con representación única', casos)
    for s in range(3, 6):
        ensayo((1, 3, 2, 2, 1)[:s])
