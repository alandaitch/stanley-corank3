"""Reconstrucción desde trayectorias sin condición de máximo. Sin dependencias."""

from functools import cache
from itertools import combinations


def geometrias(n):
    posibles = [T for r in range(3, n) for T in combinations(range(n), r)]

    def ampliar(indice, libres, largas):
        yield tuple(sorted(libres)) + largas
        for j in range(indice, len(posibles)):
            L = posibles[j]
            pares = set(combinations(L, 2))
            if pares <= libres:
                yield from ampliar(j+1, libres-pares, largas+(L,))

    return ampliar(0, set(combinations(range(n), 2)), ())


@cache
def puntos(A):
    return tuple(i for i in range(A.bit_length()) if A & (1 << i))


def recortes(n, rectas):
    # Estado de la palabra por pares pendientes.
    # Un horizontal tiene como firma los verticales que están después.
    inicial = tuple((1 << n) - (2 << p) for p in range(n))
    indice = {e: L for L in rectas for e in combinations(L, 2)}

    @cache
    def generar(E):
        if not any(E):
            return {()}
        firmas = sorted(set(E), reverse=True)
        U = 0
        salidas = set()
        for V, resto in zip(firmas, firmas[1:]):
            T = sum(1 << i for i in range(n) if E[i] == V)
            U |= T
            for p in puntos(T):
                for q in puntos(V ^ resto):
                    L = indice[p, q]
                    P = sum(1 << k for k in L if not E[min(k,p)] & (1 << max(k,p)))
                    Q = sum(1 << k for k in L if not E[min(k,q)] & (1 << max(k,q)))
                    if P & ~T or Q & ~(V ^ resto):
                        continue
                    if p != min(puntos(P)) or q != min(puntos(Q)):
                        continue
                    assert max(puntos(P)) < min(puntos(Q))
                    assert not any(max(puntos(P)) < k < min(puntos(Q)) for k in L)
                    f = list(E)
                    for r in puntos(P):
                        f[r] ^= Q
                    for sucesor in generar(tuple(f)):
                        salidas.add(tuple(sorted(((P, Q, U, V),) + sucesor)))
        return salidas

    return generar(inicial)


def arcos(n, R):
    anteriores = set()
    for i in range(n):
        for k in (0, 1):
            lista = sorted((T for T in R if T[k] & (1 << i)),
                           key=lambda T: len(puntos(T[3-k])))
            vistos = 0
            for T in lista:
                bloque = T[1-k]
                assert not vistos & bloque
                vistos |= bloque
                assert vistos == T[3-k]
            anteriores.update(zip(lista, lista[1:]))
    return anteriores


def contactos(R, masa):
    M = [(masa[U-P], masa[V-Q], masa[U], masa[V]) for P, Q, U, V in R]
    for l, b, r, t in M:
        for x, y, u, v in M:
            if r+t <= u+v:
                continue
            if (r == x and max(b, y) < min(t, v)) or (t == y and max(l, x) < min(r, u)):
                return False
    return True


def verificar(n, R, edges, masa):
    # Reconstruya en las letras el orden conjunto de etiquetas.
    valor = {r: masa[r[2]] + masa[r[3]] for r in R}
    compatible = all(valor[i] <= valor[j] for i, j in edges)
    if not compatible:
        return False
    letras = [e for i in range(n) for e in (-(1 << i), 1 << i)]
    falta = set(R)
    while falta:
        maximo = max(valor[r] for r in falta)
        r = min(t for t in falta if valor[t] == maximo
                and all(i != t or j not in falta for i, j in edges))
        P, Q, U, V = r
        u, v = 0, (1 << n)-1
        for j, e in enumerate(letras):
            if e > 0:
                u |= e
            else:
                v ^= -e
            if u == U and v == V:
                break
        assert (u, v) == (U, V)
        i, k = j, j+1
        while i >= 0 and letras[i] > 0:
            i -= 1
        while k < len(letras) and letras[k] < 0:
            k += 1
        H = sum(letras[i+1:j+1])
        D = -sum(letras[j+1:k])
        assert H & P == P and D & Q == Q
        letras[i+1:k] = [s * (1 << a) for G, s in ((H-P,1), (Q,-1), (P,1), (D-Q,-1))
                         for a in puntos(G)]
        falta.remove(r)
    assert all(e < 0 for e in letras[:n])
    return True


def prueba(n):
    vectores = ((1,)*n, tuple(128-2**i for i in range(n)), tuple(3**i for i in range(n)))
    masas = [[sum(w[i] for i in puntos(X)) for X in range(1 << n)] for w in vectores]
    cuenta = mono = por_palabra = 0
    for rectas in geometrias(n):
        for R in recortes(n, rectas):
            edges = arcos(n, R)
            pendientes = set(R)
            while pendientes:
                fuentes = pendientes - {j for i,j in edges if i in pendientes}
                assert fuentes
                pendientes -= fuentes
            for masa in masas:
                cuenta += 1
                c = contactos(R, masa)
                p = verificar(n, R, edges, masa)
                assert not p or c
                mono += c
                por_palabra += p
    print(n, cuenta, mono, por_palabra)


if __name__ == '__main__':
    print("puntos casos contactos palabras")
    for n in (3, 4, 5):
        prueba(n)
