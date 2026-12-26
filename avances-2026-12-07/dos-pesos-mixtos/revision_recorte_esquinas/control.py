"""Control autónomo del recorte por esquinas. Ejecutar con aserciones."""
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations

assert __debug__


def caja(x, y, u, v):
    return frozenset((i, j) for i in range(x, u) for j in range(y, v))


def particiones(D):
    if not D:
        yield ()
        return
    x, y = min(D)
    for i, j in sorted(D):
        if i < x or j < y:
            continue
        C = caja(x, y, i + 1, j + 1)
        if C <= D:
            for resto in particiones(D - C):
                yield ((x, y, i + 1, j + 1, C),) + resto


def ideal(D):
    return all((x == 0 or (x - 1, y) in D) and
               (y == 0 or (x, y - 1) in D) for x, y in D)


def evaluar(D, piezas):
    et = {p: u + v for _, _, u, v, C in piezas for p in C}
    assert et.keys() == D
    monotono = all(et[x, y] <= et[u, v] for x, y in D for u, v in D
                   if x <= u and y <= v)

    @cache
    def cortes(actual):
        if not actual:
            return 1
        maximo = 2 + max(x + y for x, y in actual)
        caminos = 0
        for x, y, u, v, C in piezas:
            if u + v != maximo or not C <= actual:
                continue
            # Exposición por los dos vecinos posibles de las esquinas.
            expuesto = (x, v) not in actual and (u, y) not in actual
            assert expuesto == ideal(actual - C)
            if expuesto:
                n = cortes(actual - C)
                if monotono:
                    assert n > 0
                caminos += n
        return caminos

    numero = cortes(D)
    cortes.cache_clear()
    assert monotono == (numero > 0)
    return numero


def tableros():
    total = mono = multiples = caminos = casos = 0
    for alturas in combinations_with_replacement(range(5), 4):
        if sum(alturas) > 11:
            continue
        D = frozenset((x, y) for x, a in enumerate(reversed(alturas))
                      for y in range(a))
        assert ideal(D)
        casos += 1
        for piezas in particiones(D):
            total += 1
            n = evaluar(D, piezas)
            mono += n > 0
            multiples += n > 1
            caminos += n
    print('Tableros, recubrimientos, monótonos, múltiples, secuencias')
    print(casos, total, mono, multiples, caminos)


def indivisibles(lineas, a):
    I = range(len(a))
    recta = {(i, j): L for L in lineas for i, j in combinations(L, 2)}
    assert len(recta) == len(I) * (len(I) - 1) // 2

    @cache
    def terminar(pend):
        if not any(pend):
            return True
        niveles = sorted(set(pend), key=len, reverse=True)
        assert niveles[-1] == frozenset()
        esquinas = []
        x = 0
        for S, T in zip(niveles, niveles[1:]):
            assert S > T
            A = {i for i in I if pend[i] == S}
            x += sum(a[i] for i in A)
            esquinas.append((x + sum(a[i] for i in S), A, S - T))
        tope = max(k for k, _, _ in esquinas)
        for k, A, B in esquinas:
            if k != tope:
                continue
            for i in sorted(A):
                for j in sorted(B):
                    L = recta[i, j]
                    r = L.index(i)
                    if L[r + 1] != j:
                        continue
                    P = {p for p in L[:r + 1] if i not in pend[p]}
                    Q = {q for q in L[r + 1:] if q not in pend[j]}
                    if P <= A and Q <= B:
                        sig = tuple(S - Q if p in P else S
                                    for p, S in enumerate(pend))
                        if terminar(sig):
                            return True
        return False

    resultado = terminar(tuple(frozenset(range(i + 1, len(a))) for i in I))
    terminar.cache_clear()
    return resultado


def fano():
    I = range(7)
    lineas = [t for t in combinations(I, 3)
              if ((t[0] + 1) ^ (t[1] + 1) ^ (t[2] + 1)) == 0]
    ordenes = {tuple(sorted(tuple(sorted(g[x] for x in L)) for L in lineas))
               for g in permutations(I)}
    print('Fano. Pesos por posición, sistemas, sistemas con éxito')
    for a in [(1,) * 7, tuple(2**i for i in I)]:
        print(a, len(ordenes),
              sum(indivisibles(L, a) for L in sorted(ordenes)))


if __name__ == '__main__':
    tableros()
    fano()
