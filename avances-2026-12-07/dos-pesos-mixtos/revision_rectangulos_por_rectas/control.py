"""Revisión de RECTANGULOS_POR_RECTAS.md con cuatro puntos. Python 3.10 o posterior."""

from collections import Counter
from itertools import combinations, permutations, product

E = range(4)
BASE = (63, 62, 60, 56)


def subconjuntos(A):
    for i in range(len(A)+1):
        yield from combinations(A, i)


def masa(w, A):
    return sum(w[i] for i in A)


def rectas(terna):
    return ([terna] if terna else []) + [p for p in combinations(E, 2)
                                         if not set(p).issubset(terna)]


def arboles(L):
    for q in permutations(L):
        if len(q) == 2:
            yield [(q[:1], q[1:])]
        else:
            yield [(q[:1], q[1:]), (q[1:2], q[2:])]
            yield [(q[:2], q[2:]), (q[:1], q[1:2])]


def colocaciones(w, datos):
    # Primer hueco por orden de fila y columna. Basta mirar las alturas de salida.
    c = [sum(w[:i]) for i in range(5)]
    n = c[-1]
    s = []
    restantes = [(masa(w, P), masa(w, Q), P, Q) for P, Q in datos]

    def rec(libres):
        if not libres:
            yield tuple(s)
            return
        for y in sorted({0} | {v for x, t, u, v, p, q in s}):
            fin = max([c[i] for i in range(1, 4) if y < n-c[i]] or [0])
            x = 0
            for a, t, b, v, _, _ in sorted(s):
                if t <= y < v and a == x:
                    x = b
            if x < fin:
                break
        else:
            return
        for k, (b, d, P, Q) in enumerate(libres):
            if any(x+b > c[i] and y+d > n-c[i+1] for i in E):
                continue
            if any(x < u and y < v and x+b > a and y+d > t for a, t, u, v, _, _ in s):
                continue
            s.append((x, y, x+b, y+d, P, Q))
            yield from rec(libres[:k]+libres[k+1:])
            s.pop()

    yield from rec(restantes)


def perfil(w, formas):
    return [(masa(w, X), masa(w, Y), masa(w, X+P), masa(w, Y+Q), P, Q)
            for X, Y, P, Q in formas]


def monotonia(s):
    for x, y, u, v, _, _ in s:
        for a, b, c, d, _, _ in s:
            if x < c and y < d and u+v > c+d:
                return False
    return True


def contactos(s):
    for x, y, u, v, _, _ in s:
        for a, b, c, d, _, _ in s:
            if u == a and max(y, b) < min(v, d) and v > d+c-a:
                return False
            if v == b and max(x, a) < min(u, c) and u > c+d-b:
                return False
    return True


def validar(w, s):
    n = sum(w)
    tablero = {(x, y) for i, j in combinations(E, 2)
               for x in range(sum(w[:i]), sum(w[:i+1]))
               for y in range(n-sum(w[:j+1]), n-sum(w[:j]))}
    vistos = {}
    for x, y, u, v, _, _ in s:
        for a in range(x, u):
            for b in range(y, v):
                assert (a, b) not in vistos
                vistos[a, b] = u+v
    assert set(vistos) == tablero
    return vistos


def serie(w, s, terna):
    n = sum(w)
    sitios = [(n-u-v, u, v) for x, y, u, v, P, Q in s if u+v < n]
    monomios = {(i, j, k) for x, y, z in sitios
                for i in range(x) for j in range(y) for k in range(z)}
    num = Counter()
    for d, multiplicidad in Counter(map(sum, monomios)).items():
        for j, c in enumerate((1, -3, 3, -1)):
            num[d+j] += multiplicidad*c
    objetivo = Counter()
    for A in subconjuntos(E):
        if len(A) < 3 or A == terna:
            continue
        for B in subconjuntos(A):
            objetivo[n-masa(w, A)+masa(w, B)] += (-1)**len(B)
    assert objetivo == num


def ensayo(terna):
    L = rectas(terna)
    total = validas = monotono = transportes = certificados = descensos = 0
    indice = {masa(BASE, p): p for p in subconjuntos(E)}
    assert len(indice) == 16
    for selec in product(*(arboles(l) for l in L)):
        total += 1
        for s in colocaciones(BASE, sum(selec, [])):
            validas += 1
            formas = []
            for x, y, u, v, P, Q in s:
                assert max(P) < min(Q)
                X, Y = indice[x], indice[y]
                assert len(set(X+Y+P+Q)) == len(X+Y+P+Q)
                formas.append((X, Y, P, Q))
            assert perfil(BASE, formas) == list(s)
            assert monotonia(s) == contactos(s)
            monotono += monotonia(s)
            for w in product((0, 1, 2), repeat=4):
                nuevo = perfil(w, formas)
                val = validar(w, nuevo)
                transportes += 1
                if 0 in w:
                    continue
                assert monotonia(nuevo) == contactos(nuevo)
                if monotonia(nuevo):
                    serie(w, nuevo, terna)
                    certificados += 1
                d = 8*sum(w)*16
                b = [d*t+16-2**i for i, t in enumerate(w)]
                alto = perfil(b, formas)
                if monotonia(alto):
                    assert monotonia(nuevo)
                    for (x, y), etiqueta in val.items():
                        i, j = d*(x+1)-1, d*(y+1)-1
                        t = [u+v for a, c, u, v, _, _ in alto if a <= i < u and c <= j < v]
                        assert len(t) == 1 and t[0]//d == etiqueta
                    descensos += 1
    print("Terna", terna, "bosques", total, "colocaciones", validas, "monótonas", monotono)
    print("Transportes", transportes, "certificados", certificados, "descensos", descensos)


if __name__ == "__main__":
    for terna in [()]+list(combinations(E, 3)):
        ensayo(terna)
    ejemplo = []
    for i, grupos in enumerate(((1, 2, 3), (3, 2), (3,))):
        for l, j in enumerate(grupos):
            ejemplo.append((tuple(range(i)), grupos[:l], (i,), (j,)))
    assert monotonia(perfil(BASE, ejemplo))
    assert not monotonia(perfil((1, 1, 1, 4), ejemplo))
    print("Cambio de monotonía verificado")
