"""FODX1–2. Python 3.10 o posterior, con aserciones, sin dependencias."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate, combinations, permutations
from operator import or_


def emparejamientos(A):
    if not A:
        yield ()
        return
    for j in A[1:]:
        B = tuple(x for x in A[1:] if x != j)
        for resto in emparejamientos(B):
            yield ((A[0], j),)+resto


P = list(emparejamientos(tuple(range(8))))
assert P == sorted(set(P)) and len(P) == 105
pares = list(combinations(range(8), 2))
U = [sum(1 << pares.index(e) for e in M) for M in P]
filas = [f for M in P for f in permutations(M)]
cortes = [tuple(accumulate([2**i+2**j for i, j in f], or_))[:-1] for f in filas]
inicio = [sum(1 << i for i, f in enumerate(filas) if t in f[-1]) for t in (0, 1)]
lleno = (1 << 24)-1


def familias(F=(), usados=0):
    if len(F) >= 5:
        yield F
    if len(F) < 7:
        for j in range(F[-1]+1 if F else 0, 105):
            if not usados & U[j]:
                yield from familias(F+(j,), usados | U[j])


def paso(a, b, fijo):
    if fijo is not None and (a ^ b) & (1 << fijo):
        return False
    for i in range(7):
        mask = (2 << i)-1
        if (b & mask).bit_count()-(a & mask).bit_count() not in (0, 1):
            return False
    return True


def arcos(fijo):
    # Un entero usa 24 bits seguidos por emparejamiento de destino.
    ok = [sum(1 << b for b in range(256) if paso(a, b, fijo)) for a in range(256)]
    tabla = [[sum(1 << i for i, t in enumerate(cortes) if ok[a] >> t[r] & 1)
              for a in range(256)] for r in range(3)]
    return [tabla[0][a] & tabla[1][b] & tabla[2][c] for a, b, c in cortes]


def ejecutar(fijo):
    ar = arcos(fijo)

    @lru_cache(maxsize=240000)
    def pasar(j, bits, k):
        salida = 0
        while bits:
            b = bits & -bits
            bits -= b
            salida |= ar[24*j+b.bit_length()-1] >> (24*k)
        return salida & lleno

    @lru_cache(maxsize=450000)
    def ultimas(F, t):
        if len(F) == 1:
            return ((inicio[t] >> (24*F[0])) & lleno,)
        resultado = []
        for r, k in enumerate(F):
            resto = F[:r]+F[r+1:]
            bits = 0
            for j, h in zip(resto, ultimas(resto, t)):
                bits |= pasar(j, h, k)
            resultado.append(bits)
        return tuple(resultado)

    @lru_cache(maxsize=450000)
    def finales(F, t):
        return sum(1 << j for j, b in zip(F, ultimas(F, t)) if b)

    def ausentes(F):
        L = {i: 0 for i in F}
        n = len(F)
        for k in range(1, n//2+1):
            for X in combinations(F, k):
                Y = tuple(i for i in F if i not in X)
                # Una mitad y los dos inicios cubren también las particiones invertidas.
                for t in range(1 if 2*k == n else 2):
                    a = finales(X, t)
                    if not a:
                        continue
                    b = finales(Y, 1-t)
                    if not b:
                        continue
                    if fijo is not None:
                        return 0
                    for i in X:
                        if a >> i & 1:
                            L[i] |= b
                    for i in Y:
                        if b >> i & 1:
                            L[i] |= a
        return sum(not (L[i] >> j & 1) for i, j in combinations(F, 2))

    datos = Counter()
    fallos = []
    for F in familias():
        num = ausentes(F)
        datos[len(F), num] += 1
        if fijo is not None and num:
            fallos.append(F)
    for f in (ultimas, finales, pasar):
        f.cache_clear()
    if fijo is not None:
        print('Lugar fijo', fijo, 'fallos', fallos)
        assert all(len(F) == 7 for F in fallos)
    else:
        print('Centros, ausencias, familias')
        for (k, a), v in sorted(datos.items()):
            print(k, a, v)
        assert all(a <= 2 for k, a in datos)
    for k, n in zip(range(5, 8), (137592, 43680, 6240)):
        assert sum(v for (j, _), v in datos.items() if j == k) == n
    return set(fallos)


if __name__ == '__main__':
    ejecutar(None)
    F, G = ejecutar(0), ejecutar(7)
    assert not F & G
